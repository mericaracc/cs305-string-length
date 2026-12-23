# CS305 Project 5 — How long is this string?

S2-G12 · Atacan Acar, Meriç Araç, Yunus Yedek

[S2-G12.pdf](S2-G12.pdf) describes the experiment. [results.csv](evidence/results.csv) contains the 240 measurements for 12 inputs in Python, JavaScript, C# and C++. Open [Demo.html](Demo.html) offline to explore the examples. The demo models string operations in JavaScript and uses recorded uppercase results.

## Run on Windows

Use the x64 Native Tools Command Prompt for Visual Studio with MSVC, Python 3.9+, Node.js with Intl.Segmenter, a .NET SDK with the net10.0 targeting pack and the .NET 10 runtime. From the folder containing this README run

```bat
python run.py
```

The runner checks the SHA-256 of data/cases.tsv before running the programs in src/. It writes fresh logs, versions and the combined table to my-run/. The last line should read `Archived CSV match: True`.

The PDF describes the original run and its replay check. This version runs the experiments directly. The JavaScript test also computes the grapheme and NFC reference with its `--reference` option.

## Evidence

- [versions.txt](evidence/versions.txt) lists the original tool versions and build options. [run.txt](evidence/run.txt) records the console output.
- [input-bytes.tsv](evidence/input-bytes.tsv) records the input bytes. Each language log contains ID, length, reversal, first three units, uppercase and exact equality. Hexadecimal preserves incomplete UTF-8 and UTF-16 sequences.
- [graphemes.tsv](evidence/graphemes.tsv) contains ID, grapheme count, first three clusters, reversal and NFC equality. A 1 means the pair matched.
