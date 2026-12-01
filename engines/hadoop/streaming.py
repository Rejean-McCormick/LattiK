#!/usr/bin/env python3
"""P2 Hadoop Streaming tasks; no external dependencies, bounded reducers."""
import hashlib
import json
import sys
from itertools import groupby


def encode(obj):
    return json.dumps(obj, ensure_ascii=True, separators=(',', ':'), sort_keys=True)


def edge_id(s, r, t):
    raw = json.dumps([s, r, t], ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    return 'edge:' + hashlib.sha256(raw).hexdigest()


def keys(row):
    def stat(group, member):
        return ['stat', group, member]
    kind = row['kind']
    if kind == 'territory':
        yield stat('branch_files', row['id'])
        return
    if kind == 'anchor':
        yield stat('distinct_concepts', row['id'])
        if len(row['branches']) > 1:
            yield stat('multiple_memberships', row['id'])
        return
    if kind != 'observation':
        raise ValueError('Unknown record kind')
    s, r, t = row['source'], row['relation'], row['target']
    if r not in ('broader', 'related'):
        raise ValueError('Unexpected relation type')
    a, b = set(row['source_branches']), set(row['target_branches'])
    if not a:
        raise ValueError('Missing source territory')
    e = edge_id(s, r, t)
    yield stat('distinct_directed_typed_edges', e)
    yield ['outgoing', s, e]
    yield ['incoming', t, e]
    if not b:
        yield stat('edges_to_outside_inventory', e)
        yield stat('distinct_targets_outside_inventory', t)
    elif a & b:
        yield stat('shared_branch_edges', e)
    else:
        yield stat('no_shared_branch_edges', e)
        yield stat('distinct_undirected_interbranch_pairs', sorted((s,t)))
        for territory, anchor in [(x,s) for x in sorted(a)] + [(x,t) for x in sorted(b)]:
            yield ['landmark', [territory, anchor], e]
    for x in sorted(a):
        for y in sorted(b):
            if x != y:
                yield ['corridor', [x,y,r], e]


def map_members(lines):
    for line in lines:
        for key in keys(json.loads(line)):
            yield encode(key) + '\t1\n'


def parse(line):
    key, val = line.rstrip('\n').split('\t',1)
    if val != '1':
        raise ValueError('Expected unit membership')
    return key


def reduce_members(lines):
    # The entire composite key is grouped by Hadoop. Never accumulate all
    # witnesses of a supernode or corridor in memory.
    for key, group in groupby(map(parse, lines)):
        for _ in group:
            pass
        yield key + '\t1\n'


def map_counts(lines):
    for line in lines:
        kind, scope, _ = json.loads(parse(line))
        yield encode([kind, scope]) + '\t1\n'


def reduce_counts(lines):
    for key, group in groupby(map(parse, lines)):
        yield key + '\t' + str(sum(1 for _ in group)) + '\n'


if __name__ == '__main__':
    stages = {'map-members':map_members,'reduce-members':reduce_members,
              'map-counts':map_counts,'reduce-counts':reduce_counts}
    if len(sys.argv) != 2 or sys.argv[1] not in stages:
        raise SystemExit('Select one of: ' + ', '.join(stages))
    sys.stdout.writelines(stages[sys.argv[1]](sys.stdin))
