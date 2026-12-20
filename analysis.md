# What counts as one character?

[Comparison table](results/results_table.csv) · [Inputs](test_strings.txt)

## Length and indexing

In Chapter 6 we studied characters, strings and arrays. Our question was what we get when we read one element at index `i`.

All four programs counted five elements in `Hello`. For `čćšžđ`, C++ counted ten because each letter takes two bytes in our UTF-8 file. In `Džemal Bijedić`, only `ž` and `ć` take two bytes, so C++ counted 16 while the other programs counted 14.

The difference is easier to see in S05, the emoji 😀.

| Program | Unit counted | Length | Decimal values |
|---|---|---:|---|
| Python | Unicode code point | 1 | 128512 |
| JavaScript | UTF-16 code unit | 2 | 55357 56832 |
| C# | UTF-16 code unit | 2 | 55357 56832 |
| C++ | Byte in our UTF-8 file | 4 | 240 159 152 128 |

A code point is a number assigned to a character in Unicode. One code point can take more than one unit to store. Several code points can also form a single visible character, called a grapheme cluster. For example, S06 contains a thumb and a skin tone. S07 contains the two parts of a flag. In S12, four ASCII characters and these two symbols give lengths of 8, 12, 12 and 20.

## Reversing and taking the first three units

Our loop reads the last element first and stops after index zero. For S05, Python copies one element. JavaScript and C# put 56832 before 55357. C++ reverses all four bytes. These reversed sequences cannot display the original emoji.

Python keeps the single emoji intact, but reversing S06 puts the skin tone first. Reversing S07 swaps the two parts of the flag.

For S02, the first three bytes in C++ are 196, 141 and 196. The first two form `č`. The third is only the start of `ć`. Python, JavaScript and C# return `čćš`. For the family in S13, all four programs cut the sequence short.

## Uppercase and equality

- S04 becomes `STRASSE` in Python and JavaScript. C# and C++ return `STRAßE` in this run. The C++ loop converts one byte at a time and leaves S02 unchanged.
- S08 ends with `é`. S09 ends with `e` and a separate accent. The original strings compare as unequal in all four programs.
- S10 starts with `Č`. S11 starts with `C` and a separate mark. They also compare as unequal. The mark takes one of the first three positions in Python, JavaScript and C#.

## Three recommendations for a Bosnian name field

1. Define the 20-character limit using visible characters. Five letters in S02 already take ten bytes.
2. Use the same counting rule in the browser and on the server. Check both spellings of `Čolo` near the limit.
3. Check the storage size separately. Twenty copies of `ć` need 40 UTF-8 bytes. Warn the user before cutting a name short.

## Limits and sources

These results cover the 13 inputs and the [versions](results/versions.txt) we tested. The length reported by a program does not tell us how much memory it allocates. The form recommendations are based on the string tests. We did not build a web form.

- CS305 slides, Chapter 6, slides 12–17 and 24–27. Characters, strings and array indexing.
- CS305 slides, Chapter 8, slides 26–37. Counter-controlled loops.
- CS305 slides, Chapter 9, slides 4–7. Functions and parameters.
- Language references for the units in the table — [Python](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str), [JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length), [C#](https://learn.microsoft.com/en-us/dotnet/standard/base-types/character-encoding-introduction) and [C++](https://en.cppreference.com/w/cpp/string/basic_string/size.html).
