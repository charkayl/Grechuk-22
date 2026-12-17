"""Small independent comparisons for the finite orbit routine. Standard library."""
from pathlib import Path
import runpy, math
assert __debug__
v = runpy.run_path(str(Path(__file__).with_name('verify_laurent_seed.py')))
unit,orbit = v['unit'],v['orbit_test']
cnt=trials=0
for m in (2,3,5,6,7,8,10,12,13):
    a,b=unit(m)
    assert a*a-m*b*b==1 and a>1 and b>0
    for n in range(-6,7):
        if not n:continue
        for mod in (1,2,3,4,5,7):
            seen=set()
            assert orbit(m,n,mod,lambda i,j:seen.add((i,j))) is None
            seen |= {(-i%mod,-j%mod) for i,j in seen}
            for j in range(-100,101):
                sq=n+m*j*j
                if sq<0 or math.isqrt(sq)**2!=sq:continue
                for i in {math.isqrt(sq),-math.isqrt(sq)}:
                    assert (i%mod,j%mod) in seen
                    cnt+=1
            if seen:
                u,w=min(seen)
                allowed={(u,w),(-u%mod,-w%mod)}
                i,j=orbit(m,n,mod,lambda i,j:(i%mod,j%mod) in allowed)
                assert i*i-m*j*j==n and (i%mod,j%mod) in allowed
            trials+=1
print('small direct comparisons',cnt,'systems',trials)
