# Project 5 - Python
# In Python a string is a sequence of code points.

def show_units(s):
    result = ""
    for ch in s:
        result = result + "%04X " % ord(ch)
    return result

# read the test strings
ids = []
texts = []
file = open("test_strings.txt", encoding="utf-8")
for line in file:
    parts = line.rstrip("\n").split("\t")
    ids.append(parts[0])
    texts.append(parts[1])
file.close()

for i in range(len(ids)):
    s = texts[i]
    reversed_s = s[::-1]
    first3 = s[:3]
    upper_s = s.upper()

    print("Python", ids[i], "input", s, show_units(s), sep="\t")
    print("Python", ids[i], "length", len(s), "", sep="\t")
    print("Python", ids[i], "reverse", reversed_s, show_units(reversed_s), sep="\t")
    print("Python", ids[i], "first3", first3, show_units(first3), sep="\t")
    print("Python", ids[i], "upper", upper_s, show_units(upper_s), sep="\t")

# S08 and S09 look the same, S10 and S11 look the same
print("Python", "S08=S09", "compare", str(texts[7] == texts[8]).lower(), "", sep="\t")
print("Python", "S10=S11", "compare", str(texts[9] == texts[10]).lower(), "", sep="\t")
