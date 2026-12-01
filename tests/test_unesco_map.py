import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

spec = importlib.util.spec_from_file_location("builder", Path(__file__).resolve().parents[1]/"tools/build_unesco_map.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class MapTests(unittest.TestCase):
    def test_observations_and_projection(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/"fixture.zip"
            prefix = "ecosystem/UNESCO_Kristals/branches/"
            def branch(z, name, concepts):
                z.writestr(prefix+name+"/canon/domain/unesco-source.json", json.dumps({
                    "unesco_microthesaurus": {"id": name}, "concepts": concepts}))
            with ZipFile(p,"w") as z:
                branch(z,"unesco-mt1", [{"unesco_id":"a","related":["b","b","missing"]},
                                       {"unesco_id":"c","broader":["a"]}])
                branch(z,"unesco-mt2", [{"unesco_id":"b","related":["a"]}])
                branch(z,"unesco-mt3", [{"unesco_id":"c","broader":["a"]}])
            m = builder.build(p)
            self.assertEqual(m["stats"]["distinct_directed_typed_edges"],4)
            self.assertEqual(m["stats"]["no_shared_branch_edges"],2)
            self.assertEqual(m["stats"]["shared_branch_edges"],1)
            self.assertEqual(m["stats"]["multiple_memberships"],1)
            self.assertEqual(m["stats"]["edges_to_outside_inventory"],1)
            self.assertEqual(m["stats"]["distinct_undirected_interbranch_pairs"],1)
            ids = {e["id"] for e in m["relations"]}
            self.assertEqual(len(next(e for e in m["relations"] if e["source"]=="a" and e["target"]=="b")["provenance"]),2)
            self.assertTrue(all(set(c["witnesses"]) <= ids and not c["proof_usable"] for c in m["corridors"]))
            self.assertFalse(m["canonical_authority"])
            self.assertEqual(m["coverage"]["status"],"partial")
            self.assertEqual(m,builder.build(p))
            out = Path(tmp)/"map.json"
            builder.write_new(out,m)
            self.assertEqual(json.loads(out.read_bytes()),m)
            with self.assertRaises(FileExistsError):
                builder.write_new(out,m)

    def test_missing_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/"empty.zip"
            with ZipFile(p,"w"): pass
            with self.assertRaises(ValueError):
                builder.build(p)


if __name__ == "__main__":
    unittest.main()
