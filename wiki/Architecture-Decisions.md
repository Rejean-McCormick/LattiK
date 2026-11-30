# ADR 0001 — boundaries and gradual adoption

Status: proposed, 2026-11-30.

**Decision A.** LattiK is a reusable derived-mapping repository with an EncyK adapter first; no required microservice. Alternative: EncyK submodule, simpler but future coupling to Kristals. Reversible: keep explicit file contracts/imports; if the separate repository adds no value, integrate code into EncyK.

**Decision B.** Reuse existing Arketype forms through a navigation profile; do not immediately create ARK-20. Alternative: new native type, provisionally rejected pending a demonstrated gap. Reassess after two validated uses.

**Decision C.** Immutable sources and derived computation. No direct changes to source indexes, EncyK database, canon or priorities. Alternative: unified engine, rejected to avoid merging authority and premature migration. Adoption requires an explicit interface and comparative measurements.

**Decision D.** Modern Hadoop and Spark to qualify, replaceable engines. Real Hadoop is required for module 2 learning; LattiK must not impose Hadoop on small deployments. Historical HDP is not the default. Revert to another compatible installation if course or hardware constraints require it.

**Decision E.** Sparse adaptive maps with cross-links, explicit coverage and detailed fallback. No apparent exhaustiveness or unique hierarchy. Centrality is contextual. Projections are neither proof nor canon.

---
[Home](Home) · [Roadmap](Roadmap)
