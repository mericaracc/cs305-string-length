# How long is this string?

CS305 · Project 5 · S2-G12

Yunus Yedek, Meriç Araç, Atacan Acar

## Option A for review

[Run the four standalone programs](option-a/) on the same 12 inputs. Each program prints 12 rows. Compare them with the [single results table](option-a/results.csv).

## Final project

[12-case report](final/S2-G12.pdf) · [12-case results](final/evidence/results.csv) · [Experiment files and instructions](final/) · [Offline demo](final/Demo.html)

Run `python3 final/run.py` to reproduce the four-language comparison. The final version includes 240 measurements and a grapheme reference. Download Demo.html and open it locally to explore the examples.

## Original 13-case experiment

**Research question**
What does each language count as one element of a string, and how does that affect text such as Bosnian names?

[Results table](results/results_table.csv) · [Analysis](analysis.md) · [Test strings](test_strings.txt) · [Versions](results/versions.txt)

## Experiment

We used the same 13 strings in [Python](src/string_probe.py), [JavaScript](src/string_probe.js), [C#](src/StringProbe.cs) and [C++](src/string_probe.cpp).

For each string, we measured its length, reversed it with a loop, took its first three units and converted it to uppercase. We then compared S08 with S09 and S10 with S11. Each pair looks alike but uses different character codes.

| Input | Python | JavaScript | C# | C++ |
|---|---:|---:|---:|---:|
| Hello | 5 | 5 | 5 | 5 |
| čćšžđ | 5 | 5 | 5 | 10 |
| 😀 | 1 | 2 | 2 | 4 |
| 👍🏽 | 2 | 4 | 4 | 8 |

## Run the programs

Use a terminal in the project folder on macOS or Linux. You need Python 3, Node.js, a C++17 compiler and the .NET 8 SDK. The commands below save a new run in `build/` and keep the original results.

```bash
mkdir -p build
python3 src/string_probe.py > build/python.txt
node src/string_probe.js > build/javascript.txt
c++ -std=c++17 src/string_probe.cpp -o build/string_probe
./build/string_probe > build/cpp.txt
dotnet build src/StringProbe.csproj -c Release -o build/csharp
dotnet build/csharp/StringProbe.dll > build/csharp.txt
```

## Input and output

Keep `test_strings.txt` in UTF-8 without a byte order mark. Each line contains one ID, a tab and a nonempty string. Each ID from S01 to S13 appears once. Array position 0 is unused so S08 always goes into position 8, regardless of row order.

Each [Python](results/python.txt), [JavaScript](results/javascript.txt), [C#](results/csharp.txt) and [C++](results/cpp.txt) log has 67 rows. The first 65 contain the input and four measurements for each sample. The last two contain the comparisons.

The [CSV](results/results_table.csv) puts the four outputs side by side. Some operations split a character. When the output cannot be displayed, the table shows its decimal codes from the last column of the raw log. The original C++ log contains invalid UTF-8 in those cases.
