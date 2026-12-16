"""Audit the elementary finite computations. All script outputs go to a fresh temporary directory."""
import argparse,os,re,shutil,subprocess,sys,tempfile
from pathlib import Path
if not __debug__:raise RuntimeError('run without -O')
root=Path(__file__).resolve().parent
src=root/'certificates'
parser=argparse.ArgumentParser()
parser.add_argument('--csharp', action='store_true')
parser.add_argument('--csc',default=str(Path(os.environ.get('WINDIR','.'))/'Microsoft.NET'/'Framework64'/'v4.0.30319'/'csc.exe'))
args=parser.parse_args()
def lines(raw):return [v.strip()for v in raw.decode('utf8').splitlines()if v.strip()]
def reproduce(where,name,ref,skip=0):
    here=td/where
    here.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(src/where/name,here/name)
    a=subprocess.run([sys.executable,'-B','-X','utf8',name],cwd=here,stdout=subprocess.PIPE,check=True)
    data=lines(a.stdout)
    assert data[skip:]==lines((src/where/ref).read_bytes())[skip:],name
    print('match',where,name,len(data),'lines',flush=True)
    return data
with tempfile.TemporaryDirectory(prefix='grechuk-vi-') as tmp:
    td=Path(tmp)
    data=reproduce('lead','seven.py','seven.expected.txt')
    counts=[tuple(int(v)for v in re.findall(r'\d+',line))for line in data if line.startswith('degree')]
    assert counts==[(2,1,588,0,0),(4,1,28812,42,0),(4,2,201684,1416,0),(4,3,1411788,9594,24),(6,2,14406,630,0),(6,4,5764801,38926,2)]
    reproduce('lead','tangent7.py','tangent7.expected.txt')
    reproduce('lead','symmetric13.py','symmetric13.expected.txt')
    independent=reproduce('review','seven_independent.py','seven_independent.expected.txt')
    assert [tuple(map(int,re.findall(r'\d+',s)))for s in independent[:6]]==counts
    reproduce('assist/verify7','verify7.py','verify7.expected.txt')
    (td/'compute/finite').mkdir(parents=True)
    shutil.copyfile(src/'compute/finite/disc_proof.expected.txt',td/'compute/finite/disc_proof.expected.txt')
    table=reproduce('compute/finite','finite.py','finite_results.txt',1)
    assert table[-1].startswith('PASS all24=True; rows=24;')
    if args.csharp:
        shutil.copyfile(src/'compute/F7/ScanF7.cs',td/'ScanF7.cs')
        subprocess.run([args.csc,'/nologo','/optimize+','ScanF7.cs'],cwd=td,check=True)
        subprocess.run([str(td/'ScanF7.exe')],cwd=td,check=True)
        def stable(p):return [s.split(' elapsedSeconds=')[0]for s in lines(p.read_bytes())]
        assert stable(td/'F7_results.txt')==stable(src/'compute/F7/F7_results.txt')
        print('match C# full F7 scan')
    print('PASS Phase VI nonic checks')
