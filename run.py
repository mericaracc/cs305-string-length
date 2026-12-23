"""Run the four string experiments and compare the CSV with the archive."""
import csv
import hashlib
import os
import subprocess
import sys
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
if len(sys.argv) != 1:
    sys.exit('Usage: python run.py')

data = Path('data/cases.tsv')
digest = hashlib.sha256(data.read_bytes()).hexdigest()
if digest != Path('data/sha256.txt').read_text().strip():
    sys.exit('Input SHA-256 mismatch. Check data/cases.tsv.')

out = Path('my-run')
out.mkdir(exist_ok=True)
cases = [line.split('\t') for line in data.read_text(encoding='utf8').splitlines()]
with (out / 'input-bytes.tsv').open('w', encoding='utf8') as f:
    print('ID', 'UTF-8', 'Code points', 'Peer UTF-8', sep='\t', file=f)
    for key, text, peer in cases:
        points = ' '.join(f'U+{ord(c):04X}' for c in text)
        print(key, text.encode().hex(' '), points, peer.encode().hex(' '), sep='\t', file=f)


def measure(name, *command):
    raw = subprocess.check_output(command)
    (out / f'{name}.tsv').write_bytes(raw)
    rows = [line.split('\t') for line in raw.decode('utf8').splitlines()]
    if [row[0] for row in rows] != [case[0] for case in cases]:
        sys.exit(f'Unexpected case IDs in {name}.tsv')
    return {row[0]: row[1:] for row in rows}


def decode(lang, units):
    if lang == 'Python':
        return ''.join(chr(int(x, 16)) for x in units.split())
    encoding = 'UTF-8' if lang == 'C++' else 'UTF-16'
    try:
        return bytes.fromhex(units).decode('utf8' if lang == 'C++' else 'utf-16-be')
    except UnicodeDecodeError:
        # Keep the original units when reversal or slicing splits a character.
        return f'[invalid {encoding}] {units}'


os.environ['DOTNET_CLI_HOME'] = str(out.resolve() / '.cli')
os.environ['DOTNET_CLI_TELEMETRY_OPTOUT'] = '1'
os.environ['DOTNET_ADD_GLOBAL_TOOLS_TO_PATH'] = '0'
os.environ['DOTNET_NOLOGO'] = '1'
os.environ['DOTNET_GENERATE_ASPNET_CERTIFICATE'] = 'false'
try:
    build = subprocess.run(['cl', '/EHsc', '/W4', '/utf-8', '/std:c++17',
                    'src/string_test.cpp', '/Fomy-run/test.obj', '/Femy-run/test.exe'],
                   check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    subprocess.check_output(['dotnet', 'build', 'src/csharp/StringTest.csproj', '-c', 'Release',
                    '--source', 'src/csharp', '-o', 'my-run/bin', '-p:UseSharedCompilation=false',
                    '--nologo', '-v:q'])
    reference = measure('graphemes', 'node', 'src/string_test.mjs', '--reference')
    results = {
        'Python': measure('python', sys.executable, 'src/string_test.py'),
        'JavaScript': measure('javascript', 'node', 'src/string_test.mjs'),
        'C#': measure('csharp', 'dotnet', 'my-run/bin/StringTest.dll'),
        'C++': measure('cpp', 'my-run/test.exe'),
    }
except FileNotFoundError as error:
    sys.exit(f'{error}. Check the tools listed in README.md.')
except subprocess.CalledProcessError as error:
    sys.exit(error.output.decode('utf8', 'replace') or str(error))

with (out / 'versions.txt').open('w', encoding='utf8') as f:
    print('Input SHA-256', digest, file=f)
    print('Python', sys.version, file=f)
    print(build.stdout.decode('utf8', 'replace').splitlines()[0], file=f)
    print('Node.js', subprocess.check_output(['node', '--version'], text=True).strip(), file=f)
    print('.NET SDK', subprocess.check_output(['dotnet', '--version'], text=True).strip(), file=f)
    print('Runtime', subprocess.check_output(['dotnet', 'my-run/bin/StringTest.dll', '--runtime'], text=True).strip(), file=f)

rows = []
scores = {lang: [0, 0, 0] for lang in results}
for key, text, peer in cases:
    count, prefix, rev, nfc = reference[key]
    for lang, log in results.items():
        length, back, first, upper, equal = log[key]
        back = decode(lang, back)
        first = decode(lang, first)
        scores[lang][0] += length == count
        scores[lang][1] += back == rev
        scores[lang][2] += first == prefix
        rows.append([key, text, peer, lang, length, back, first, decode(lang, upper),
                     equal == '1', count, rev, prefix, nfc == '1', back == rev, first == prefix])

table = out / 'results.csv'
with table.open('w', encoding='utf-8-sig', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['ID', 'Input', 'Peer', 'Language', 'Length', 'Reverse', 'First 3', 'Upper',
                     'Equal', 'Graphemes', 'Reference reverse', 'Reference first 3',
                     'NFC equal', 'Reverse matches', 'First 3 matches'])
    writer.writerows(rows)

for lang, totals in scores.items():
    print(lang, f'length / reverse / prefix matches out of {len(cases)}:', *totals)
print(f'{len(rows)} rows, {len(rows)*5} measurements. See {table.as_posix()}')
matches = table.read_bytes() == Path('evidence/results.csv').read_bytes()
print('Archived CSV match:', matches)
if not matches:
    sys.exit(1)
