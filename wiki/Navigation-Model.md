# Navigation model — maps of maps

## Conceptual objects (non-normative)

| Object | Role |
|---|---|
| Anchor | Identified UNESCO concept, QID, page/revision or Kristal state reference |
| Territory | Declared or computed grouping, potentially with multiple memberships |
| Landmark | Anchor selected for a navigation function in a given scope |
| Corridor | Observed relationship or summarized path with expandable references and type |
| Frontier | Observed limit of exploration, not absence of knowledge |
| Map | Versioned projection of a subgraph or set of maps |
| Map of maps | Higher-level projection whose objects are referenced maps |
| Facet | Angle, relation, language, era, discipline, source or navigation intent |

A landmark can be an entry, exit, convergence, divergence, cross-territory gateway or local representative. Roles are contextual, not absolute properties of the referent. MathKristal convergence/divergence rules on certified paths are **not** transferred as proof criteria to the encyclopedic graph.

## Adaptive recursion

The detailed source graph remains accessible subject to permissions. At each level, build a sparse projection with bounded cost. If a map exceeds a budget (landmarks, bytes, reading/computation time, quality), partition it or build a higher-level map. Allow polyhierarchy (a containment DAG with multiple parents) and a possibly cyclic cross-link mesh. Depth is not fixed. Detect containment cycles; bound query depth, fan-out, time and memory; maintain a visited set. Stop when compression does not sufficiently improve cost or quality falls below threshold. A higher map is not the sovereign parent of its sources.

### Algorithms to compare

- Level 0: UNESCO branches and documented relations; in/out degrees, frontiers and cross-branch bridges. Preserve membership sets; if needed produce fractional aggregates distinct from triple counts.
- Level 1: connected components, local/global PageRank by relation type, deterministic communities or explicit seeds, landmarks and gateways. Statistical prominence is not scientific value.
- Level 2: coarsening, quotient graphs, regional aggregates, multilevel partitioning, facet overlays. Retain corridor witnesses; no indiscriminate transitive closure over heterogeneous relations.
- Level 3: landmark indexes and on-demand shortcuts if measurements justify them. Exact weighted shortcuts need a cost model and algorithmic guarantees; approximate shortcuts must be labeled.

## Search

A query contains intent, anchors, facets, authorized versions and budget. Resolve anchors, choose compatible maps, traverse landmarks, descend into relevant subgraphs and return paths and sources. If a map omits a relevant relation, trigger bounded detailed traversal where available; otherwise declare partial coverage. Multiple views of an object can coexist. An incomplete map is not a refutation.

## Variants

Preserve conflicting statements as distinct records with qualifiers, context, rank and reference. A deprecated Wikidata statement is not simply discarded if included in scope. Wikipedia links, categories, alignments, communities and documented statements are not merged into a single relation type. Labels and language are representational properties, not identities. Computed associations retain algorithm, parameters, score and proposed status.

---
[Home](Home) · [Roadmap](Roadmap)
