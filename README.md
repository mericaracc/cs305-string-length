# How long is this string?

**CS305 · Programming Languages · Project 5 · S2-G12**

[Results table](results/) · [Analysis](docs/analysis.md) · [Test inputs](data/) · [Run the experiment](#run-the-experiment)

How does each language define string length, and what happens when a program processes Bosnian names, accented letters or emoji one unit at a time?

| Input | Python | JavaScript | C# | C++ |
|:---|---:|---:|---:|---:|
| `Hello` | 5 | 5 | 5 | 5 |
| `čćšžđ` | 5 | 5 | 5 | 10 |
| `😀` | 1 | 2 | 2 | 4 |
| `👍🏽` | 2 | 4 | 4 | 8 |
| `👨‍👩‍👧` | 5 | 8 | 8 | 18 |

A single visible emoji can occupy several units. The four programs use each language's ordinary string operations so we can see where those units diverge.

## Experiment

We measure length, reverse order, the first three units and uppercase conversion on [13 UTF-8 inputs](data/test_strings.txt). Two additional comparisons test visually identical strings in composed and decomposed forms. The raw logs include the input and hexadecimal units so the results can be checked independently of font rendering.

| Probe | Unit counted | Operations |
|:---|:---|:---|
| [Python](probes/string_probe.py) | Unicode code point | `len`, slicing, `upper`, `==` |
| [JavaScript](probes/string_probe.js) | UTF-16 code unit | `length`, `split("")` and `reverse`, `slice`, `toUpperCase`, `===` |
| [C#](probes/csharp/StringProbe.cs) | UTF-16 code unit | `Length`, `Array.Reverse`, `Substring`, `ToUpperInvariant`, `==` |
| [C++](probes/string_probe.cpp) | Byte in the UTF-8 input | `std::string::length`, reverse byte loop, `substr`, `toupper`, `==` |

## Run the experiment

On macOS or Linux, use Bash, Python 3.9+, Node.js, a C++17 compiler and the .NET 8 SDK. No Python or npm packages are required. See the [recorded versions](results/versions.txt) for the reference environment.

```bash
git clone https://github.com/mericaracc/cs305-string-length.git
cd cs305-string-length
./run_all.sh
```

The script checks the input bytes, builds and runs all four probes, validates 67 records per language and prints the path to a fresh directory under `build/`. Set `CXX=g++` or `CXX=clang++` to choose a compiler. A normal run leaves the committed evidence untouched.

| Task | Command |
|:---|:---|
| Verify the input file and its row order | `python3 tools/make_strings.py` |
| Rebuild the original input from Unicode escapes | `python3 tools/make_strings.py --write` |
| Check that the tables match the raw logs, using Python alone | `python3 tools/merge_results.py --check` |
| Replace the saved evidence after a successful run | `./run_all.sh --update` |

## Evidence

- [One comparison table](results/README.md) contains all 54 cross-language comparisons. The [CSV](results/all_results.csv) includes the original input observations and hexadecimal units.
- [Raw logs](results/raw/) preserve stdout for each program. Some C++ operations produce invalid UTF-8 bytes. Use the rendered table to read these as hex escapes.
- [Input bytes](results/input.hex) and [code points](data/README.md) distinguish sequences that look identical on screen.
- [Findings and references](docs/analysis.md) connect the measurements to chapter 6 and the design of a 20-character name field.

**Group S2-G12** · Yunus Yedek, Meriç Araç, Atacan Acar
