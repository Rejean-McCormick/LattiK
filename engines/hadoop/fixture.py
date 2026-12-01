#!/usr/bin/env python3
"""P2 fixture adapter: read-only UNESCO ZIP -> NDJSON observations and local oracle.
Not a production-scale ingestion engine. P1 is used only as a comparison oracle.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import sys
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from streaming import encode
# Container launch stages this original, unmodified P1 tool alongside this file.
try:
    from build_unesco_map import PATTERN, TYPES, build, edge_id
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
    from build_unesco_map import PATTERN, TYPES, build, edge_id

STATS = ('branch_files','distinct_concepts','distinct_directed_typed_edges',
         'shared_branch_edges','no_shared_branch_edges','distinct_undirected_interbranch_pairs',
         'edges_to_outside_inventory','distinct_targets_outside_inventory','multiple_memberships')


def sha(path):
    with open(path,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def observations(source, out):
    branches, members = {}, defaultdict(set)
    with ZipFile(source) as z:
        names = sorted(n for n in z.namelist() if PATTERN.fullmatch(n))
        if not names or len(names) != len(set(names)):
            raise ValueError('Missing or duplicate UNESCO branch files')
        for name in names:
            branch = name.split('/')[3]
            if branch in branches:
                raise ValueError('Duplicate territory')
            branches[branch] = name
            seen = set()
            for c in json.loads(z.read(name))['concepts']:
                a = c['unesco_id']
                if a in seen:
                    raise ValueError('Duplicate concept in territory')
                seen.add(a); members[a].add(branch)
        def emit(row):
            out.write(encode(row)+'\n')
        for b in sorted(branches):
            emit({'kind':'territory','id':b})
        for a in sorted(members):
            emit({'kind':'anchor','id':a,'branches':sorted(members[a])})
        for b, name in sorted(branches.items()):
            for c in json.loads(z.read(name))['concepts']:
                s=c['unesco_id']
                for r in TYPES:
                    for i,t in enumerate(c.get(r, [])):
                        emit({'kind':'observation','source':s,'relation':r,'target':t,
                              'source_branches':sorted(members[s]),'target_branches':sorted(members.get(t,())),
                              'provenance':{'input':name,'concept':s,'field':r,'index':i}})


def oracle(p1):
    result=set()
    def add(k,g,m): result.add(encode([k,g,m]))
    def stat(g,m): add('stat',g,m)
    for t in p1['territories']: stat('branch_files',t['id'])
    for a in p1['anchors']:
        stat('distinct_concepts',a['local_id'])
        if len(a['memberships'])>1: stat('multiple_memberships',a['local_id'])
    for e in p1['relations']:
        stat('distinct_directed_typed_edges',e['id'])
        cls=e['classification']
        if cls=='shared_branch': stat('shared_branch_edges',e['id'])
        elif cls=='no_shared_branch':
            stat('no_shared_branch_edges',e['id'])
            stat('distinct_undirected_interbranch_pairs',sorted((e['source'],e['target'])))
        elif cls=='outside_inventory':
            stat('edges_to_outside_inventory',e['id'])
            stat('distinct_targets_outside_inventory',e['target'])
        else: raise ValueError(cls)
    for k,groups in p1['indexes'].items():
        for g,items in groups.items():
            for m in items: add(k,g,m)
    for l in p1['landmarks']:
        for m in l['witnesses']: add('landmark',[l['territory'],l['anchor']],m)
    for c in p1['corridors']:
        for m in c['witnesses']: add('corridor',[c['source_territory'],c['target_territory'],c['source_relation_type']],m)
    return result


def prepare(source, dest):
    dest.mkdir(parents=True, exist_ok=False)
    before=sha(source)
    with (dest/'observations.ndjson').open('w',encoding='utf-8',newline='\n') as out:
        observations(source,out)
    p1=build(source)
    expected=oracle(p1)
    if sha(source)!=before: raise ValueError('Source changed during preparation')
    with (dest/'expected-members.tsv').open('w',encoding='utf-8',newline='\n') as out:
        for key in sorted(expected): out.write(key+'\t1\n')
    counts=Counter(encode(json.loads(k)[:2]) for k in expected)
    with (dest/'expected-counts.tsv').open('w',encoding='utf-8',newline='\n') as out:
        for k,n in sorted(counts.items()): out.write(f'{k}\t{n}\n')
    stats={k:counts[encode(['stat',k])] for k in STATS}
    if stats != p1['stats']: raise ValueError('P1 oracle stats inconsistent')
    data={'format':'lattik.p2-fixture/0.1','proof_usable':False,'canonical_authority':False,
          'coverage':p1['coverage'],'map_version':p1['version'],'inputs':p1['inputs'],
          'source_zip_sha256':before,'stats':stats,'landmarks':len(p1['landmarks']),
          'corridors':len(p1['corridors']),'member_rows':len(expected),'count_rows':len(counts),
          'files':{name:sha(dest/name) for name in ('observations.ndjson','expected-members.tsv','expected-counts.tsv')}}
    (dest/'fixture.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return data


def read_unique(paths):
    result={}
    for path in paths:
        with path.open(encoding='utf-8') as f:
            for line in f:
                k,v=line.rstrip('\n').split('\t',1)
                if k in result: raise ValueError(f'Duplicate output key: {k}')
                result[k]=int(v)
    return result


def verify(dest, members, counts):
    results={}
    for kind,folder in [('members',members),('counts',counts)]:
        if not (folder/'_SUCCESS').is_file(): raise ValueError(f'Missing _SUCCESS: {folder}')
        parts=sorted(folder.glob('part-*'))
        if not parts: raise ValueError(f'Missing output parts: {folder}')
        exp=read_unique([dest/f'expected-{kind}.tsv']); actual=read_unique(parts)
        if actual!=exp:
            raise ValueError(f'{kind} mismatch: missing={len(exp.keys()-actual.keys())}, extra={len(actual.keys()-exp.keys())}, changed={sum(actual[k]!=exp[k] for k in actual.keys()&exp.keys())}')
        results[kind]={'rows':len(actual),'parts':{p.name:sha(p) for p in parts}}
    return {'exact_match':True,'scope':'member keys and group counts vs local P1 oracle','outputs':results}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    a=sub.add_parser('prepare');a.add_argument('source',type=Path);a.add_argument('dest',type=Path)
    a=sub.add_parser('verify');a.add_argument('dest',type=Path);a.add_argument('members',type=Path);a.add_argument('counts',type=Path)
    a=p.parse_args(); r=prepare(a.source,a.dest) if a.cmd=='prepare' else verify(a.dest,a.members,a.counts)
    print(json.dumps(r,indent=2,ensure_ascii=False))
