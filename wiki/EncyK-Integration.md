# First application: EncyKlopedia

## Verified starting point

In the V32.2 code snapshot, `encyk_v32/sql.py` contains `branches`, `concepts` (`broader_json`, `related_json`), `branch_concepts`, `mappings`, `subjects`, `candidates`, `candidate_routes`, `graph_cursors`, `source_results`, `candidate_extractions`, and decision/proposal structures. `encyk_v32/sources.py` imports UNESCO sources and reads source indexes; direct P3916 routes and incoming P31/P279/P921/P361 neighbors already exist. Direct P3916 routes are candidates; preserve ambiguities and absences. Priorities 100/75/70/63/54 are an existing discovery policy, not semantic truths. Do not modify these scores in the prototype.

Candidates are distinct by `(branch_id, concept_id, page_id)` in this version; candidate counts are not page counts. Multilingual extensions must add wiki identity to the exchange layer without inventing an operational migration. Existing processing reuses extractions; recommendations must not trigger new analysis when a compatible result exists.

## Exports

First adapter: read the exact UNESCO reference JSON files. Second: export authorized operational tables through a consistent transaction or controlled SQLite backup (not a copy of only the active database file with WAL). Third: reuse existing Skope readers/indexes according to local version and authorization. Avoid full dump scans while existing indexes suffice. If a relation type is missing, import only relevant tables/dumps with snapshot and license metadata. Do not assume every link or qualifier is available locally.

## Verified reference dataset

Audit run on the owner-provided EncyK V32.2 code snapshot dated November 24, 2026, restricted to `ecosystem/UNESCO_Kristals/branches/unesco-mt*/canon/domain/unesco-source.json`:

| Measure | Value |
|---|---:|
| Branch files | 88 |
| Distinct concepts | 4,500 |
| Distinct directed typed triples (`broader`, `related`) | 16,926 |
| Triples sharing a branch | 8,521 |
| Cross-branch triples without a shared branch | 8,405 |
| Distinct undirected cross-branch pairs | 4,417 |
| Targets outside inventory | 0 |
| Concepts with multiple memberships in this specific corpus | 0 |

Reciprocal relationships count separately as triples. This describes the snapshot, not all UNESCO knowledge or current local state. [audit_unesco.py](https://github.com/Rejean-McCormick/LattiK/blob/HEAD/tools/audit_unesco.py) reproduces the measure without extracting the ZIP or modifying the source. `narrower` relations are excluded to avoid counting an additional inverse representation; future treatment must be explicit.

## Overlay maps

1. UNESCO: thematic orientation and existing corridors.
2. Wikidata: structured relationships, P3916 and sitelinks; preserve matching type and quality.
3. Wikipedia: available page links, categories, redirects and revisions; a category is not always a taxonomy and a hyperlink is not an assertion.
4. EncyK: acquisition, existing results, review status, coverage and gaps.

## Prioritize without crowding out rare knowledge

Compare current and experimental policies on identical candidate sets and budgets. Separate criteria: local centrality, cross-domain importance, complementarity, coverage gap, novelty, cost, reuse and provenance. Reserve part of the budget for peripheral and stratified random exploration. The map is a guide, not a definitive exclusion filter. Measure relevant sourced results, costs and coverage by branch; sampled human evaluation is distinct from engine scores.

---
[Home](Home) · [Roadmap](Roadmap)
