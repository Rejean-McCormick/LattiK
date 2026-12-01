FROM ubuntu:24.04
ARG HADOOP_VERSION=3.5.0
ARG HADOOP_SHA512
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends openjdk-17-jdk-headless python3 ca-certificates procps bash && rm -rf /var/lib/apt/lists/*
COPY hadoop.tar.gz /tmp/hadoop.tar.gz
RUN test -n "$HADOOP_SHA512" && echo "$HADOOP_SHA512  /tmp/hadoop.tar.gz" | sha512sum -c - && mkdir /opt/hadoop && tar -xzf /tmp/hadoop.tar.gz -C /opt/hadoop --strip-components=1 && rm /tmp/hadoop.tar.gz && test -f "/opt/hadoop/share/hadoop/common/hadoop-common-${HADOOP_VERSION}.jar" && ln -s "$(dirname $(dirname $(readlink -f $(command -v java))))" /opt/java
ENV JAVA_HOME=/opt/java HADOOP_HOME=/opt/hadoop HADOOP_CONF_DIR=/opt/hadoop/etc/hadoop HADOOP_MAPRED_HOME=/opt/hadoop HADOOP_COMMON_HOME=/opt/hadoop HADOOP_HDFS_HOME=/opt/hadoop HADOOP_YARN_HOME=/opt/hadoop PATH=/opt/hadoop/bin:/opt/hadoop/sbin:$PATH
COPY conf/ /opt/hadoop/etc/hadoop/
COPY entrypoint.sh /opt/entrypoint.sh
RUN useradd -m -u 10001 lattik && mkdir -p /var/lib/lattik /opt/hadoop/logs /work && chown -R lattik:lattik /var/lib/lattik /opt/hadoop/logs /work && sed -i 's/\r$//' /opt/entrypoint.sh && chmod +x /opt/entrypoint.sh
USER lattik
WORKDIR /work
ENTRYPOINT ["/opt/entrypoint.sh"]
CMD ["serve"]
