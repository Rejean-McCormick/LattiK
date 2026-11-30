# Sources and traceability

Primary source snapshots supplied by the owner and reviewed for the original documentation (internal archive paths, not public links). Do not substitute these archives for current production state.

| Snapshot | Files examined | Contribution |
|---|---|---|
| `EncyKlopedia_Code_snapshot(20261124-172530).zip` | `encyk_v32/sql.py`, `encyk_v32/sources.py`, 88 `ecosystem/UNESCO_Kristals/branches/unesco-mt*/canon/domain/unesco-source.json` | Schema, routes, numeric reference |
| `znapshot_arketype_11301444.zip` | `README.md`, `wiki/Archetype-Catalog.md`, `archetypes/federation-topologie.json`, `archetypes/carte-jalons-preuves.json`, `archetypes/modele-multiplexe.json`, `inventaires/profils-usage.json`, `schemas/use-case-profile.schema.json`, `schemas/assembly-recipe.schema.json` | Forms and profile/recipe schemas |
| `Arketype_LattiK_PRF23_20261130_override_ROOT.zip` | `assemblages/navigation-cristalline.json`, `inventaires/profils-usage.json`, `docs/19_LATTIK_UPGRADE_VALIDATION.md` | Later unreleased local profile update, validation status |
| `znapshot_Kristal-Framework_11301444.zip` | `spec/v7/Recursive-Factorization.md`, `docs/13_FEDERATION_SHARDS_AND_REFERENCES.md`, `docs/14_COVERAGE_AND_PARTIAL_AVAILABILITY.md` | Recursion, shards vs segments, references, coverage |
| `znapshot_Kristal-Authoring-Kit_11301445.zip` | `README.md` | Authoring v9, opt-in v11 profile and boundaries |
| `znapshot_Kristal-Manager_11301444.zip` | `README.md` | Read-only inventory, external authority |
| `znapshot_Kompiler_11301444.zip` | `README.md` | Derived context reader, opt-in adapter |
| `znapshot_MathChallenges_11301433.zip` | `Kristal-Grand-Challenges/docs/13_MATH_ATLAS_GEOGRAPHY.md`, `Kristal-Math-base/MATHKRISTAL_1_7_ROUTE_LANDMARKS.md` | Polyhierarchical topology, hubs/corridors, navigation distinct from proof |
| `SCI_1017_Traitement_des_donnees_massives(2).zip` | `snapshot/pages/page_003_09d7919d97.html`, `page_056_f043a24c83.html`, `page_057_61c8987524.html` (inside course directory) | Roadmap and TP2/TP3 requirements |

Future integration roles of Skope, diK, Konstellation and kOA-Linux-Koali are proposals to qualify against their actual versions, not interfaces tested in this delivery. Compatibility between historical Framework baselines and v11 profiles must be verified, not assumed.

## Public technical references

References recorded in the original documentation on November 30, 2026; the English edition does not reselect runtime versions.

- [Apache Hadoop documentation](https://hadoop.apache.org/docs/current3/) — Hadoop 3.5 and Java 17 reference.
- [Apache Hadoop single-node setup](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-common/SingleCluster.html) — HDFS, MapReduce and YARN configuration.
- [Apache Hadoop MapReduce tutorial](https://hadoop.apache.org/docs/current/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html) — distributed processing.
- [Apache Spark 3.5.8 GraphX](https://spark.apache.org/docs/3.5.8/graphx-programming-guide.html) — algorithm and partitioning API reference, not a selected LattiK version.
- [Wikimedia data dumps](https://meta.wikimedia.org/wiki/Data_dumps/What%27s_available_for_download/en) — link tables and metadata. Verify actual snapshot formats and rights.

Algorithms, contracts, thresholds and milestones described elsewhere are architecture proposals, not tested capabilities of the repositories.
