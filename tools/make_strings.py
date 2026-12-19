# Creates test_strings.txt.
# We write the strings with \u escapes so the file bytes are always the same,
# no matter which editor or terminal we use.

from pathlib import Path
import argparse


strings = [
    ["S01", "Hello"],                              # plain ASCII
    ["S02", "\u010d\u0107\u0161\u017e\u0111"],     # č ć š ž đ
    ["S03", "D\u017eemal Bijedi\u0107"],           # Bosnian name
    ["S04", "Stra\u00dfe"],                        # German ß
    ["S05", "\U0001F600"],                         # emoji
    ["S06", "\U0001F44D\U0001F3FD"],               # emoji + skin tone
    ["S07", "\U0001F1E7\U0001F1E6"],               # flag of Bosnia
    ["S08", "Caf\u00e9"],                          # é as one character
    ["S09", "Cafe\u0301"],                         # e + accent
    ["S10", "\u010colo"],                          # Č as one character
    ["S11", "C\u030colo"],                         # C + caron
    ["S12", "Ana \U0001F44D\U0001F3FD\U0001F1E7\U0001F1E6"],  # text + emoji
    ["S13", "\U0001F468\u200D\U0001F469\u200D\U0001F467"],    # family emoji
]

DATA = Path(__file__).resolve().parents[1] / "data" / "test_strings.txt"


def encoded_input():
    return "".join(f"{key}\t{text}\n" for key, text in strings).encode("utf-8")


def check_input():
    expected = encoded_input()
    if DATA.read_bytes() != expected:
        raise SystemExit("Unexpected input bytes or order. Check data/test_strings.txt against tools/make_strings.py.")
    return expected


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify the original 13 UTF-8 inputs.")
    parser.add_argument("--write", action="store_true", help="Regenerate data/test_strings.txt")
    if parser.parse_args().write:
        DATA.write_bytes(encoded_input())
    print(f"Verified {len(strings)} strings, {len(check_input())} bytes.")
