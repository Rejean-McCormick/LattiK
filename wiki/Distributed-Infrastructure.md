# Infrastructure — real Hadoop, reusable beyond the course

## Provisional choice

Apache Hadoop 3.5.0 is a documented stable version supporting Java 17. It is a qualification candidate, not a claim that it is the newest available. Linux (existing distribution/WSL2/VM/containers) and OpenJDK 17; pseudo-distributed HDFS + YARN + MapReduce. Pin a stable Spark version after Java/Scala/Python/Hadoop-client compatibility checks. No HDP Sandbox is required if course exercises remain compatible. Avoid unnecessary VMs/services.

## First qualification

Reproduce Apache's single-node setup: NameNode/DataNode, ResourceManager/NodeManager, `fs.defaultFS` pointing to HDFS, `mapreduce.framework.name=yarn`, shuffle service configured. One DataNode: test replication factor 1, no tolerance of its loss. Local ports, no public exposure, unprivileged account; for later multi-machine networking, configure authentication, ACLs, encryption and firewalls before exposure. Lock versions, checksums and data paths. Format NameNode only in a newly authorized environment, never as a startup command.

Retain evidence: `hadoop version`, `java -version`, `hdfs dfsadmin -report`, `yarn node -list`, HDFS put/get and digest checks, successful YARN application and MapReduce job with counters, logs and HDFS output. Verify it did not run in local mode. A local Python pipeline is not proof. Test stop/restart and persistence. None of these Hadoop tests has been executed for this documentation.

## Initial proposed distributed job (superseded for P2 by the implementation below)

Normalized TSV or NDJSON input: `(source_concept, type, target_concept, source_branch, target_branch)`, one row per exact triple in the reference corpus.

- Map: emit `(source_branch, relation_type, target_branch)` and 1. A second job produces witnesses/landmarks and outgoing/incoming indexes. For multiple memberships, define a projection policy; do not compare aggregates directly to triple totals without deduplication.
- Shuffle/sort: group by key. Optional combiner only for associative sums; limit skew, excessive aggregates and unbounded witnesses.
- Reduce: total by key, relation counts and controlled metrics. Detailed witnesses remain referenced and pageable; do not load an entire region into one reducer.
- Hadoop Streaming Python is a candidate to test against actual services. Verified outputs must total 16,926 triples, 8,405 cross-branch and 8,521 internal. Pair counts require separate aggregation/deduplication.

## Spark next

DataFrames/Spark SQL for joins and aggregates; GraphX (Scala API) for PageRank, components and partitioning if compatible/useful. Do not assume a native Python GraphX API. Qualify community detection/coarsening separately; neither is automatic in Hadoop. Measure supernode skew, shuffle, spill, memory, time, partition size and join cost. Use Parquet with measured file sizes, layer/snapshot partitions and balanced distribution. Avoid partition per QID.

## Progressive deployment

Exact local → HDFS/YARN on one machine → multiple machines if volume/latency warrants → multiple autonomous clusters. HDFS distributes blocks inside a cluster; it does not itself provide sovereign federation across organizations. LattiK exchanges pinned maps and references; no global master authority. Replication and backups are distinct. Test HA, restoration and security before durable production use. MongoDB and BigQuery remain course experiments, not mandatory dependencies; never send private data to cloud without explicit decision.

---
[Home](Home) · [Roadmap](Roadmap)

## P2 implemented profile

Two Streaming jobs implement distinct composite membership keys followed by group counts. Local exact comparison passed, actual HDFS/YARN and restart remain unqualified. The lab belongs exclusively to LattiK; no kOA-Linux-Koali changes. See [Hadoop P2](Hadoop-P2).
