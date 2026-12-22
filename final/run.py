"""Recreate the evidence without changing the archived run. Python 3.9+."""
import csv, hashlib, os, platform, shutil, subprocess, sys, tempfile, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
if sys.argv[1:] not in ([], ['--from-logs']):
    sys.exit('Usage: python3 run.py [--from-logs]')
replay = '--from-logs' in sys.argv
OUT = ROOT / ('replayed' if replay else 'my-run')
OUT.mkdir(exist_ok=True)
DATA = Path('data/cases.tsv')
digest = hashlib.sha256(DATA.read_bytes()).hexdigest()
if digest != Path('data/sha256.txt').read_text().strip():
    sys.exit('Input bytes changed. Restore data/cases.tsv from the original archive.')
cases = [line.split('\t') for line in DATA.read_text(encoding='utf8').splitlines()]
ids = [row[0] for row in cases]
if len(ids) < 10 or len(set(ids)) != len(ids):
    sys.exit('Expected at least ten distinct case IDs.')
with (OUT/'input-bytes.tsv').open('w', encoding='utf8') as f:
    print('ID','UTF-8','Code points','Peer UTF-8',sep='\t',file=f)
    for key,s,peer in cases:
        if unicodedata.normalize('NFC', s) != unicodedata.normalize('NFC', peer):
            sys.exit(f'{key}: inputs differ after NFC normalization.')
        print(key,s.encode().hex(' '),' '.join(f'U+{ord(c):04X}' for c in s),
              peer.encode().hex(' '),sep='\t',file=f)

def command(*args):
    try:
        return subprocess.check_output([str(x) for x in args])
    except FileNotFoundError:
        sys.exit(f'Missing tool: {args[0]}. See README.md or use python3 run.py --from-logs.')
    except subprocess.CalledProcessError as err:
        print(err.stdout.decode('utf8','replace'), file=sys.stderr)
        raise

def get_results(name,*cmd):
    raw = (ROOT/'evidence'/f'{name}.tsv').read_bytes() if replay else command(*cmd)
    (OUT/f'{name}.tsv').write_bytes(raw)
    rows = [line.split('\t') for line in raw.decode('utf8').splitlines()]
    if [row[0] for row in rows] != ids:
        sys.exit(f'Unexpected case IDs in {name}.tsv')
    return {row[0]:row[1:] for row in rows}

def decode(lang, value):
    if lang == 'Python':
        return ''.join(chr(int(x,16)) for x in value.split())
    encoding = 'utf8' if lang == 'C++' else 'utf-16-be'
    try:
        return bytes.fromhex(value).decode(encoding)
    except UnicodeDecodeError:
        return ('[invalid UTF-8] ' if lang == 'C++' else '[invalid UTF-16] ') + value

def find_compiler():
    configured = os.environ.get('CXX')
    if configured:
        return configured
    for name in ('clang++', 'g++', 'cl'):
        compiler = shutil.which(name)
        if compiler:
            return compiler
    sys.exit('Install clang++ or g++, or run in a Visual Studio Developer Command Prompt.')


def find_sdk(dotnet, version):
    for line in command(dotnet, '--list-sdks').decode().splitlines():
        if line.startswith(version + ' [') and line.endswith(']'):
            folder = line.split('[', 1)[1][:-1]
            return Path(folder) / version
    sys.exit(f'Could not locate .NET SDK {version}. Check dotnet --list-sdks.')


