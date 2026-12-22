# CS305 Project 5 — S2-G12

S2-G12.pdf covers all 12 cases, including T11 and T12. Open evidence/results.csv for all 240 measurements. Demo.html runs offline in a modern browser and models string operations using JavaScript. Its uppercase examples use the recorded results.

## Reproduce the experiment

From this directory, run `python3 run.py` with Python 3.9+, Node.js with Intl.Segmenter, a C++17 compiler and a .NET SDK with the net10.0 targeting pack and .NET 10 runtime. The runner checks data/cases.tsv, runs the programs in src/ and compares my-run/results.csv with the archived table.

On Windows, open the x64 Native Tools Command Prompt for Visual Studio in this folder and run the following commands. The recorded run used MSVC, .NET SDK 11.0.100 and runtime 10.0.15.

~~~bat
set CXX=cl
python run.py
python test_results.py
python run.py --from-logs
~~~

With Python alone, run `python3 run.py --from-logs` to reconstruct replayed/results.csv from the saved logs without running the test programs.

## Evidence

Case IDs follow input order from T01 to T12. The Windows environment log retains the digest of the original input before renumbering. The current input digest is in data/sha256.txt. The environment is recorded in evidence/versions.txt and the runner output in evidence/run.txt.

Each language TSV records ID, length, reversed units, first three units, uppercase units and exact equality (1 for true). Text units are hexadecimal. The grapheme reference records ID, count, prefix, reversal and NFC equality.

## Additional cases

- T11 compares decomposed Mačka with Mačka. The three-unit prefix ends before the combining caron in all four languages. NFC makes the pair equal.
- T12 places a joined emoji between A and B. The input has three grapheme clusters, five code points, seven UTF-16 units and thirteen UTF-8 bytes.

Run python3 test_results.py after a live run to check both cases and compare the entire CSV with the saved results.
