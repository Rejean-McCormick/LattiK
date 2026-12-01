#!/usr/bin/env bash
set -euo pipefail
state=/var/lib/lattik
if [[ ${1:-} == init ]]; then
    if [[ -f "$state/name/current/VERSION" ]]; then
        echo 'Already initialized; no formatting performed.'; exit 0
    fi
    if [[ -n $(find "$state" -mindepth 1 -maxdepth 1 -print -quit) ]]; then
        echo 'Refusing to format nonempty uninitialized volume.' >&2; exit 1
    fi
    mkdir -p "$state/name" "$state/data" "$state/tmp" "$state/yarn/local" "$state/yarn/logs"
    hdfs namenode -format -nonInteractive
    exit 0
fi
[[ ${1:-} == serve ]] || { echo 'Expected init or serve' >&2; exit 1; }
[[ -f "$state/name/current/VERSION" ]] || { echo 'Initialize explicitly before starting.' >&2; exit 1; }
export HADOOP_LOG_DIR=/opt/hadoop/logs HADOOP_PID_DIR=/tmp YARN_LOG_DIR=/opt/hadoop/logs YARN_PID_DIR=/tmp
export HDFS_NAMENODE_OPTS="-Xmx512m" HDFS_DATANODE_OPTS="-Xmx384m"
export YARN_RESOURCEMANAGER_OPTS="-Xmx512m" YARN_NODEMANAGER_OPTS="-Xmx512m"
stop() {
    yarn --daemon stop nodemanager || true
    yarn --daemon stop resourcemanager || true
    hdfs --daemon stop datanode || true
    hdfs --daemon stop namenode || true
}
trap 'exit 0' TERM INT
trap stop EXIT
hdfs --daemon start namenode
hdfs --daemon start datanode
yarn --daemon start resourcemanager
yarn --daemon start nodemanager
while sleep 5; do
    jps | grep -q ' NameNode$' || exit 1
    jps | grep -q ' DataNode$' || exit 1
    jps | grep -q ' ResourceManager$' || exit 1
    jps | grep -q ' NodeManager$' || exit 1
done
