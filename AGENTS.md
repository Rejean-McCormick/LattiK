# LattiK working rules

1. Read README, docs/02, 03, 04, 05 and the ADRs before making changes. Documentation describes targets, not proof of implementation.
2. Do not modify EncyK, Skope, Framework, Arketype, Manager, Kompiler, Authoring Kit or source data without explicit authorization. Use consistent read-only exports; never scan or write canon by default.
3. Do not create a competing KQ/KP/KA/KS identity, native contract or local canonical type. Check the pinned Framework version and owner tools.
4. Never automatically promote maps, inferred links, scores, proof maps, alignments or proposals. Preserve exceptions and variants, distinguishing them from observations. Navigation output defaults to `proof_usable=false`.
5. Distinguish missing data, filtering, unavailability, no result and negation. Respect coverage, permissions, provenance and budgets.
6. Distinguish physical partitions from semantic shards. No mutable `latest` reference in a frozen map.
7. Reproduce and measure before adding dependencies; never invent benchmark results. Record data, versions, parameters, hardware and commands.
8. Never download full dumps, format HDFS, delete data or publish by default. Destructive actions require explicit authorization.
9. Every contribution states scope, compatibility, tests, risks, actual status and rollback. Public derived artifacts must contain no secrets or private paths.
10. Preserve stable identifiers, multilingual labels and license metadata. Do not redistribute course archives or unauthorized source corpora.
11. Keep English documentation and Wiki pages synchronized. Preserve machine-readable schema tokens and existing filenames unless a migration is explicitly authorized.
