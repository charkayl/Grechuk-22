"""Extract the symmetric quotient's 13-adic constraints and the possible seed reductions."""
from collections import Counter
from pathlib import Path
from sextic_reductions import recover
from verify_pole_maps import target_points

P=13


def constraints():
    disks=Counter()
    for k,a,b,c,d in recover()[1]:
        assert b==0
        inv=lambda v: pow(v,-1,P)
        A=(1+(c-a*inv(k))*inv(k**3))%P
        B=a*inv(k**3)%P
        D=d*inv(k**3)%P
        singular=[(r,s) for r in range(P) for s in range(P)
            if (r**3-2+A*s*s+(B*r+D)*s)%P==0
            and (3*r*r+B*s)%P==0 and (2*A*s+B*r+D)%P==0]
        assert A!=0 and len(singular)==1
        r,s=singular[0]
        assert s!=0
        H=r**3%P
        hC=-s*inv(8*k*(H-2))%P
        disks[H, hC*inv(r)%P if r else hC]+=1
    assert disks=={(1,8):6,(8,7):6,(8,3):6,(12,9):6,(0,6):2,(0,2):2,(0,5):2}
    images=set()
    for line in (Path(__file__).resolve().parent/'finite_pole_maps.txt').read_text().splitlines():
        if not line.startswith('MAP'):
            continue
        _,hh,k,*ls=line.split()
        h=int(hh)
        fs=[list(map(int,l.split(','))) for l in ls]
        for t in [None]+list(range(P)):
            w=1 if t is None else pow(t*t-h,3,P)
            if not w:
                continue
            coords=[f[-1] if t is None else sum(v*pow(t,i,P) for i,v in enumerate(f)) for f in fs]
            images.add(tuple(v*pow(w,-1,P)%P for v in coords))
    targets={v[:3] for v in target_points() if v[-1]}
    assert images<=targets and len(images)==118 and len(targets)==130
    print('H,C or H,hC residue pairs:',sorted(disks.items()))
    print('excluded affine seed residues:',sorted(targets-images))
    return disks,targets-images


if __name__=='__main__':
    constraints()
