# P2 — Standalone Hadoop lab and exact UNESCO equivalence

Status: implemented streaming tasks; exact local CLI comparison passed; Docker/HDFS/YARN/MapReduce execution and restart pending on the owner's host. No change to kOA-Linux-Koali or other repositories. Hadoop is an optional LattiK execution engine, never a canonical semantic dependency.

## Design

The lab uses a single Linux container with Apache Hadoop 3.5.0 (candidate version pinned by the project), OpenJDK 17, Python 3, HDFS NameNode/DataNode and YARN ResourceManager/NodeManager. The build expects an official binary tarball with an independently obtained SHA-512 checksum. Ubuntu base and apt package versions are not fully locked: capture image identity and installed versions before drawing performance conclusions. No Hortonworks, SSH, host port publishing, cloud, shared platform changes, or automatic Git operations. This internal Docker network is not a security boundary for hostile users; SIMPLE authentication is for isolated single-user experiments only. One DataNode and one replica provide no machine-failure tolerance. Do not expose this lab or use it for production. Target: Linux containers in Docker Desktop or Docker Engine with Compose v2; about 6 GiB container limit, 4 CPUs and ample disk (suggest 20 GiB free for this small lab; later corpora require separate capacity planning).

## Pipeline

1. `fixture.py prepare` reads the authorized EncyK snapshot ZIP in two passes. It writes territory and anchor rows plus each observed `broader` or `related` occurrence, with complete branch membership sets and source field/index provenance. It invokes the unchanged local P1 builder separately to create an exact comparison oracle. Fixture preparation, membership joins and the oracle are local and in-memory; this is a reference-corpus qualification only, not a scalable ingestion implementation.
2. `hdfs dfs -put` stores the NDJSON, checks a full SHA-256 readback, and preserves the normalized source observations in a unique HDFS run namespace.
3. Job **members**: mapper emits composite keys `[kind,scope,member]`; Hadoop shuffle sorts/groups full keys; reducer emits each distinct key once. This builds directed edge identity sets, outgoing/incoming indexes, gateway witnesses, typed ordered corridor witnesses and distinct interbranch pairs. Full composite keys distribute high-degree nodes; no reducer stores an entire witness list. Two reducers in the lab, not a production recommendation.
4. Job **counts**: mapper removes the member dimension and reducer counts distinct members of each group. This produces corridor sizes, landmark incidence, degree indexes and scalar statistics. The second job can still have hot groups; measure skew and consider partial aggregation later. Zero-count groups are absent, equivalent to zero in the fixture manifest.
5. Retrieve both HDFS outputs and verify every key/value, not merely totals, against P1. Each output must have `_SUCCESS`; both job logs must identify different YARN applications with FINISHED / SUCCEEDED status. No local mode substitution. Output is a flat derived representation with witness IDs; the source observations and deterministic edge IDs provide expansion. No new canonical format, assertion or proof. Coverage is the same partial UNESCO scope as P1.
6. Optional explicit restart checks HDFS input bytes and both output key sets after restarting the same isolated service. It does not test machine failure, restore from backup or cluster HA.

## Run on Windows (PowerShell 7)

Install Docker Desktop with Linux containers / WSL2 if not already available, or use another authorized Docker Engine. Obtain the official Hadoop 3.5.0 binary `hadoop-3.5.0.tar.gz` and official SHA-512 separately from Apache. Verify authenticity using Apache's published signatures/checksums; the expected digest is supplied by the owner, not fabricated or derived from the untrusted local file. The package is not bundled. First run from the LattiK checkout:

```powershell
& .\infrastructure\hadoop\Start-P2.ps1 `
    -SourceZip 'C:\path\EncyKlopedia_Code_snapshot.zip' `
    -HadoopTarball "$HOME\Downloads\hadoop-3.5.0.tar.gz" `
    -HadoopSha512 '<128 hexadecimal characters from Apache>' `
    -Build -Initialize -VerifyPersistence
```

`-Build` is the only step that may download the Ubuntu image/packages; it requires explicit invocation, no GitHub access. Hadoop tarball is copied into the ignored lab directory only if it matches the expected digest. `-Initialize` explicitly creates an HDFS filesystem in the dedicated named volume only if empty; it refuses a nonempty uninitialized volume and never reformats an initialized one. Later runs omit `-Build -Initialize` and use the same local image/volume. No data is deleted automatically. Keep the Docker volume and evidence. Stop without removing the volume:

```powershell
docker compose -f .\infrastructure\hadoop\compose.yaml stop hadoop
```

Never use `down -v`, remove the named volume, format the NameNode or delete run data without a separate owner decision. Evidence is copied to `Downloads/LattiK-P2-runs/<run-id>`, including versions, input digests, HDFS report, job logs/counters, YARN application statuses, output hashes, exact comparison and optional restart comparison. The container's copied source and local run directory remain until explicitly managed. Do not publish evidence or corpora without rights review. Use `docker compose ... logs hadoop` if startup fails; absence of a successful run report is not qualification.

## Local result and limits

See the repository file `examples/hadoop-p2-local-result.json`. The 88-territory UNESCO fixture yielded 101,924 unique membership rows and 13,506 group counts, exactly matching the P1 oracle. The 16,926 typed directed triples include 8,405 non-shared-branch relations. 1,972 typed ordered corridors and 3,256 gateway candidates are reproduced. Three streaming unit tests cover duplicates/inverses, multi-membership/outside-inventory and invalid input. Local Python/sort tests do not test Docker, Hadoop shuffle, YARN, HDFS persistence or distributed speed. No corpus included.

Next: run the lab, inspect actual evidence and qualify restart; then design a partitioned ingestion adapter for Wikidata/Wikipedia using measured limits. Never scale the local oracle to the full world corpus. Spark remains a separate later workstream. SCI 1017 prescribed assessments are not replaced by this parallel experiment.

---
[Home](Home) · [Roadmap](Roadmap)
