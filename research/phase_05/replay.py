"""Replay a read-only copy of the Phase V certificates. Use Python without -O."""
from pathlib import Path
import argparse,json,os,sys,subprocess,tempfile,shutil
from collections import Counter
ROOT=Path(__file__).resolve().parent/'certificates'
def normalized(s):
    return [line.strip() for line in s.splitlines() if line.strip()]
def run(cmd,wd):
    proc=subprocess.run(cmd,cwd=wd,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if proc.returncode:
        raise RuntimeError((cmd,proc.returncode,proc.stderr.decode(errors='replace')[:2000]))
    return proc.stdout.decode('utf8')
def compare(result,expected):
    a,b=normalized(result),normalized(expected.read_text(encoding='utf8'))
    if a!=b:
        raise AssertionError((expected,len(a),len(b),next(((j,m,n)for j,(m,n)in enumerate(zip(a,b))if m!=n),None)))
    print('PASS',expected.name,len(a),'nonblank lines',flush=True)
def main():
    if not __debug__:raise RuntimeError('Run without -O')
    parser=argparse.ArgumentParser()
    parser.add_argument('--full',action='store_true',help='compile all approved finite-field searches with Windows .NET Framework')
    parser.add_argument('--csc',default=str(Path(os.environ.get('WINDIR','.'))/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'))
    args=parser.parse_args()
    with tempfile.TemporaryDirectory(dir=Path.cwd(),prefix='v5replay-') as temp:
        c=Path(temp)/'certificates'
        shutil.copytree(ROOT,c)
        def py(part,name):return run([sys.executable,'-B','-X','utf8',name],c/part)
        py('model','grechuk22_v.py')
        a,b=(json.loads((d/'model'/'equations.json').read_text(encoding='utf8')) for d in (c,ROOT))
        for data in (a,b):data['metadata'].pop('python',None)
        assert a==b
        print('PASS sparse coefficients of all families',flush=True)
        for part,name,log in [('lead','disc_proof.py','disc_proof.expected.txt'),('compute','verify_masks.py','masks_check.expected.txt'),
                              ('canonical','Canonical.py','Canonical.raw.txt'),('rational','RationalSearch.py','RationalSearch.raw.txt'),
                              ('rational','lattice_check.py','lattice_check.expected.txt')]:
            compare(py(part,name),ROOT/part/log)
        import re
        counts={}
        for line in normalized((c/'independent'/'IndependentSweep.raw.txt').read_text()):
            values=re.findall(r'(\w+(?:-\w+)*)=(\d+)',line)
            d=dict(values)
            k=int(line.split()[1]);a=int(d['degX'])
            key=(a,k)
            bucket=counts.setdefault(key,[0]*4)
            for i,f in enumerate(['q-tested','pointmask-pass','lambda-tested','exact-square-hits']):bucket[i]+=int(d[f])
        assert counts=={(7,1):[4798248,1457,2934,0],(8,2):[66408888,34601,71258,0],(6,2):[392952,861,1830,0]},counts
        print('PASS aggregate independent counts',counts,flush=True)
        if args.full:
            for part,name,params,log in [
              ('compute','NineThree',[],'NineThree.expected.txt'),('compute','DegreeSixFinal',['both'],'DegreeSixFinal.expected.txt'),
              ('independent','IndependentSweep',[],'IndependentSweep.raw.txt'),('lead','NormNine',[],'NormNine.expected.txt'),
              ('lead','ResidualMap',['13'],'R13.expected.txt')]:
                wd=c/part
                exe=wd/(name+'.exe')
                run([args.csc,'/nologo','/optimize+','/out:'+str(exe),name+'.cs'],wd)
                compare(run([str(exe)]+params,wd),ROOT/part/log)
        print('PASS full' if args.full else 'PASS quick (no .cs execution)')
if __name__=='__main__':main()
