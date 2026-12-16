"""Eliminate the target value using collisions of critical values.

All resultant/discriminant computations are exact over Z. The names in this
file are the normalized variables of PellCritical.md.
"""
import json
from pathlib import Path
from time import monotonic
from flint import fmpz_mpoly_ctx


def setup():
    ctx=fmpz_mpoly_ctx.get(("v","W","C","H"))
    v,w,c,h=ctx.gens()
    f=h*h*(v+1)**3-24*h*v-40*h-32
    g=-f.compose(-v,w,c,h)
    V=h*v*v-h-16
    p=g+12*h*c*V*V+48*h*c*c*V*f+64*h*c**3*f*f
    q=64*c*c*(h-2)*f
    return ctx,f,p,q


def main():
    ctx,f,p,q=setup()
    v,w,c,h=ctx.gens()
    start=monotonic()
    j=p.derivative(0)*f-p*f.derivative(0)
    def factor(label,poly):
        content,factors=poly.factor()
        assert content*product(ctx,factors)==poly
        print(label,"scalar",content,"factors (degrees, terms, multiplicity):",
              [(tuple(map(int,x.degrees())),len(x),int(n)) for x,n in factors],
              "seconds",round(monotonic()-start,2),flush=True)
        return factors
    poles=factor("Res_v(p,F)",p.resultant(f,0))
    jfac=factor("Disc_v(J)",j.discriminant(0))
    ffac=factor("Disc_v(p-Wq)",(p-w*q).discriminant(0))
    E,=[x for x,n in ffac if x.degrees()[1]>0]
    wfac=factor("Disc_W(E)",E.discriminant(1))
    saved=[]
    for x,n in wfac:
        dj=next((int(e) for y,e in jfac if x==y),0)
        pole=any(y==x for y,e in poles)
        monomial=x in (c,h,h-2)
        print("factor degrees",x.degrees(),"order",n,"J order",dj,"pole",pole, "unit coordinate",monomial,flush=True)
        if not pole and not monomial and n-3*dj>0:
            saved.append(dict(degrees=list(map(int,x.degrees()[2:])),order=int(n),
                              terms=[[int(i),int(k),str(a)] for (_,_,i,k),a in x.terms()]))
    Path("PellCriticalFactors.json").write_text(json.dumps(saved)+"\n",encoding="utf8")


def product(ctx,factors):
    result=ctx.constant(1)
    for x,n in factors:
        result*=x**n
    return result


if __name__=="__main__":
    main()
