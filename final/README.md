# CS305 Project 5 — S2-G12

Read S2-G12.pdf for the report and references. Open evidence/results.csv for all 360 measurements. Demo.html runs offline in a modern browser and models string operations using JavaScript. Its uppercase examples use the recorded results.

## Reproduce the experiment

From this directory, run `python3 run.py` with Python 3.9+, Node.js with Intl.Segmenter, a C++17 compiler and either .NET SDK 10 or Mono (mcs and mono). The runner checks data/cases.tsv, runs the programs in src/ and compares my-run/results.csv with the archived table.

With Python alone, run `python3 run.py --from-logs` to reconstruct replayed/results.csv from the saved logs without executing the probes.

## Evidence

Both runs produced identical logs and CSV files. The original environment is in evidence/versions.txt and the second in evidence/versions-mono.txt. The terminal captures in evidence/screenshots/ document the original run.

Each language TSV records ID, length, reversed units, first three units, uppercase units and exact equality (1 for true). Text units are hexadecimal. The grapheme reference records ID, count, prefix, reversal and NFC equality.
