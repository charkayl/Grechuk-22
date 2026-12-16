"""Exact checks on the already enumerated |x|<=5000 fiber data. No point search."""
import argparse, json, math, sys, hashlib, platform
from fractions import Fraction
from pathlib import Path

THRESH = (16 * 46656) ** 4 * 729

def factorint(n):
    """Standard-library exact trial factorization; n may be signed."""
    n = abs(int(n))
    if n < 1:
        raise ValueError("factorint requires nonzero integer")
    out = []
    e = 0
    while n % 2 == 0:
        n //= 2; e += 1
    if e: out.append((2,e))
    p = 3
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p; e += 1
        if e: out.append((p,e))
        p += 2
    if n > 1: out.append((n,1))
    return out

def vp_integer(n,p):
    n=abs(int(n)); e=0
    while n and n%p==0:
        n//=p; e+=1
    return e

def height(q):
    q=Fraction(q)
    return max(abs(q.numerator),q.denominator)

def no_p4_for_p_ge5(ab):
    return all(not (p>=5 and e>=4) for p,e in factorint(ab))

def B_and_factor_data(D):
    D=Fraction(D)
    if D==0:
        return 0, [], None
    fn=factorint(D.numerator); fd=factorint(D.denominator)
    vden=dict(fd)
    bprimes=[]
    for p,e in fn:
        if p%2 and e-vden.get(p,0)==1:
            bprimes.append(p)
    B=math.prod(bprimes)
    return B,bprimes,{'numerator':fn,'denominator':fd}

def fiber_check(x,y,u,v,kind,D):
    if D==0:
        return {'kind':kind,'D':str(D),'D_factorization':None,'H':None,'B':0,'B_primes':[],'rhs':None,'success':False}
    D=Fraction(D)
    H=height(Fraction(-x**3,1)/D)
    B,bprimes,ddata=B_and_factor_data(D)
    rhs=THRESH*H**3
    return {'kind':kind,'D':str(D),'D_factorization':ddata,'H':H,'B':B,'B_primes':bprimes,'B12':B**12,'rhs':rhs,'success':B**12>rhs}

def read_input(path):
    rows=[]
    with path.open(encoding='utf-8') as f:
        for line in f:
            if line.strip(): rows.append(json.loads(line))
    return rows

def run(path):
    rows=read_input(path)
    reps={}
    for row in rows:
        x=int(row['x'])
        for u,v,yabs,*_ in row.get('legal_factor_pairs',[]):
            u,v,yabs=int(u),int(v),int(yabs)
            assert u*v==x**3-2 and u+v==yabs*yabs
            key=(x,yabs,tuple(sorted((u,v))))
            reps.setdefault(key,{'x':x,'y_abs':yabs,'u_pair':list(key[2]),'source_x':x})
    reports=[]
    successful=[]
    for key,rep in sorted(reps.items()):
        x,yabs,(u,v)=key
        g=math.gcd(abs(u),abs(v)); a=u//g; b=v//g
        xok=(yabs!=0 and no_p4_for_p_ge5(abs(a*b)))
        z,zp=-u,-v
        Ds=[Fraction(yabs**4+8,4),Fraction(2-z*z,1),Fraction(2-zp*zp,1)]
        fibers=[fiber_check(x,yabs,u,v,k,D) for k,D in zip(('y','z','zprime'),Ds)]
        allok=xok and all(f['success'] for f in fibers)
        record={'x':x,'y_abs':yabs,'u':u,'v':v,'z':z,'zprime':zp,'g':g,'a':a,'b':b,
                'x_criterion':{'requires_y_nonzero':True,'y_nonzero':yabs!=0,'abs_ab':abs(a*b),'factorization':factorint(abs(a*b)) if a*b else [],'no_p_ge5_fourth_power':xok},
                'fiber_criteria':fibers,'all_four_success':allok,
                'actual_point_count_in_basic_symmetry_orbit':(1 if yabs==0 else 2)*(1 if u==v else 2)}
        reports.append(record)
        if allok: successful.append(record)
    # Preserve an explicitly requested orientation for the named point and list a second success.
    named=[]
    for r in successful:
        if r['x']==301 and r['y_abs']==330 and -108649 in (r['z'],r['zprime']): named.append(r)
    result={'input_file':path.name,'input_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'input_rows':len(rows),'input_x_min':min(int(r['x']) for r in rows),'input_x_max':max(int(r['x']) for r in rows),
            'basic_symmetry':'identify y with -y and z with zprime=-z-y^2; representative uses y_abs and unordered signed pair {u,v}, u=-z, v=-zprime',
            'four_checks':'x criterion and three j=0 D criteria; all use exact integer/Fraction arithmetic',
            'representative_count':len(reports),'actual_point_count':sum(r['actual_point_count_in_basic_symmetry_orbit'] for r in reports),
            'successful_representative_count':len(successful),'successful_actual_point_count':sum(r['actual_point_count_in_basic_symmetry_orbit'] for r in successful),
            'python':sys.version,'platform':platform.platform(),'named_301_330_minus108649_found':bool(named),'successes':successful,'named_success_records':named,
            'all_representatives':reports}
    return result

def main():
    default=Path(__file__).resolve().parents[1]/'final'/'factor_matrix.jsonl'
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input',type=Path,default=default,help='factor_matrix.jsonl; default is sibling ../final/factor_matrix.jsonl')
    ap.add_argument('--output',type=Path,default=Path(__file__).resolve().parent/'results.json',help='JSON output path')
    args=ap.parse_args()
    if not args.input.is_absolute(): args.input=args.input.resolve()
    result=run(args.input)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    summary={k:v for k,v in result.items() if k not in ('successes','named_success_records','all_representatives')}
    print(json.dumps(summary,indent=2))

if __name__=='__main__': main()

