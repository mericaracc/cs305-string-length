# What the string operations measure

[Results](../results/) · [Code points](../data/) · [Raw units](../results/all_results.csv)

Chapter 6 asks what a string type exposes to a programmer. One way to answer is to predict which element indexing selects. In these probes, length counts those elements, reversal changes their order and slicing selects the first three. A displayed character can span several elements.

## Why length differs

- **S01, S02 and S03.** ASCII provides the control. Each letter in `Hello` occupies one unit in all four programs. The five letters in `čćšžđ` occupy ten UTF-8 bytes. In `Džemal Bijedić`, only `ž` and `ć` need a second byte, so C++ counts 16 where the other programs count 14.
- **S05.** The single code point U+1F600 is represented as the UTF-16 pair `D83D DE00` or the UTF-8 bytes `F0 9F 98 80`. The length results of 1, 2 and 4 follow directly from the unit each program counts.
- **S06, S07 and S12.** The skin tone is a separate code point. The flag consists of two regional indicators. Each sequence can display as one symbol. The mixed input combines four ASCII characters with both sequences, yielding 8 code points, 12 UTF-16 units and 20 bytes.
- **S13.** Two zero-width joiners connect three people. The sequence has five code points, eight UTF-16 units and eighteen bytes. Rendering as one family depends on the font and platform.

## What reversal and slicing break

For S05, JavaScript and C# reverse the two halves of the UTF-16 pair. The console can show replacement characters. The table recovers the two individual units from the hex column. C++ reverses four bytes, placing a continuation byte first. The raw output is preserved even when a text editor cannot decode it.

Python keeps the grinning face intact. Reversing S06 moves the skin tone before the base emoji and reversing S07 swaps the regional indicators. A valid sequence of code points can still change what the reader sees.

Taking three units of S02 gives `čćš` in Python, JavaScript and C#. In C++ the prefix is `C4 8D C4`, ending halfway through `ć`. For S13, Python stops after the second person, JavaScript and C# stop on a joiner, and C++ stops inside the first emoji. None returns the complete family.

## Case and equality

The Python and JavaScript uppercase operations expand `Straße` to `STRASSE` in S04. C# produced `STRAßE` with `ToUpperInvariant()` in this run. In the C++ probe, byte-wise `toupper` in the default C locale changes the ASCII letters but leaves the bytes for `ß` unchanged. The result is `STRAßE`. The same operation leaves S02 unchanged. This reflects the selected API and locale.

S08 and S09 end with U+00E9 and U+0065 U+0301 respectively. S10 and S11 begin with U+010C and U+0043 U+030C. All four programs compare the original sequences and return false for both pairs. That difference also affects slicing. The first three code points of S10 include `l`, while the combining caron takes one of the three positions in S11.

## A Bosnian name field limited to 20 characters

1. **Count extended grapheme clusters.** Use the same segmentation rules in the browser and on the server. A multi-code-point character should consume one position in the visible counter.
2. **Use NFC for canonical equivalence.** Normalize consistently before validation and comparison so the two representations of `Čolo` receive the same treatment. Keep the comparison policy explicit.
3. **Size storage separately.** Twenty copies of `ć` require 40 UTF-8 bytes. Test the boundary with accented names, allow sufficient storage and reject overlong values with a clear message before cutting a sequence in half.

## Scope and limitations

The experiment measures four specific APIs on 13 inputs. It does not measure memory allocation, performance or every language implementation. The count exposed by an API cannot establish its physical storage layout. The C++ data is UTF-8 because of the input file. No grapheme segmenter, normalization pass or web form was run in the probes. The form guidance is a design recommendation.

## References

- [Python · Text sequence type](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str)
- [MDN · JavaScript String.length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
- [Microsoft Learn · Character encoding in .NET](https://learn.microsoft.com/en-us/dotnet/standard/base-types/character-encoding-introduction)
- [cppreference · std::basic_string::size and length](https://en.cppreference.com/w/cpp/string/basic_string/size.html)
- [Unicode Standard Annex #15 · Normalization](https://www.unicode.org/reports/tr15/)
- [Unicode Standard Annex #29 · Text segmentation](https://www.unicode.org/reports/tr29/)
