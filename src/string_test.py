from pathlib import Path

def units(text):
    return ' '.join(f'{ord(ch):04X}' for ch in text)


for line in Path('data/cases.tsv').read_text(encoding='utf8').splitlines():
    case, s, other = line.split('\t')
    reversed_text = s[::-1]
    first = s[:3]
    upper = s.upper()
    equal = int(s == other)
    print(case, len(s), units(reversed_text), units(first), units(upper), equal, sep='\t')
