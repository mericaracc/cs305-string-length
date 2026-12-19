# The 13 inputs

[Download the UTF-8 data](test_strings.txt) · [Generator](../tools/make_strings.py) · [Byte dump](../results/input.hex)

The file contains one ID, one tab and one value per line, with LF endings and no BOM.
The two pairs S08/S09 and S10/S11 use different code points to display the same text.
Keep the order fixed because all four probes compare those positions. The runner checks
the exact bytes against this set before building anything.

| ID | Description | Code points |
|---|---|---|
| S01 | plain ASCII | U+0048 U+0065 U+006C U+006C U+006F |
| S02 | Bosnian letters c-caron, c-acute, s-caron, z-caron, d-stroke | U+010D U+0107 U+0161 U+017E U+0111 |
| S03 | Bosnian name | U+0044 U+017E U+0065 U+006D U+0061 U+006C U+0020 U+0042 U+0069 U+006A U+0065 U+0064 U+0069 U+0107 |
| S04 | German sharp s (tests case expansion) | U+0053 U+0074 U+0072 U+0061 U+00DF U+0065 |
| S05 | emoji: grinning face | U+1F600 |
| S06 | emoji + skin-tone modifier | U+1F44D U+1F3FD |
| S07 | flag emoji: Bosnia and Herzegovina (2 regional indicators) | U+1F1E7 U+1F1E6 |
| S08 | e-acute precomposed (1 code point) | U+0043 U+0061 U+0066 U+00E9 |
| S09 | e + combining acute accent (2 code points) | U+0043 U+0061 U+0066 U+0065 U+0301 |
| S10 | C-caron precomposed | U+010C U+006F U+006C U+006F |
| S11 | C + combining caron | U+0043 U+030C U+006F U+006C U+006F |
| S12 | mixed text and emoji | U+0041 U+006E U+0061 U+0020 U+1F44D U+1F3FD U+1F1E7 U+1F1E6 |
| S13 | family emoji joined with ZWJ | U+1F468 U+200D U+1F469 U+200D U+1F467 |
