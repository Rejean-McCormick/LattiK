# P1 — UNESCO local navigation reference

A first executable, read-only reference map builder is now available. It uses only Python 3.9+ standard-library modules. From the repository root:

```sh
python -m unittest discover -s tests -v
python tools/build_unesco_map.py /path/to/EncyKlopedia_Code_snapshot.zip runs/unesco-map-p1.json
```

Use a new output filename for each run. The output is published through a local hard link (requires filesystem support, e.g. NTFS); existing output is never overwritten. Do not publish the generated dataset before checking source licensing. No source data is bundled in this overlay.

The builder consumes only the 88 reference branch files in the supplied snapshot, not workbench copies. The map includes namespace-local anchors with source record metadata, declared territories, directed typed relations with occurrence locators, incoming/outgoing edge IDs, cross-territory gateway candidates, and ordered territory-pair corridors with witness IDs. Duplicate triples retain occurrences; broader and related are distinct, and narrower is excluded. For overlapping memberships a triple can contribute to multiple ordered territory pairs; corridor counts are not generally triple counts. Missing targets remain visible. All maps are derived, noncanonical and not usable as proof. Coverage is partial.

## Measured on the 2026-11-30 SmartDump

88 territories, 4,500 concepts, 16,926 typed directed edges, 8,405 cross-branch edges; 1,972 directed typed corridors (1,959 ordered territory pairs); 3,256 territory-anchor gateway candidates. Two unit tests passed, historical audit counts match, repeated build is identical, and all corridor witnesses resolve. The map occupies 14,074,693 bytes. See the repository file `examples/unesco-map-p1-result.json` for input and output digests.

Gateway candidates are all endpoints of non-shared-branch edges, not yet a selected sparse landmark backbone. The JSON reference uses in-memory collections and repeated edge IDs; it is not the large-scale storage layout. No recursive reduction, navigation API, Hadoop, Spark, incremental rebuild or production integration has been qualified. P2 should use normalized line-oriented exports and compare real MapReduce counts to this oracle before proceeding to larger corpora.
