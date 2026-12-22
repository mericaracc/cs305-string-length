def units(text):
    return " ".join(f"{ord(ch):04X}" for ch in text)


with open("cases.tsv", encoding="utf-8") as file:
    for line in file:
        case, text, other = line.rstrip("\n").split("\t")
        length = len(text)
        reverse = text[::-1]
        first = text[:3]
        upper = text.upper()
        equal = int(text == other)
        print(case, "Python", length, units(reverse), units(first), units(upper), equal, sep=",")
