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
assert len(cases) == len(set(t[0] for t in cases)) == 18
with (OUT/'input-bytes.tsv').open('w', encoding='utf8') as f:
    print('ID','UTF-8','Code points','Peer UTF-8',sep='\t',file=f)
    for key,s,peer in cases:
        assert unicodedata.normalize('NFC',s) == unicodedata.normalize('NFC',peer)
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

def probe(name,*cmd):
    raw = (ROOT/'evidence'/f'{name}.tsv').read_bytes() if replay else command(*cmd)
    (OUT/f'{name}.tsv').write_bytes(raw)
    rows = [line.split('\t') for line in raw.decode('utf8').splitlines()]
    assert [r[0] for r in rows] == [t[0] for t in cases]
    return {row[0]:row[1:] for row in rows}

def decode(lang, value):
    if lang == 'Python':
        return ''.join(chr(int(x,16)) for x in value.split())
    encoding = 'utf8' if lang == 'C++' else 'utf-16-be'
    try:
        return bytes.fromhex(value).decode(encoding)
    except UnicodeDecodeError:
        return ('[invalid UTF-8] ' if lang == 'C++' else '[invalid UTF-16] ') + value

def run_all():
    dotnet = os.environ.get('DOTNET','dotnet')
    compiler = os.environ.get('CXX','clang++' if shutil.which('clang++') else 'g++')
    os.environ.update(DOTNET_CLI_TELEMETRY_OPTOUT='1',DOTNET_NOLOGO='1')
    os.environ['DOTNET_CLI_HOME'] = str(OUT / '.cli')
    os.environ['DOTNET_GENERATE_ASPNET_CERTIFICATE'] = 'false'
    os.environ['DOTNET_CLI_WORKLOAD_UPDATE_NOTIFY_DISABLE'] = 'true'
    unity = Path('/Applications/Unity/Hub/Editor/6000.4.0f1/Unity.app/Contents/Resources/Scripting/MonoBleedingEdge')
    use_mono = not shutil.which(dotnet)
    if use_mono:
        mono = unity/'bin/mono' if unity.exists() else 'mono'
        mcs = [mono,unity/'lib/mono/4.5/mcs.exe'] if unity.exists() else ['mcs']
        csc_version = command(*mcs,'--version').decode().strip()
        runtime_info = command(mono,'--version').decode()
    else:
        sdk_version = command(dotnet,'--version').decode().strip()
        sdk_dirs = command(dotnet,'--list-sdks').decode().splitlines()
        sdk_root = next(Path(line.split('[',1)[1].rstrip(']')) / sdk_version
                        for line in sdk_dirs if line.startswith(sdk_version+' '))
        csc_version = command(dotnet,sdk_root/'Roslyn/bincore/csc.dll','-version').decode().strip()
    versions = ['C# compiler '+csc_version,platform.platform(), platform.python_implementation(),sys.version,
                'Python Unicode '+unicodedata.unidata_version, 'Input SHA-256 '+digest,
                command('node','-p','JSON.stringify(process.versions)').decode(),
                command(compiler,'--version').decode(),'C++17, LC_CTYPE=C',
                runtime_info if use_mono else 'SDK '+sdk_version+' (net10.0 Release)', 'ToUpperInvariant']
    (OUT/'versions.txt').write_text('\n'.join(versions),encoding='utf8')
    ref = probe('graphemes','node','src/graphemes.mjs')
    results = {'Python':probe('python',sys.executable,'src/probe.py'),
               'JavaScript':probe('javascript','node','src/probe.mjs')}
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        exe = tmp / ('probe.exe' if os.name=='nt' else 'probe')
        command(compiler,'-std=c++17','-Wall','-Wextra','src/probe.cpp','-o',exe)
        if use_mono:
            assembly = tmp/'StringProbe.exe'
            command(*mcs,'-out:'+str(assembly),'src/csharp/Program.cs')
            results['C#'] = probe('csharp',mono,assembly)
        else:
            shutil.copytree('src/csharp',tmp/'csharp')
            # No external packages are needed. Restore from an empty local source.
            (tmp/'empty').mkdir()
            command(dotnet,'build',tmp/'csharp/Probe.csproj','-c','Release',
                    '--source',tmp/'empty','-o',tmp/'bin','-p:UseSharedCompilation=false')
            runtime = command(dotnet,tmp/'bin/Probe.dll','--runtime').decode().strip()
            with (OUT/'versions.txt').open('a', encoding='utf8') as f:
                print('\nActive C# runtime '+runtime, file=f)
            results['C#'] = probe('csharp',dotnet,tmp/'bin/Probe.dll')
        results['C++'] = probe('cpp',exe)
    return ref, results

def main():
    if replay:
        print('Rebuilding the table from saved logs. No probes will run.')
        ref = probe('graphemes')
        results = {lang:probe(name) for lang,name in zip(
            ['Python','JavaScript','C#','C++'], ['python','javascript','csharp','cpp'])}
    else:
        ref,results = run_all()
    rows = []
    for key,s,peer in cases:
        count,prefix,rev,nfc = ref[key]
        for lang,logs in results.items():
            length,back,first,upper,equal = logs[key]
            expected = len(s) if lang=='Python' else (len(s.encode()) if lang=='C++'
                                                      else len(s.encode('utf-16-be'))//2)
            assert int(length)==expected and int(equal)==(s==peer) and nfc=='1'
            back,first,upper = (decode(lang,x) for x in (back,first,upper))
            rows.append([key,s,peer,lang,int(length),back,first,upper,bool(int(equal)),
                         int(count),rev,prefix,bool(int(nfc)),back==rev,first==prefix])
    with (OUT/'results.csv').open('w', encoding='utf-8-sig',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ID','Input','Peer','Language','Length','Reverse','First 3','Upper',
                         'Equal','Graphemes','Reference reverse','Reference first 3',
                         'NFC equal','Reverse matches','First 3 matches'])
        writer.writerows(rows)
    assert len(rows)==72
    for lang in results:
        group = [r for r in rows if r[3]==lang]
        print(lang, 'length / reverse / prefix matches out of 18:',
              sum(r[4]==r[9] for r in group),sum(r[13] for r in group),sum(r[14] for r in group))
    print(f'72 rows, 360 measurements. See {OUT.name}/results.csv')
    archive = ROOT/'evidence/results.csv'
    if archive.exists():
        print('Archived CSV match:',archive.read_bytes()==(OUT/'results.csv').read_bytes())

if __name__ == '__main__':
    main()
