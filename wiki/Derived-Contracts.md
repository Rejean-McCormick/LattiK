# Derived working contracts — 0.1 draft

These formats are internal to LattiK, not normative for Kristal. JSON examples are illustrative; no runtime schema is claimed. An implementation must version schemas and validate the following constraints.

## Identity and provenance

Anchor: `namespace`, `local_id`, source/scope, optional labels. Wikipedia key `(wiki, page_id)` with separate revision. Wikidata QID/PID and statement ID when available; UNESCO concept ID and source revision. Alignment is not identity: a candidate `P3916` does not authorize merging objects. For Kristals, use the authorized pinned native Framework reference, for example `state_ref` and `logical_commitment` where applicable; never invent a KQ or equivalence.

Relation: stable ID within a snapshot, source, target, direction, type, layer, exact source and locator, qualifier/rank/reference if available, interval/collection time, status `observed_source` or `derived_candidate`. A recorded source link is not attestation of truth. Exact duplicates may be grouped while preserving each provenance and occurrence; retain variants and conflicts. Summary links are `navigation_only`, distinct from detailed relations. See [example](https://github.com/Rejean-McCormick/LattiK/blob/HEAD/examples/navigation-example.json).

## Map manifest

- `map_id`, `version`, `purpose`, `scope`, `facets`, `level`, `created_at`; generator version and parameters.
- Immutable inputs: digests, versions, scope, authority references and rights. Outputs: relative paths, digests and record counts by type.
- Pinned members/submaps; no `latest` pointer in a final manifest. Physical identity does not replace native logical commitment.
- Declared coverage: inclusions, exclusions, errors, unavailable data, limits and reasons (budget, permissions, unexamined). `complete` only relative to demonstrated scope; otherwise `partial`, `truncated`, `unsupported` or `unknown` as appropriate. Kristal retains its own normative statuses.
- `proof_usable=false`, `canonical_authority=false`, derived status; build log and checksum.

## Proposed local query/response

`navigate(anchor, intent, facets, map_version, max_nodes, max_edges, max_depth, deadline_ms)` returns anchors and paths with descent pointers, types, coverage, budget counters and stop reasons. A response can be empty but partial. No unlimited search or implicit remote dereferencing. Outputs adapt to Kompiler's existing contract rather than reimplement its protocol.

`recommend_enrichment(scope, map_version, acquisition_snapshot, policy, budget)` returns justified, reversible recommendations with separate criteria, never enrichment decisions. No EncyK writes by default. Admission to the Kristal pipeline remains external.

---
[Home](Home) · [Roadmap](Roadmap)
