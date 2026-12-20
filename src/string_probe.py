import sys

# S08 goes in position 8, even if the input rows change order.
ids = ["", "S01", "S02", "S03", "S04", "S05", "S06", "S07",
       "S08", "S09", "S10", "S11", "S12", "S13"]
texts = [""] * 14

def show(sample, operation, text):
    codes = ""
    for letter in text:
        codes += str(ord(letter)) + " "
    print(sample, operation, text, codes, sep="\t")


def measure(sample, text):
    reverse = ""
    for i in range(len(text) - 1, -1, -1):
        reverse += text[i]

    show(sample, "input", text)
    print(sample, "length", len(text), sep="\t")
    show(sample, "reverse", reverse)
    show(sample, "first3", text[:3])
    show(sample, "upper", text.upper())


with open("test_strings.txt", encoding="utf-8") as file:
    for line in file:
        if line == "\n":
            continue
        parts = line.rstrip("\n").split("\t")
        if len(parts) != 2 or parts[0] not in ids[1:] or parts[1] == "":
            sys.exit("Invalid input row")
        i = ids.index(parts[0])
        if texts[i] != "":
            sys.exit("Repeated ID: " + ids[i])
        texts[i] = parts[1]

if "" in texts[1:]:
    sys.exit("Missing input")
for i in range(1, 14):
    measure(ids[i], texts[i])

print("S08=S09", "compare", texts[8] == texts[9], sep="\t")
print("S10=S11", "compare", texts[10] == texts[11], sep="\t")
