"""Check archived residues and hits only. No table regeneration."""
import json, os, sys, tempfile, subprocess, re, shutil, argparse
from pathlib import Path
from collections import Counter
if not __debug__: raise RuntimeError("run with assertions on")
ROOT=Path(__file__).resolve().parent
LEAD=ROOT/'certificates/lead'
C=ROOT/'certificates/compute'
def setup():
    import flint
    print('python',sys.version.split()[0],'flint',flint.__version__,flush=True)
    return flint.nmod_poly
def check(p,poly):
    folder=LEAD/'p19' if p==19 else LEAD
    t=poly([0,1],p); one=t**0
    bins=folder if p==19 else C/'norm13'
    counts={}
    for name,Q in [('poly',one),('split',t),('ns',t*t-2)]:
        raw=(bins/(name+'.bin')).read_bytes()
        target={13:[10326,67015,57486],19:[45872,435556,392103]}[p][['poly','split','ns'].index(name)]
        assert len(raw)==12*target
        ref=2*Q**15
        for k in range(0,len(raw),12):
            D=poly(list(raw[k:k+6])+[1],p)
            r=poly(list(raw[k+6:k+12]),p)
            assert (r**3-ref)%D==0 and D.gcd(Q)==1
        counts[name]=target
    print(p,'CRT rows',counts,flush=True)
    modes=['poly60','split60','ns60','poly30','split30','split03']
    for mode,n in zip(modes,{13:[0,5,5,0,3,48],19:[24,123,122,2,20,0]}[p]):
        lines=(folder/(mode+'.expected.txt')).read_text('ascii').splitlines()
        assert len(lines)==n+1 and lines[0].endswith(' hits='+str(n))
        tally=Counter()
        for line in lines[1:]:
            fields={k:list(map(int,v.split(',')))for k,v in re.findall('([A-Za-z]+)=([0-9,]+)',line)}
            D=poly(fields['D'],p);z=D*fields['lam'][0];x=poly(fields['X'],p)
            assert x==D*poly(fields['q'],p)+poly(fields.get('r',[]),p)
            if mode.startswith('poly'): Q=one
            elif mode=='split60':Q=t
            elif mode=='ns60':Q=t*t-2
            else:Q=None
            if Q is not None:g=2*Q**15-x**3-z*z*Q**9
            elif mode=='split30':g=2*t**12-x**3-z*z*t**12
            else:g=2*t**15-x**3-z*z*t**9
            y2,rem=divmod(g,z)
            assert rem==0 and y2.degree()<=24
            if y2!=0:
                c,fs=y2.factor()
                assert pow(int(c),(p-1)//2,p)==1 and all(k%2==0 for f,k in fs)
            if mode=='ns60':tally['full' if x%Q!=0 else 'drop']+=1
            elif mode=='split60':tally['full' if x[0]!=0 and x[10]!=0 else 'drop']+=1
            else:tally[x.degree()]+=1
            if p==13 and mode=='split30' and x.degree()==9:
                assert z[1]==z[2]==0 and x[0]!=0 and all(x[i]==0 for i in range(10)if i%3)
            if p==13 and mode=='split03' and x[0]!=0:
                assert all(x[i]==0 for i in range(9)if i%3) and x.degree()==6
        if p==19:
            assert tally==dict(poly60={4:24},split60={'drop':123},ns60={'drop':122},poly30={7:1,2:1},split30={6:20},split03={})[mode]
        print(p,mode,n,dict(tally),flush=True)

if __name__=='__main__':
    poly=setup()
    for p in (13,19): check(p,poly)
