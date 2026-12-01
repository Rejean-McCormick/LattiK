import json
from pathlib import Path
import sys
import unittest
from collections import Counter

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engines'/'hadoop'))
import streaming as s

class StreamingTests(unittest.TestCase):
    def run_jobs(self, rows):
        mapped=sorted(s.map_members(s.encode(r)+'\n' for r in rows))
        members=list(s.reduce_members(mapped))
        counts=list(s.reduce_counts(sorted(s.map_counts(members))))
        return {k:int(v) for k,v in (x.rstrip('\n').split('\t') for x in counts)},members

    def test_duplicate_and_inverse(self):
        a={'kind':'observation','source':'a','relation':'related','target':'b','source_branches':['X'],'target_branches':['Y']}
        b=dict(a,source='b',target='a',source_branches=['Y'],target_branches=['X'])
        counts, members=self.run_jobs([a,a,b])
        self.assertEqual(counts[s.encode(['stat','distinct_directed_typed_edges'])],2)
        self.assertEqual(counts[s.encode(['stat','distinct_undirected_interbranch_pairs'])],1)
        self.assertEqual(counts[s.encode(['corridor',['X','Y','related']])],1)
        self.assertEqual(counts[s.encode(['landmark',['X','a']])],2)
        self.assertEqual(len(members),len(set(members)))

    def test_membership_and_outside(self):
        a={'kind':'observation','source':'a','relation':'broader','target':'b','source_branches':['X','Y'],'target_branches':['X','Z']}
        b=dict(a,target='c',target_branches=[])
        counts,_=self.run_jobs([a,b,{'kind':'anchor','id':'a','branches':['X','Y']}])
        self.assertEqual(counts[s.encode(['stat','shared_branch_edges'])],1)
        self.assertNotIn(s.encode(['stat','no_shared_branch_edges']),counts)
        self.assertEqual(counts[s.encode(['stat','edges_to_outside_inventory'])],1)
        self.assertEqual(counts[s.encode(['corridor',['Y','Z','broader']])],1)
        self.assertEqual(counts[s.encode(['stat','multiple_memberships'])],1)

    def test_malformed_rejected(self):
        with self.assertRaises(ValueError): list(s.map_members(['{"kind":"wrong"}']))
        with self.assertRaises(ValueError): list(s.reduce_members(['key\t2\n']))

if __name__=='__main__': unittest.main()
