"""Build one comparison table from four unmodified probe logs."""
import argparse
import csv
import io
from pathlib import Path

from make_strings import check_input, strings

FILES = {"Python": "python", "JavaScript": "javascript", "C#": "csharp", "C++": "cpp"}
MEASURES = ("input", "length", "reverse", "first3", "upper")
PAIRS = ("S08=S09", "S10=S11")
INPUTS = dict(strings)
KEYS = [(ident, op) for ident in INPUTS for op in MEASURES] + [(p, "compare") for p in PAIRS]


def display(language, value, units):
    # stdout can replace lone UTF-16 surrogates with U+FFFD. Recover them
    # from the recorded units, and escape any invalid UTF-8 bytes in C++.
    if language in ("JavaScript", "C#") and units:
        raw = bytes.fromhex(units)
        text = raw.decode("utf-16-be", errors="surrogatepass")
        return text.encode("utf-8", errors="backslashreplace").decode("utf-8")
    return value.decode("utf-8", errors="backslashreplace")


def read_log(path, language):
    rows = {}
    for number, line in enumerate(path.read_bytes().splitlines(), 1):
        fields = line.split(b"\t")
        if len(fields) != 5 or fields[0] != language.encode():
            raise ValueError(f"{path}:{number}: expected five fields for {language}")
        _, ident, op, value, units = fields
        ident, op = ident.decode(), op.decode()
        key = (ident, op)
        if key not in KEYS or key in rows:
            raise ValueError(f"{path}:{number}: unexpected or repeated {key}")
        if op == "input" and value != INPUTS[ident].encode():
            raise ValueError(f"{path}:{number}: input does not match {ident}")
        if op == "compare" and value not in (b"true", b"false"):
            raise ValueError(f"{path}:{number}: invalid comparison")
        if op == "length" and not value.isdigit():
            raise ValueError(f"{path}:{number}: invalid length")
        units = units.decode("ascii").strip()
        if op in ("input", "reverse", "first3", "upper") and not units:
            raise ValueError(f"{path}:{number}: missing units")
        rows[key] = display(language, value, units), units
    missing = [key for key in KEYS if key not in rows]
    if missing:
        raise ValueError(f"{path}: missing {len(missing)} rows, starting with {missing[0]}")
    for ident in INPUTS:
        recorded = int(rows[ident, "length"][0])
        count = len(rows[ident, "input"][1].split())
        if recorded != count:
            raise ValueError(f"{path}: length disagrees with hex units for {ident}")
    return rows


def outputs(folder):
    source = check_input()
    logs = {name: read_log(folder / "raw" / f"{file}.tsv", name) for name, file in FILES.items()}
    dump = "".join(f"{i:04x}  {source[i:i+16].hex(' ')}\n" for i in range(0, len(source), 16))
    csv_text = io.StringIO()
    writer = csv.writer(csv_text, lineterminator="\n")
    writer.writerow(["language", "id", "operation", "value", "hex_units"])
    table = [
        "# How long is this string? · Results",
        "",
        "[Experiment](../README.md) · [Inputs](../data/) · [CSV with hex units](all_results.csv) · "
        "[Raw logs](raw/) · [Versions](versions.txt) · [Input bytes](input.hex)",
        "",
        "Read each row across the four languages. The first three units can cut through a character. "
        "A literal `\\xNN` marks an invalid UTF-8 byte and `\\uNNNN` marks an unpaired UTF-16 surrogate. "
        "The raw files retain the original console output. See the [analysis](../docs/analysis.md) for examples.",
        "",
        "| ID | Input | Operation | Python | JavaScript | C# | C++ |",
        "|:---|:---|:---|:---|:---|:---|:---|",
    ]
    for ident, op in KEYS:
        values = []
        for name, rows in logs.items():
            value, units = rows[ident, op]
            writer.writerow([name, ident, op, value, units])
            values.append(f"`{value}`")
        if op == "input":
            continue
        sample = INPUTS[ident] if ident in INPUTS else " / ".join(INPUTS[x] for x in ident.split("="))
        table.append("| " + " | ".join([ident, f"`{sample}`", op] + values) + " |")
    return {"README.md": "\n".join(table) + "\n", "all_results.csv": csv_text.getvalue(), "input.hex": dump}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=Path("results"))
    parser.add_argument("--check", action="store_true", help="Verify the saved evidence without writing")
    args = parser.parse_args()
    for filename, content in outputs(args.folder).items():
        path = args.folder / filename
        if args.check:
            if path.read_bytes() != content.encode():
                raise SystemExit(f"Out of date: {path}")
        else:
            path.write_bytes(content.encode())
    print(f"Validated {len(KEYS)} rows per language, {len(KEYS) * len(FILES)} records total.")
