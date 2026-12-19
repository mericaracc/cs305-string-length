#!/usr/bin/env bash
# Run from any directory. Only --update replaces the checked-in evidence.
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
if [[ $# -gt 1 || ( $# -eq 1 && "$1" != --update ) ]]; then
    echo "Usage: ./run_all.sh [--update]" >&2
    exit 2
fi
export DOTNET_NOLOGO=1 DOTNET_CLI_TELEMETRY_OPTOUT=1 PYTHONIOENCODING=utf-8
CXX=${CXX:-c++}
for tool in python3 node "$CXX" dotnet; do
    command -v "$tool" >/dev/null || { echo "Missing tool: $tool" >&2; exit 1; }
done
python3 tools/make_strings.py
mkdir -p build
run=$(mktemp -d "$root/build/run.XXXXXX")
out="$run/results"
mkdir -p "$out/raw"
cp data/test_strings.txt "$run/"
{
    date -u '+UTC %Y-%m-%dT%H:%M:%SZ'
    uname -srm
    if command -v sw_vers >/dev/null; then printf "macOS "; sw_vers -productVersion; fi
    python3 --version
    node -p '"Node.js " + process.version + " (V8 " + process.versions.v8 + ")"'
    "$CXX" --version | head -n 1
    echo "C++ flags: -std=c++17"
    printf '.NET SDK '
    dotnet --version
    dotnet --list-runtimes | awk '$1 == "Microsoft.NETCore.App" {print $1, $2}'
} > "$out/versions.txt"

"$CXX" -std=c++17 probes/string_probe.cpp -o "$run/string_probe"
dotnet build probes/csharp/StringProbe.csproj -c Release -o "$run/csharp" \
    -p:UseSharedCompilation=false --nologo
(
    cd "$run"
    python3 "$root/probes/string_probe.py" > "$out/raw/python.tsv"
    node "$root/probes/string_probe.js" > "$out/raw/javascript.tsv"
    dotnet csharp/StringProbe.dll > "$out/raw/csharp.tsv"
    ./string_probe > "$out/raw/cpp.tsv"
)
python3 tools/merge_results.py "$out"
if [[ ${1:-} == --update ]]; then
    mkdir -p results/raw
    cp "$out"/raw/*.tsv results/raw/
    cp "$out"/{versions.txt,input.hex,all_results.csv,README.md} results/
    echo "Updated results/ from this run."
fi
echo "Run saved in $out"
