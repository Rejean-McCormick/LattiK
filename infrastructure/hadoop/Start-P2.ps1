# Explicitly requested local Docker lab. Image build can download Ubuntu packages.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$SourceZip,
    [string]$HadoopTarball,
    [ValidatePattern('^[0-9a-fA-F]{128}$')][string]$HadoopSha512,
    [switch]$Build,
    [switch]$Initialize,
    [switch]$VerifyPersistence,
    [string]$EvidenceRoot = "$HOME\Downloads\LattiK-P2-runs"
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path "$PSScriptRoot\..\..").Path
$compose = Join-Path $PSScriptRoot 'compose.yaml'
function Invoke-Docker {
    & docker @args
    if ($LASTEXITCODE -ne 0) { throw "Docker failed ($LASTEXITCODE): $args" }
}
function DC { Invoke-Docker compose -f $compose @args }
$source = (Resolve-Path -LiteralPath $SourceZip).Path
$env:HADOOP_VERSION = '3.5.0'
if ($Build) {
    if (!$HadoopTarball -or !$HadoopSha512) { throw 'Build requires official Hadoop 3.5.0 binary tarball and independently verified SHA-512.' }
    $tar = (Resolve-Path -LiteralPath $HadoopTarball).Path
    if ((Get-FileHash -LiteralPath $tar -Algorithm SHA512).Hash -ne $HadoopSha512) { throw 'Tarball checksum mismatch.' }
    $dest = Join-Path $PSScriptRoot 'hadoop.tar.gz'
    if (Test-Path -LiteralPath $dest) {
        if ((Get-FileHash -LiteralPath $dest -Algorithm SHA512).Hash -ne $HadoopSha512) { throw 'Existing build tarball differs; no overwrite.' }
    } else { Copy-Item -LiteralPath $tar -Destination $dest }
    $env:HADOOP_SHA512 = $HadoopSha512
    DC build hadoop
} else {
    Invoke-Docker image inspect 'lattik-hadoop:3.5.0' --format '{{.Id}}'
}
if ($Initialize) {
    # Never initialize while the service is running. Existing initialized volume is a no-op.
    $running = DC ps --status running -q hadoop
    if ($running) { throw 'Stop the isolated LattiK service before requesting initialization.' }
    DC run --rm --no-deps hadoop init
}
DC up -d --no-build --wait --wait-timeout 360 hadoop
$cid = (DC ps -q hadoop | Select-Object -Last 1).Trim()
if (!$cid) { throw 'No Hadoop container found.' }
$id = (Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + ([guid]::NewGuid().ToString('N').Substring(0,8))
$remote = "/work/$id"
$local = Join-Path $EvidenceRoot $id
New-Item -ItemType Directory -Path $local | Out-Null
DC exec -T hadoop mkdir $remote
Invoke-Docker cp $source "${cid}:${remote}/source.zip"
foreach ($name in @('streaming.py','fixture.py','run-p2.sh')) {
    Invoke-Docker cp (Join-Path "$root\engines\hadoop" $name) "${cid}:${remote}/$name"
}
Invoke-Docker cp (Join-Path $root 'tools\build_unesco_map.py') "${cid}:${remote}/build_unesco_map.py"
DC exec -T -u root hadoop chmod 0644 "$remote/source.zip" "$remote/streaming.py" "$remote/fixture.py" "$remote/run-p2.sh" "$remote/build_unesco_map.py"
# Bash reads a normalized copy; docker cp may stage read-only root-owned files.
DC exec -T hadoop bash -c 'tr -d "\r" < "$1/run-p2.sh" > "$1/run-linux.sh"' _ $remote
$failure = $null
try {
    DC exec -T hadoop bash "$remote/run-linux.sh" $id
    if ($VerifyPersistence) {
        # Explicit user opt-in. Service/volume stays in place, no down -v.
        DC restart hadoop
        DC up -d --no-build --wait --wait-timeout 360 hadoop
        DC exec -T hadoop bash -c 'set -euo pipefail; cd "$1/evidence"; b=$(cat hdfs-run-path.txt); hdfs dfs -test -e "$b/members/_SUCCESS"; hdfs dfs -test -e "$b/counts/_SUCCESS"; hdfs dfs -cat "$b/input/observations.ndjson" | sha256sum > restart-input-sha256.txt; cmp hdfs-input-sha256.txt restart-input-sha256.txt; hdfs dfs -get "$b/members" restart-members; hdfs dfs -get "$b/counts" restart-counts; python3 ../fixture.py verify fixture restart-members restart-counts > restart-verification.json' _ $remote
    }
} catch { $failure = $_ }
try { Invoke-Docker cp "${cid}:${remote}/evidence/." $local } catch { Write-Warning "Evidence copy failed: $_"; if (!$failure) { $failure = $_ } }
Write-Host "Evidence: $local"
Write-Host "HDFS run: /user/lattik/p2/$id"
if ($failure) { throw $failure }
Write-Host 'SUCCESS: P2 MapReduce output verified against P1.' -ForegroundColor Green
if ($VerifyPersistence) { Write-Host 'Restart persistence also verified.' -ForegroundColor Green }