def run_all():
    dotnet = os.environ.get('DOTNET') or shutil.which('dotnet') or str(Path.home()/'.dotnet/dotnet')
    if not shutil.which(dotnet):
        sys.exit('Install .NET 10 SDK or set DOTNET to its executable path.')
    compiler = find_compiler()
    msvc = Path(compiler).name.lower() in ('cl', 'cl.exe')
    if msvc:
        banner = subprocess.check_output([compiler], stderr=subprocess.STDOUT)
        version = banner.decode('utf8', 'replace').splitlines()[0]
        flags = ['/EHsc', '/W4', '/utf-8', '/std:c++17']
    else:
        version = command(compiler, '--version').decode().strip()
        flags = ['-std=c++17', '-Wall', '-Wextra']
    os.environ.update(DOTNET_CLI_TELEMETRY_OPTOUT='1',DOTNET_NOLOGO='1')
    os.environ['DOTNET_CLI_HOME'] = str(OUT / '.cli')
    os.environ['DOTNET_GENERATE_ASPNET_CERTIFICATE'] = 'false'
    os.environ['DOTNET_CLI_WORKLOAD_UPDATE_NOTIFY_DISABLE'] = 'true'
    sdk_version = command(dotnet,'--version').decode().strip()
    sdk_root = find_sdk(dotnet, sdk_version)
    csc_version = command(dotnet,sdk_root/'Roslyn/bincore/csc.dll','-version').decode().strip()
    versions = ['C# compiler '+csc_version,platform.platform(), platform.python_implementation(),sys.version,
                'Python Unicode '+unicodedata.unidata_version, 'Input SHA-256 '+digest,
                command('node','-p','JSON.stringify(process.versions)').decode(),
                version, ' '.join(flags), 'C++17, LC_CTYPE=C',
                '.NET SDK '+sdk_version+' (net10.0 Release)', 'ToUpperInvariant']
    (OUT/'versions.txt').write_text('\n'.join(versions),encoding='utf8')
    ref = get_results('graphemes','node','src/graphemes.mjs')
    results = {'Python':get_results('python',sys.executable,'src/string_test.py'),
               'JavaScript':get_results('javascript','node','src/string_test.mjs')}
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        exe = tmp / ('string_test.exe' if os.name=='nt' else 'string_test')
        if msvc:
            command(compiler, '/nologo', *flags, 'src/string_test.cpp', f'/Fo{tmp / "string_test.obj"}', f'/Fe{exe}')
        else:
            command(compiler, *flags, 'src/string_test.cpp', '-o', exe)
        shutil.copytree('src/csharp',tmp/'csharp')
        # No external packages are needed. Restore from an empty local source.
        (tmp/'empty').mkdir()
        command(dotnet,'build',tmp/'csharp/StringTest.csproj','-c','Release',
                '--source',tmp/'empty','-o',tmp/'bin','-p:UseSharedCompilation=false')
        runtime = command(dotnet,tmp/'bin/StringTest.dll','--runtime').decode().strip()
        with (OUT/'versions.txt').open('a', encoding='utf8') as f:
            print('\nActive C# runtime '+runtime, file=f)
        results['C#'] = get_results('csharp',dotnet,tmp/'bin/StringTest.dll')
        results['C++'] = get_results('cpp',exe)
    return ref, results

def expected_length(lang, text):
    if lang == 'Python':
        return len(text)
    if lang == 'C++':
        return len(text.encode('utf8'))
    return len(text.encode('utf-16-be')) // 2


def main():
    if replay:
        print('Rebuilding the table from saved logs. No test programs will run.')
        ref = get_results('graphemes')
        results = {'Python': get_results('python'), 'JavaScript': get_results('javascript'),
                   'C#': get_results('csharp'), 'C++': get_results('cpp')}
    else:
        ref, results = run_all()

    totals = {lang: dict(length=0, reverse=0, prefix=0) for lang in results}
    rows = []
    for key, text, peer in cases:
        count, prefix, rev, nfc = ref[key]
        count = int(count)
        expected_equal = '1' if text == peer else '0'
        for lang, logs in results.items():
            length, back, first, upper, equal = logs[key]
            length = int(length)
            if length != expected_length(lang, text):
                sys.exit(f'{key} {lang}: unexpected length {length}')
            if equal != expected_equal or nfc != '1':
                sys.exit(f'{key} {lang}: unexpected equality result')

            back = decode(lang, back)
            first = decode(lang, first)
            upper = decode(lang, upper)
            totals[lang]['length'] += length == count
            totals[lang]['reverse'] += back == rev
            totals[lang]['prefix'] += first == prefix
            rows.append([key, text, peer, lang, length, back, first, upper, equal == '1',
                         count, rev, prefix, nfc == '1', back == rev, first == prefix])
    with (OUT/'results.csv').open('w', encoding='utf-8-sig',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ID','Input','Peer','Language','Length','Reverse','First 3','Upper',
                         'Equal','Graphemes','Reference reverse','Reference first 3',
                         'NFC equal','Reverse matches','First 3 matches'])
        writer.writerows(rows)
    for lang, scores in totals.items():
        print(lang, f'length / reverse / prefix matches out of {len(cases)}:',
              scores['length'], scores['reverse'], scores['prefix'])
    print(f'{len(rows)} rows, {len(rows)*5} measurements. See {OUT.name}/results.csv')
    archive = ROOT / 'evidence/results.csv'
    if not archive.is_file():
        sys.exit('Missing archive: evidence/results.csv')
    matches = archive.read_bytes() == (OUT / 'results.csv').read_bytes()
    print('Archived CSV match:', matches)
    if not matches:
        sys.exit(f'{OUT.name}/results.csv differs from evidence/results.csv')

if __name__ == '__main__':
    main()
