"""Exact discriminant factors for the full symmetric quadratic T family (FLINT)."""
from time import monotonic
from flint import fmpz_mpoly_ctx


def normalized_equation(verbose=True):
    ctx=fmpz_mpoly_ctx.get(("u","c","k","h"))
    u,c,k,h=ctx.gens()
    b=4*(2-h**3)
    a=h**4+16*h
    f=u**3+3*h*h*u*u+(3*h**4-24*h)*u+h**6-40*h**3-32
    g=-f.compose(-u,c,k,h)
    v=u*u-a
    poly=-k**3*g+3*c*k*k*b*v*v-3*c*c*k*b*b*v*f+c**3*b**3*f*f-c*c*k**3*b**3*f
    start=monotonic()
    d=poly.discriminant(0)
    if verbose:
        print("first discriminant: degrees, terms, seconds",d.degrees(),len(d),round(monotonic()-start,2),flush=True)
    _,fac=d.factor()
    retained=[]
    for e,n in fac:
        excluded=any(not divmod(z,e)[1] for z in (b,c,k))
        if verbose:
            print("factor",e.degrees(),len(e),n,"excluded",excluded,flush=True)
        if not excluded:
            retained.append(e**n)
    E=ctx.constant(1)
    for fac in retained:
        E*=fac
    # c = k*C/(h^3-2) removes a large pure h factor from every coefficient.
    # k=h^-1*K uses the cyclic symmetry h -> zeta*h, k -> zeta^-1*k.
    # h=0 has already been eliminated separately.
    normalized=ctx.constant(0)
    for i in range(int(E.degrees()[1])+1):
        a=ctx.from_dict({(0,0,j,t):v for (_,n,j,t),v in E.terms() if n==i})
        a,remainder=divmod(a,(h**3-2)**i)
        assert not remainder
        normalized+=a*(k*c)**i
    normalized,remainder=divmod(normalized,k**14)
    assert not remainder
    # The intermediate C carries weight one; substitute h*C to make C invariant.
    terms=[(int(i),int(j),int(t)-int(j)+int(i),v) for (_,i,j,t),v in normalized.terms()]
    low=min(t for i,j,t,v in terms)
    assert all((t-low)%3==0 for i,j,t,v in terms)
    reduced=ctx.from_dict({(0,i,j,(t-low)//3):v for i,j,t,v in terms})
    if verbose:
        print("normalized E in C,K,H with H=h^3,K=h*k:",reduced.degrees(),len(reduced),
              "h power",low,flush=True)
    return ctx,reduced


def main():
    import argparse
    import json
    from pathlib import Path
    from pell_anchor_zero import interpolate
    parser=argparse.ArgumentParser()
    parser.add_argument("--weighted-json",help="interpolate in W=(h*k)^2 and export all mixed factors")
    args=parser.parse_args()
    start=monotonic()
    ctx,reduced=normalized_equation()
    if args.weighted_json:
        u,c,w,h=ctx.gens()
        assert all(j%2==0 for (_,i,j,t),v in reduced.terms())
        reduced=ctx.from_dict({(0,int(i),int(j)//2,int(t)):v for (_,i,j,t),v in reduced.terms()})
        n=int(reduced.degrees()[1])
        bound=(2*n-2)*int(reduced.degrees()[2])
        def specialized(v):
            e=reduced.compose(u,c,ctx.constant(v),h)
            assert e.degrees()[1]==n
            return e.discriminant(1)
        values=[specialized(i) for i in range(bound+1)]
        columns=[{int(t):a for (_,_,_,t),a in v.terms()} for v in values]
        degree=max(t for col in columns for t in col)
        result={}
        for t in range(degree+1):
            col=interpolate([v.get(t,0) for v in columns])
            result.update({(0,0,j,t):a for j,a in enumerate(col.coeffs()) if a})
        dd=ctx.from_dict(result)
        assert all(dd.compose(u,c,ctx.constant(i),h)==specialized(i) for i in (-1,bound+1))
    else:
        dd=reduced.discriminant(1)
    print("second discriminant: degrees, terms, seconds",dd.degrees(),len(dd),round(monotonic()-start,2),flush=True)
    _,fac=dd.factor()
    saved=[]
    for e,n in fac:
        print("factor",e.degrees(),len(e),n, str(e) if len(e)<25 else "",flush=True)
        if e.degrees()[2]>0 and e.degrees()[3]>0:
            saved.append(dict(multiplicity=int(n),
                              terms=[[int(j),int(t),str(v)] for (_,_,j,t),v in e.terms()]))
    if args.weighted_json:
        Path(args.weighted_json).write_text(json.dumps(saved)+"\n",encoding="utf8")
    print("seconds",round(monotonic()-start,2))


if __name__=="__main__":
    main()
