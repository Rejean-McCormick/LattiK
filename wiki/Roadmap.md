# Roadmap (proposed)

| Stage | Deliverable | Gate |
|---|---|---|
| P0 | Documentation, source audit and decisions | Owner validation; no migration |
| P1 | UNESCO export and exact local reference | 16,926 triples, provenance and counters verified |
| P2 | Reproducible local Hadoop profile and MapReduce job | Actual HDFS/YARN, matching counts, restart and persistence |
| P3 | Read-only EncyK/Skope index export, Wikidata map | Explicit types, ambiguity, gaps and versioned data |
| P4 | Wikipedia links and cross-layer maps | Distinct wiki/page identities; tracked corrections/redirects |
| P5 | Spark graph landmarks and communities | Benchmarks and quality evaluation against exact reference |
| P6 | Acquisition overlay and recommendations | Equal-budget comparison; no production changes |
| P7 | Recursion and maps of maps | Cost reduction, recall and provenance meet approved thresholds |
| P8 | Incremental updates and recovery tests | Documented equivalence/deviations vs rebuild, rollback |
| P9 | Kristal adapter / Arketype profile | Governance, Kit/Framework compatibility, demonstrated need |
| P10 | Optional multi-machine deployment and federation | Measured gains, security, capacity and sovereignty |

## Next implementation decision

Choose an existing Linux host with the owner and measure storage/RAM before installation. Create a reference fixture from UNESCO JSON; write mapper/reducer and a local oracle. Then qualify actual HDFS/MapReduce with that fixture. Large dumps and Spark follow. Do not build a GUI or install MongoDB/HBase until needed.

## Actual delivery status

Foundational documentation, reproduced UNESCO audit, structurally validated original candidate JSON and a later local PRF-23 overlay. No Hadoop/Spark tests, massive benchmark, production database integration or publication. P numbers are milestones, not completed releases.

---
[Home](Home) · [Roadmap](Roadmap)
