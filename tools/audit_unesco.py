#!/usr/bin/env python3
"""Read-only audit of the branch source JSON files in the supplied EncyK code ZIP."""
import argparse
from collections import defaultdict
import json
import re
from zipfile import ZipFile

PATTERN = re.compile(r'ecosystem/UNESCO_Kristals/branches/unesco-mt[^/]+/canon/domain/unesco-source\.json')


def audit(path):
    memberships = defaultdict(set)
    edges = set()
    with ZipFile(path) as archive:
        files = [n for n in archive.namelist() if PATTERN.fullmatch(n)]
        if not files or len(files) != len(set(files)):
            raise ValueError('Missing or duplicate branch files')
        for name in sorted(files):
            data = json.loads(archive.read(name))
            branch = name.split('/')[3]
            for concept in data['concepts']:
                key = concept['unesco_id']
                memberships[key].add(branch)
                for relation in ('broader', 'related'):
                    for target in concept.get(relation, []):
                        edges.add((key, relation, target))
    intra, inter, outside = set(), set(), set()
    for edge in edges:
        source, _, target = edge
        if target not in memberships:
            outside.add(edge)
        elif memberships[source] & memberships[target]:
            intra.add(edge)
        else:
            inter.add(edge)
    return dict(branch_files=len(files), distinct_concepts=len(memberships),
                distinct_directed_typed_edges=len(edges), shared_branch_edges=len(intra),
                no_shared_branch_edges=len(inter),
                distinct_undirected_interbranch_pairs=len({tuple(sorted((s,t))) for s,_,t in inter}),
                edges_to_outside_inventory=len(outside),
                distinct_targets_outside_inventory=len({t for _,_,t in outside}),
                multiple_memberships=sum(len(v)>1 for v in memberships.values()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_zip')
    args = parser.parse_args()
    print(json.dumps(audit(args.source_zip), ensure_ascii=False, indent=2, sort_keys=True))
