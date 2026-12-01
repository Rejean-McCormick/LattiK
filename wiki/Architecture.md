# Architecture and responsibilities

## Proposed position

A separate LattiK repository for reusable methods and derived contracts, initially with **one EncyK adapter**. EncyK retains control of its pipeline. A separate repository does not require a separate service. Start with a CLI and versioned files, not a microservice or mandatory network API.

| Component | Authority / role | Proposed interface |
|---|---|---|
| EncyKlopedia | Acquisition, candidates, workflow states, priorities and enrichment | Consistent read-only export; opt-in recommendation import |
| Skope | Existing source indexes and readers within their contracts | Reuse indexes/readers; avoid systematic duplication |
| LattiK | Derived maps, coverage measurement and routing indexes | Import exports; build and explore maps |
| Kristal-Framework | Semantic contracts, identities, commitments and federation | Pinned reference; never a parallel contract |
| Arketype | Non-normative structural models and usage profiles | Profile reference and explicit composition |
| Authoring Kit | Build and validate local states; admission under governance | Intended route for constituting navigation Kristals |
| Kristal-Manager | Operational inventory and availability of existing states | Future inventory reader, without canon ownership |
| Kompiler | Derived context assembly, budgets and provenance | Future explicit navigation adapter |
| Konstellation | Human exploration and presentation | Future projection reader; no canon writes |
| MathChallenges/Formulator | Specialized reference for landmark geography | Reuse principles and relevant code after audit |
| diK / Kristalizer / Da'at | Existing semantic processing and admission pipelines | No LattiK-imposed changes |
| kOA-Linux-Koali | Independent platform; no P2 dependency | Only reconsider shared profiles if multiple consumers demonstrate a need |

## Flow

1. Acquire a readable snapshot of existing data; identify sources and rights.
2. Normalize typed relations (not new Kristal assertions), preserving provenance and ambiguities.
3. Build incoming/outgoing indexes, aggregates and bounded neighborhoods.
4. Generate local and cross-domain maps, computed communities, landmarks and corridors; explain the method.
5. Build maps of maps when budgets are exceeded; publish a coverage manifest with downward references.
6. Serve navigation queries with explicit budget and version; return limits, expandable paths and references.
7. Produce auditable recommendations for EncyK, never automatic decisions or admission.
8. Incorporate updated acquisition states through a new snapshot or delta. Compare strategies before activation.

## Candidate physical surfaces

Immutable raw authorized data, normalized typed/source-specific relations, indexes/projections and navigation results. SQLite remains EncyK's management plane; NDJSON for fixtures, grouped Parquet for large analytical datasets, HDFS for distributed storage. Semantic identities do not depend on physical partitions or GraphX numeric IDs. Avoid one file per edge or Kristal in HDFS; test small-file and NameNode metadata constraints. Do not export full text when the link graph is sufficient.

A local reference executor and a Hadoop/Spark executor should produce equivalent results on identical fixtures. Switching executors does not change the navigation contract. Maps are immutable by version; publish atomically after validating outputs, retain prior versions and enable rollback.

---
[Home](Home) · [Roadmap](Roadmap)

The optional P2 lab is owned by LattiK itself. No platform-wide infrastructure admission or change is needed.
