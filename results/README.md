# How long is this string? · Results

[Experiment](../README.md) · [Inputs](../data/) · [CSV with hex units](all_results.csv) · [Raw logs](raw/) · [Versions](versions.txt) · [Input bytes](input.hex)

Read each row across the four languages. The first three units can cut through a character. A literal `\xNN` marks an invalid UTF-8 byte and `\uNNNN` marks an unpaired UTF-16 surrogate. The raw files retain the original console output. See the [analysis](../docs/analysis.md) for examples.

| ID | Input | Operation | Python | JavaScript | C# | C++ |
|:---|:---|:---|:---|:---|:---|:---|
| S01 | `Hello` | length | `5` | `5` | `5` | `5` |
| S01 | `Hello` | reverse | `olleH` | `olleH` | `olleH` | `olleH` |
| S01 | `Hello` | first3 | `Hel` | `Hel` | `Hel` | `Hel` |
| S01 | `Hello` | upper | `HELLO` | `HELLO` | `HELLO` | `HELLO` |
| S02 | `čćšžđ` | length | `5` | `5` | `5` | `10` |
| S02 | `čćšžđ` | reverse | `đžšćč` | `đžšćč` | `đžšćč` | `\x91ľšŇč\xc4` |
| S02 | `čćšžđ` | first3 | `čćš` | `čćš` | `čćš` | `č\xc4` |
| S02 | `čćšžđ` | upper | `ČĆŠŽĐ` | `ČĆŠŽĐ` | `ČĆŠŽĐ` | `čćšžđ` |
| S03 | `Džemal Bijedić` | length | `14` | `14` | `14` | `16` |
| S03 | `Džemal Bijedić` | reverse | `ćidejiB lamežD` | `ćidejiB lamežD` | `ćidejiB lamežD` | `\x87\xc4idejiB lame\xbe\xc5D` |
| S03 | `Džemal Bijedić` | first3 | `Dže` | `Dže` | `Dže` | `Dž` |
| S03 | `Džemal Bijedić` | upper | `DŽEMAL BIJEDIĆ` | `DŽEMAL BIJEDIĆ` | `DŽEMAL BIJEDIĆ` | `DžEMAL BIJEDIć` |
| S04 | `Straße` | length | `6` | `6` | `6` | `7` |
| S04 | `Straße` | reverse | `eßartS` | `eßartS` | `eßartS` | `e\x9f\xc3artS` |
| S04 | `Straße` | first3 | `Str` | `Str` | `Str` | `Str` |
| S04 | `Straße` | upper | `STRASSE` | `STRASSE` | `STRAßE` | `STRAßE` |
| S05 | `😀` | length | `1` | `2` | `2` | `4` |
| S05 | `😀` | reverse | `😀` | `\ude00\ud83d` | `\ude00\ud83d` | `\x80\x98\x9f\xf0` |
| S05 | `😀` | first3 | `😀` | `😀` | `😀` | `\xf0\x9f\x98` |
| S05 | `😀` | upper | `😀` | `😀` | `😀` | `😀` |
| S06 | `👍🏽` | length | `2` | `4` | `4` | `8` |
| S06 | `👍🏽` | reverse | `🏽👍` | `\udffd🁍\ud83d` | `\udffd🁍\ud83d` | `\xbd\x8f\x9f\xf0\x8d\x91\x9f\xf0` |
| S06 | `👍🏽` | first3 | `👍🏽` | `👍\ud83c` | `👍\ud83c` | `\xf0\x9f\x91` |
| S06 | `👍🏽` | upper | `👍🏽` | `👍🏽` | `👍🏽` | `👍🏽` |
| S07 | `🇧🇦` | length | `2` | `4` | `4` | `8` |
| S07 | `🇧🇦` | reverse | `🇦🇧` | `\udde6🇧\ud83c` | `\udde6🇧\ud83c` | `\xa6\x87\x9f𧇟\xf0` |
| S07 | `🇧🇦` | first3 | `🇧🇦` | `🇧\ud83c` | `🇧\ud83c` | `\xf0\x9f\x87` |
| S07 | `🇧🇦` | upper | `🇧🇦` | `🇧🇦` | `🇧🇦` | `🇧🇦` |
| S08 | `Café` | length | `4` | `4` | `4` | `5` |
| S08 | `Café` | reverse | `éfaC` | `éfaC` | `éfaC` | `\xa9\xc3faC` |
| S08 | `Café` | first3 | `Caf` | `Caf` | `Caf` | `Caf` |
| S08 | `Café` | upper | `CAFÉ` | `CAFÉ` | `CAFÉ` | `CAFé` |
| S09 | `Café` | length | `5` | `5` | `5` | `6` |
| S09 | `Café` | reverse | `́efaC` | `́efaC` | `́efaC` | `\x81\xccefaC` |
| S09 | `Café` | first3 | `Caf` | `Caf` | `Caf` | `Caf` |
| S09 | `Café` | upper | `CAFÉ` | `CAFÉ` | `CAFÉ` | `CAFÉ` |
| S10 | `Čolo` | length | `4` | `4` | `4` | `5` |
| S10 | `Čolo` | reverse | `oloČ` | `oloČ` | `oloČ` | `olo\x8c\xc4` |
| S10 | `Čolo` | first3 | `Čol` | `Čol` | `Čol` | `Čo` |
| S10 | `Čolo` | upper | `ČOLO` | `ČOLO` | `ČOLO` | `ČOLO` |
| S11 | `Čolo` | length | `5` | `5` | `5` | `6` |
| S11 | `Čolo` | reverse | `olǒC` | `olǒC` | `olǒC` | `olo\x8c\xccC` |
| S11 | `Čolo` | first3 | `Čo` | `Čo` | `Čo` | `Č` |
| S11 | `Čolo` | upper | `ČOLO` | `ČOLO` | `ČOLO` | `ČOLO` |
| S12 | `Ana 👍🏽🇧🇦` | length | `8` | `12` | `12` | `20` |
| S12 | `Ana 👍🏽🇧🇦` | reverse | `🇦🇧🏽👍 anA` | `\udde6🇧🏽🁍\ud83d anA` | `\udde6🇧🏽🁍\ud83d anA` | `\xa6\x87\x9f𧇟𽏟\xf0\x8d\x91\x9f\xf0 anA` |
| S12 | `Ana 👍🏽🇧🇦` | first3 | `Ana` | `Ana` | `Ana` | `Ana` |
| S12 | `Ana 👍🏽🇧🇦` | upper | `ANA 👍🏽🇧🇦` | `ANA 👍🏽🇧🇦` | `ANA 👍🏽🇧🇦` | `ANA 👍🏽🇧🇦` |
| S13 | `👨‍👩‍👧` | length | `5` | `8` | `8` | `18` |
| S13 | `👨‍👩‍👧` | reverse | `👧‍👩‍👨` | `\udc67\ud83d‍\udc69\ud83d‍\udc68\ud83d` | `\udc67\ud83d‍\udc69\ud83d‍\udc68\ud83d` | `\xa7\x91\x9f\xf0\x8d\x80⩑\x9f\xf0\x8d\x80⨑\x9f\xf0` |
| S13 | `👨‍👩‍👧` | first3 | `👨‍👩` | `👨‍` | `👨‍` | `\xf0\x9f\x91` |
| S13 | `👨‍👩‍👧` | upper | `👨‍👩‍👧` | `👨‍👩‍👧` | `👨‍👩‍👧` | `👨‍👩‍👧` |
| S08=S09 | `Café / Café` | compare | `false` | `false` | `false` | `false` |
| S10=S11 | `Čolo / Čolo` | compare | `false` | `false` | `false` | `false` |
