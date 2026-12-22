# How long is this string? — Option A

This folder is self-contained. Run each program from here. The four programs read the same 12 rows of [cases.tsv](cases.tsv) and print one row per case. No shared runner or third-party packages are needed.

## Reproduce the results

Check the input before running. The UTF-8 file has three tab-separated fields per line (ID, text, comparison text). Its SHA-256 should be:

    54c27040a320aaed4413f61b1f86ac5c8cf1b366894c715403f5070f3a7ef6de

On macOS, use a terminal in this folder. On Linux use sha256sum for the first command.

    shasum -a 256 cases.tsv
    python3 probe.py
    node probe.mjs
    dotnet run --project Probe.csproj -c Release
    c++ -std=c++17 -Wall -Wextra probe.cpp -o probe
    ./probe

On Windows, use an x64 Native Tools Command Prompt for Visual Studio.

    certutil -hashfile cases.tsv SHA256
    python probe.py
    node probe.mjs
    dotnet run --project Probe.csproj -c Release
    cl /EHsc /std:c++17 /utf-8 /W4 probe.cpp
    probe.exe

C# needs an SDK that can target net10.0 and the .NET 10 runtime. The recorded Windows run used CPython 3.14.0, Node.js 26.14.0, .NET SDK 11.0.100 with runtime 10.0.15, and MSVC 19.52.37029 x64.

## What to check

Compare each program's 12 lines with its block in [results.csv](results.csv). The table has 48 rows and five measurements per row. Match by ID and language. Equal is 1 for exact equality and 0 otherwise. Seven pairs match in each language.

ReverseHex, First3Hex and UpperHex show the actual units in hexadecimal so a broken sequence survives copying. T08 is a smiling face. Python reverses one code point (1F600), JavaScript and C# reverse two UTF-16 units (DE00 D83D), and C++ reverses four UTF-8 bytes (80 98 9F F0). The last two sequences are invalid.

- [Python str](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str) counts code points. [CPython](https://peps.python.org/pep-0393/) uses one, two or four bytes per code point depending on the string.
- [JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length) indexes UTF-16 units. [C#](https://learn.microsoft.com/en-us/dotnet/standard/base-types/character-encoding-introduction) stores them as 16-bit char values. In T12 both prefixes end in D83D, half a surrogate pair.
- [C++ std::string](https://en.cppreference.com/w/cpp/string/basic_string/size.html) counts char elements. Here each holds a byte of the UTF-8 file. The C locale uppercases ASCII letters byte by byte, leaving čćšžđ unchanged.
- T14 tests casing. Python and JavaScript expand ß to SS. The tested C# invariant mapping and C++ byte loop keep ß.
- T19 places a caron after c. All four prefixes stop at Mac. T20 joins two emoji with a zero-width joiner. Even a cut between code points can split a visible character.

## A 20-character Bosnian name field

1. Normalize both spellings before comparing names and preserve diacritics.
2. Count visible character clusters consistently in the browser and server. Accept T15 and T16, reject T17.
3. Keep the full input when it exceeds the limit and explain the excess instead of cutting the name.

These are form recommendations. The programs measure only the five operations on the original strings.
