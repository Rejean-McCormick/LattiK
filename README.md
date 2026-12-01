# LattiK

**Crystalline Knowledge Network — recursive navigation and strategic knowledge acquisition**  
**kOA Digital Ecosystem · foundational documentation v0.1.0 · English edition**

> Knowledge complexity must not become access complexity.

LattiK is a proposed architecture for sparse, multilevel and contextual maps of knowledge and its sources. It identifies territories, landmarks, corridors, exploration frontiers and maps of maps from observed relationships. It does not replace source content or fundamental Kristals. Its first application is **EncyKlopedia**, using the UNESCO Thesaurus, Wikidata and Wikipedia. Its architectural horizon is a Kristal universe one million times larger, not a demonstrated capacity today.

Map broadly, enrich selectively, and navigate without loading everything.

```mermaid
flowchart TD
    S[UNESCO / Wikidata / Wikipedia] --> E[EncyK and Skope: existing discovery]
    E --> L[LattiK: derived source maps]
    L --> P[EncyK: selection and enrichment]
    P --> G[Governed admission through owner tools]
    G --> K[Constituted Kristals]
    K -. future read-only adapter .-> L2[LattiK: derived Kristal maps]
    L2 --> R[Konstellation / Kompiler]
    P -. acquisition coverage .-> L
```

## Non-negotiable principles

- Navigation relationships are not canonical assertions, proofs or authorizations.
- Maps can be multiple, polyhierarchical and recursive; variants, exceptions, languages, time contexts and authorities remain distinct.
- Maps are rebuildable from identified sources; coverage and limitations are explicit.
- Kristals remain autonomous. A map references content without taking over its governance.
- The engine is independent of cloud providers; Hadoop and Spark are candidate execution engines, not mandatory semantic formats.
- Start with a read-only EncyK export: no SQLite migration, publication or automatic change to production priorities.

## Documentation

| Document | Purpose |
|---|---|
| [Vision and scope](docs/01-vision.md) | Crystal metaphor, purpose and non-goals |
| [Architecture](docs/02-architecture.md) | Repository boundaries and processing pipeline |
| [Navigation model](docs/03-modele-navigation.md) | Landmarks, mesh, recursion and coverage |
| [Derived contracts](docs/04-contrats-derives.md) | Identities, relations, manifests and examples |
| [EncyK integration](docs/05-encyk-integration.md) | V32.2 reuse and first corpus |
| [Distributed infrastructure](docs/06-infrastructure.md) | HDFS, MapReduce, Spark and deployment |
| [Qualification and scale](docs/07-qualification.md) | Benchmarks, experiments and stop conditions |
| [Arketype](docs/08-arketype.md) | PRF-23 and criteria for a future archetype |
| [SCI 1017](docs/09-sci1017.md) | Parallel learning project, not a substitute for assessments |
| [Roadmap](docs/10-roadmap.md) | Deliverables and qualification gates |
| [Sources](docs/11-sources.md) | Source snapshots and technical references |
| [Decisions](docs/adr/0001-boundaries.md) | Proposed ADRs and reversibility |

The `wiki/` directory contains GitHub Wiki pages, maintained alongside the repository documentation. See [WIKI-PUBLISHING.md](WIKI-PUBLISHING.md) for publication instructions.

## Getting started

For the optional local Hadoop lab, see [Hadoop P2](docs/13-hadoop-p2.md). LattiK owns this lab; no kOA-Linux-Koali changes are required.

The repository contains documentation, non-normative examples, an Arketype profile reference, a standalone UNESCO audit and a local P1 map builder. See [UNESCO P1](docs/12-unesco-p1.md). An optional standalone Hadoop P2 lab is shipped; local Streaming equivalence passed, actual Hadoop qualification is pending. Spark is not shipped.

With Python 3 and the authorized EncyK source snapshot, run from the repository root:

```sh
python tools/audit_unesco.py /path/to/EncyKlopedia_Code_snapshot.zip
```

Compare the output with [the reference audit](examples/unesco-audit-result.json). This is a local read-only audit, not proof of distributed processing.

The code license and corpus redistribution rules remain to be confirmed by the owner. No source corpus or course archive is distributed here. The English edition preserves stable paths, identifiers and schema vocabulary for compatibility.
