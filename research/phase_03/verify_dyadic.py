"""Independent dyadic check from the original norm identity and full integer evaluations."""
import json
from pathlib import Path
from flint import fmpz_mpoly_ctx
from validate_anchor_data import independently_enumerate


def main():
    root = Path(__file__).resolve().parent.parent
    ctx = fmpz_mpoly_ctx.get(('v','W','C','H'))
    v,w,c,h = ctx.gens()
    f = h**2*(v+1)**3 - 24*h*v - 40*h - 32
    V = h*v*v-h-16
    p,rem = divmod(h*(V+4*c*f)**3 + 128*(h-2)**3, f)
    assert not rem
    phi = p-64*w*c**2*(h-2)*f
    disc = phi.discriminant(0)
    e,rem = divmod(disc, 2**32*3**6*h**22*(h-2)**4*c**10)
    assert not rem and e.degrees() == (0,8,14,12)
    rows = json.loads((root/'pell_audit'/'reference'/
                       'PellUniversalFactors.json').read_text())[1]['terms']
    u = ctx.from_dict({(0,i,0,j):int(a) for i,j,a in rows})
    # Evaluate the full two specialized integral polynomials without truncating coefficients.
    def scaled(poly, power):
        res = {}
        for (_,j,i,l),a in poly.terms():
            shift = power-2*int(j)+4*int(i)-9*int(l)
            b,r = divmod(int(a) << max(shift,0), 1 << max(-shift,0))
            assert not r
            res[(0,j,i,l)] = b
        assert any(b%2 for b in res.values())
        return ctx.from_dict(res)
    a = scaled(u,253)
    b = scaled(e.derivative(1),14)
    units = range(1,128,2)
    residues = set()
    count = 0
    for k in units:
        for r in units:
            if a(0,k*k,0,r**3) % 128:
                continue
            for d in units:
                if b(0,k*k,d,r**3) % 128:
                    continue
                count += 1
                for ell in range(1,32,2):
                    t0 = (1-2*ell)*pow(r,-1,32)%32
                    z = -k*d*(r**3-1024)*(ell**3+128*t0**3) % 32
                    numerator = -r*ell*(1+2*ell)+512*t0*t0-z*r*pow(k,-1,32)
                    if numerator%4:
                        continue
                    x = numerator//4 % 8
                    for y in range(8):
                        if (x**3+z*z+z*y*y-2)%8 == 0:
                            residues.add((r%8,d*r**3%32,k%8,ell%8,x,y%2,z%8))
    assert count == 256
    assert residues == {(1,3,1,5,0,1,1),(1,3,5,1,0,1,1)}
    possible = [s for s in independently_enumerate() if s[0]%8==0 and s[2]%8==1 and s[1]%2]
    assert len(possible)==8
    print('Independent discriminant and original equation check:',count,sorted(residues))
    print('Nonnegative-y examples not excluded by the dyadic test alone:',sorted(possible))


if __name__ == '__main__':
    main()
