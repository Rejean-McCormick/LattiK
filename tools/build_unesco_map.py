#!/usr/bin/env python3
"""Build a local, derived UNESCO navigation map from an authorized EncyK ZIP."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import tempfile
from zipfile import ZipFile

PATTERN = re.compile(r'ecosystem/UNESCO_Kristals/branches/unesco-mt[^/]+/canon/domain/unesco-source\.json')
FORMAT = "lattik.unesco-map/0.1"
TYPES = ("broader", "related")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def edge_id(s, t, o):
    return "edge:" + digest(canonical([s, t, o]))


def build(source_zip):
    anchors, territories, observations = {}, {}, defaultdict(list)
    inputs = []
    with ZipFile(source_zip) as z:
        names = sorted(n for n in z.namelist() if PATTERN.fullmatch(n))
        if not names or len(names) != len(set(names)):
            raise ValueError("Missing or duplicate reference branch files")
        for name in names:
            raw = z.read(name)
            data = json.loads(raw)
            branch = name.split("/")[3]
            meta = data["unesco_microthesaurus"]
            territories[branch] = {"id": branch, "source_metadata": meta, "members": []}
            inputs.append({"path": name, "sha256": digest(raw),
                           "source_sha256_declared": data.get("source_sha256"),
                           "source_scheme_modified": data.get("source_scheme_modified"),
                           "license_notice": data.get("license_notice")})
            seen = set()
            for c in data["concepts"]:
                key = c["unesco_id"]
                if key in seen:
                    raise ValueError(f"Duplicate concept in {name}: {key}")
                seen.add(key)
                a = anchors.setdefault(key, {"namespace": "unesco", "local_id": key,
                                              "memberships": [], "source_records": []})
                a["memberships"].append(branch)
                a["source_records"].append({"input": name, "source_uri": c.get("source_uri"),
                    "modified": c.get("modified"), "preferred_labels": c.get("preferred_labels", {})})
                territories[branch]["members"].append(key)
                for rel in TYPES:
                    for i, target in enumerate(c.get(rel, [])):
                        observations[(key, rel, target)].append(
                            {"input": name, "concept": key, "field": rel, "index": i})
    edges = []
    outgoing, incoming, gateways, corridors = defaultdict(list), defaultdict(list), defaultdict(set), defaultdict(list)
    counts = Counter()
    outside_targets, cross_pairs = set(), set()
    for (s, rel, t), refs in sorted(observations.items()):
        eid = edge_id(s, rel, t)
        sb, tb = set(anchors[s]["memberships"]), set(anchors.get(t, {}).get("memberships", []))
        classification = "outside_inventory" if not tb else ("shared_branch" if sb & tb else "no_shared_branch")
        counts[classification] += 1
        edges.append({"id": eid, "source": s, "target": t, "type": rel,
                      "status": "observed_source", "provenance": refs,
                      "classification": classification, "proof_usable": False})
        outgoing[s].append(eid)
        incoming[t].append(eid)
        if not tb:
            outside_targets.add(t)
        if classification == "no_shared_branch":
            cross_pairs.add(tuple(sorted((s, t))))
            for b in sb:
                gateways[(b, s)].add(eid)
            for b in tb:
                gateways[(b, t)].add(eid)
        # Ordered territory pair projections. For multi-membership, a triple may
        # contribute to several pairs, even when it shares one territory.
        for b in sorted(sb):
            for c in sorted(tb):
                if b != c:
                    corridors[(b, c, rel)].append(eid)
    for v in territories.values():
        v["members"].sort()
    stats = dict(branch_files=len(names), distinct_concepts=len(anchors),
        distinct_directed_typed_edges=len(edges), shared_branch_edges=counts["shared_branch"],
        no_shared_branch_edges=counts["no_shared_branch"],
        distinct_undirected_interbranch_pairs=len(cross_pairs),
        edges_to_outside_inventory=counts["outside_inventory"],
        distinct_targets_outside_inventory=len(outside_targets),
        multiple_memberships=sum(len(a["memberships"]) > 1 for a in anchors.values()))
    result = {
        "format": FORMAT, "purpose": "UNESCO source navigation before enrichment",
        "version": digest(canonical({"format": FORMAT, "inputs": inputs, "types": TYPES})),
        "level": 0, "proof_usable": False, "canonical_authority": False,
        "coverage": {"status": "partial", "included": "reference branch files; broader and related",
                     "omitted": ["narrower inverse representation", "workbench copies", "Wikidata",
                                 "Wikipedia", "EncyK operational acquisition state"],
                     "outside_inventory_targets": sorted(outside_targets)},
        "inputs": inputs, "stats": stats,
        "anchors": [anchors[k] for k in sorted(anchors)],
        "territories": [territories[k] for k in sorted(territories)],
        "relations": edges,
        "indexes": {"outgoing": dict(sorted(outgoing.items())), "incoming": dict(sorted(incoming.items()))},
        "landmarks": [{"territory": b, "anchor": a, "role": "cross_territory_gateway",
                       "method": "observed_non_shared_branch_incidence",
                       "incident_edge_count": len(ids), "witnesses": sorted(ids)}
                      for (b, a), ids in sorted(gateways.items())],
        "corridors": [{"source_territory": b, "target_territory": c, "source_relation_type": rel,
                       "type": "navigation_only", "witness_count": len(ids), "witnesses": sorted(ids),
                       "proof_usable": False}
                      for (b, c, rel), ids in sorted(corridors.items())]
    }
    return result


def write_new(path, obj):
    """Publish a fully written file without replacing an existing output."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    import os
    fd, tmp = tempfile.mkstemp(prefix=".lattik-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(canonical(obj) + b"\n")
            f.flush()
            os.fsync(f.fileno())
        # Atomic no-replace publication on local filesystems supporting hard links.
        os.link(tmp, path)
    finally:
        Path(tmp).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_zip")
    parser.add_argument("output", help="New map JSON; existing files are never overwritten")
    args = parser.parse_args()
    result = build(args.source_zip)
    write_new(args.output, result)
    print(json.dumps({"version": result["version"], "stats": result["stats"],
                      "landmarks": len(result["landmarks"]),
                      "corridors": len(result["corridors"])}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
