#!/usr/bin/env bash
set -euo pipefail
# Run inside the isolated Hadoop lab. Caller stages source ZIP and tools here.
cd "$(dirname "$0")"
run_id=${1:?Unique run ID required}
[[ $run_id =~ ^[A-Za-z0-9-]+$ ]] || exit 2
[[ ! -e evidence ]] || { echo 'Existing run; choose a new ID' >&2; exit 1; }
mkdir evidence
exec > >(tee evidence/run.log) 2>&1
hadoop version | tee evidence/hadoop-version.txt
java -version 2>&1 | tee evidence/java-version.txt
python3 --version | tee evidence/python-version.txt
hdfs getconf -confKey fs.defaultFS | tee evidence/default-fs.txt
grep -q '^hdfs://' evidence/default-fs.txt
hdfs dfsadmin -report | tee evidence/hdfs-report.txt
yarn node -list | tee evidence/yarn-nodes.txt
grep -q 'RUNNING' evidence/yarn-nodes.txt
python3 fixture.py prepare source.zip evidence/fixture > evidence/fixture-summary.json
base=/user/lattik/p2/$run_id
if hdfs dfs -test -e "$base"; then echo 'HDFS run exists; refusing overwrite'; exit 1; fi
hdfs dfs -mkdir -p "$base/input"
hdfs dfs -put evidence/fixture/observations.ndjson "$base/input/observations.ndjson"
hdfs dfs -cat "$base/input/observations.ndjson" | sha256sum > evidence/hdfs-input-sha256.txt
[[ $(cut -d' ' -f1 evidence/hdfs-input-sha256.txt) == $(sha256sum evidence/fixture/observations.ndjson | cut -d' ' -f1) ]]
# Keep normalized provenance in HDFS; no canonical writes. Two distinct MR jobs.
shopt -s nullglob
jars=("$HADOOP_HOME"/share/hadoop/tools/lib/hadoop-streaming-*.jar)
[[ ${#jars[@]} == 1 ]] || { echo 'Expected one Streaming JAR'; exit 1; }
job() {
    local name=$1 input=$2 output=$3 mapper=$4 reducer=$5
    hadoop jar "${jars[0]}" \
        -D mapreduce.framework.name=yarn \
        -D mapreduce.job.name="LattiK-P2-$name-$run_id" \
        -D mapreduce.job.reduces=2 \
        -D mapreduce.input.fileinputformat.split.maxsize=262144 \
        -files "$(pwd)/streaming.py" \
        -input "$input" -output "$output" \
        -mapper "python3 streaming.py $mapper" -reducer "python3 streaming.py $reducer" \
        2>&1 | tee "evidence/$name-job.log"
    hdfs dfs -test -e "$output/_SUCCESS"
    local app
    app=$(grep -oE 'application_[0-9]+_[0-9]+' "evidence/$name-job.log" | sort -u)
    [[ $app =~ ^application_[0-9]+_[0-9]+$ ]] || { echo 'Missing or ambiguous YARN application ID'; exit 1; }
    yarn application -status "$app" 2>&1 | tee "evidence/$name-yarn-status.txt"
    grep -Eq 'State[[:space:]]*:[[:space:]]*FINISHED' "evidence/$name-yarn-status.txt"
    grep -Eq 'Final-State[[:space:]]*:[[:space:]]*SUCCEEDED' "evidence/$name-yarn-status.txt"
    printf '%s\n' "$app" > "evidence/$name-application-id.txt"
}
job members "$base/input" "$base/members" map-members reduce-members
job counts "$base/members" "$base/counts" map-counts reduce-counts
[[ $(cat evidence/members-application-id.txt) != $(cat evidence/counts-application-id.txt) ]]
hdfs dfs -get "$base/members" evidence/members
hdfs dfs -get "$base/counts" evidence/counts
python3 fixture.py verify evidence/fixture evidence/members evidence/counts | tee evidence/verification.json
hdfs dfs -ls -R "$base" > evidence/hdfs-files.txt
printf '%s\n' "$base" > evidence/hdfs-run-path.txt
printf '%s\n' 'P2 YARN jobs and exact output comparison passed; restart persistence not yet tested.'
