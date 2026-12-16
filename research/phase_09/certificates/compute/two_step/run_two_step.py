"""Exact two-step enumeration from certified constant factorizations; no n beyond 13."""
import argparse,json,math,platform,sys,time
from fractions import Fraction as Q
from pathlib import Path
if hasattr(sys, 'set_int_max_str_digits'): sys.set_int_max_str_digits(0)

ALLOWED_N=(3,5,7,9,11,13)

def verify_pratt(p,certs,done=None,active=None):
    p=int(p); done={} if done is None else done; active=set() if active is None else active
    if p in done:return True
    node=certs.get(str(p))
    if node is None or int(node['p'])!=p:raise ValueError(f'missing Pratt node {p}')
    if p==2:
        if not node.get('base'):raise ValueError('bad Pratt base')
        done[p]=True; return True
    if p in active:raise ValueError('cyclic Pratt proof')
    active.add(p)
    fac=[(int(q),int(e)) for q,e in node['factorization_p_minus_1']]
    if math.prod(q**e for q,e in fac)!=p-1:raise ValueError(f'bad p-1 factorization for {p}')
    for q,e in fac:verify_pratt(q,certs,done,active)
    a=int(node['witness'])
    if pow(a,p-1,p)!=1:raise ValueError(f'Fermat witness failed for {p}')
    if any(math.gcd(pow(a,(p-1)//q,p)-1,p)!=1 for q,e in fac):raise ValueError(f'Pratt gcd condition failed for {p}')
    active.remove(p); done[p]=True; return True

def factor_product(f):return math.prod(int(p)**int(e) for p,e in f)
def odd_divisors(factors):
    vals=[1]
    for p,e in factors:
        if p%2==0:continue
        old=vals[:]; pe=1
        for _ in range(e):
            pe*=p; vals.extend(v*pe for v in old)
    return sorted(vals)

def psi_value(n,x,y,A):
    """Standard division-polynomial recurrence evaluated with exact integers."""
    memo={0:0,1:1,2:2*y}
    memo[3]=3*x**4+6*A*x*x-A*A
    memo[4]=4*y*(x**6+5*A*x**4-5*A*A*x*x-A**3)
    def psi(k):
        if k in memo:return memo[k]
        if k%2:
            r=(k-1)//2
            val=psi(r+2)*psi(r)**3-psi(r-1)*psi(r+1)**3
        else:
            r=k//2
            numerator=psi(r)*(psi(r+2)*psi(r-1)**2-psi(r-2)*psi(r+1)**2)
            denominator=psi(2)
            val,rem=divmod(numerator,denominator)
            if rem: raise ArithmeticError(f'nonexact even division-polynomial recurrence at k={k}')
        memo[k]=val;return val
    return psi(n)

def cube_root_exact(n):
    n=int(n); sign=-1 if n<0 else 1; a=abs(n)
    if a==0:return 0
    root=1<<((a.bit_length()+2)//3)
    while True:
        nxt=(2*root+a//(root*root))//3
        if nxt>=root:break
        root=nxt
    while root**3>a:root-=1
    while (root+1)**3<=a:root+=1
    return sign*root if root**3==a else None

def add(P,Qp,A):
    if P is None:return Qp
    if Qp is None:return P
    x1,y1=P;x2,y2=Qp
    if x1==x2 and y1==-y2:return None
    if P==Qp:
        if y1==0:return None
        lam=(3*x1*x1+A)/(2*y1)
    else:
        if x1==x2:return None
        lam=(y2-y1)/(x2-x1)
    x3=lam*lam-x1-x2
    y3=lam*(x1-x3)-y1
    return (x3,y3)

def mul(n,P,A):
    n=int(n); out=None; base=P
    while n:
        if n&1:out=add(out,base,A)
        base=add(base,base,A); n//=2
    return out

def fixed_z_double(x,y,t):
    x,y,t=Q(x),Q(y),Q(t)
    if t==0 or y==0:return {'defined':False,'reason':'doubling denominator t*y is zero'}
    X=-x
    X2=Q(9)*X**4/(4*t*y*y)-2*X
    x2=-X2
    y2=-y+Q(3)*X*X/(2*t*y)*(X-X2)
    assert x2**3+t*y2*y2+t*t==2
    return {'defined':True,'x2':str(x2),'y2':str(y2),'t':str(t),
            'integral':x2.denominator==y2.denominator==t.denominator==1}

def run(input_path):
    data=json.loads(input_path.read_text(encoding='utf-8')); certs=data['prime_certificates']; verified={}
    all_rows=[]; started=time.monotonic()
    for spec in data['inputs']:
        e,n,D,C=map(int,(spec['e'],spec['n'],spec['D'],spec['C_signed']))
        if n not in ALLOWED_N:raise ValueError(f'n out of range: {n}')
        if e not in (1,-2) or D!=(n*n-1)//4 or C!=3*(2-e*e*(2*e)**(n*n-1)):
            raise ValueError(f'input formula mismatch e={e}, n={n}')
        factors=[(int(p),int(k)) for p,k in spec['factorization']]
        if factor_product(factors)!=abs(C):raise ValueError(f'constant factorization incomplete e={e},n={n}')
        for p,k in factors:verify_pratt(p,certs,verified)
        mlist=odd_divisors(factors)
        mrows=[]
        for m in mlist:
            a=-e; b=m*m+e; curve_ab=a*b; xP=a; yP=a*m
            if yP*yP!=xP**3+curve_ab*xP:raise ArithmeticError('initial division-polynomial point is off curve')
            psi=psi_value(n,xP,yP,curve_ab)
            quotient,rem=divmod(psi,a**D)
            if rem:raise ArithmeticError(f'psi_n/a^D not integral e={e},n={n},m={m}')
            J=abs(quotient)
            cubic=2-e*b*J**4
            x=cube_root_exact(cubic)
            row={'m':m,'b':b,'a':a,'elliptic_A_ab':curve_ab,'P':[xP,yP],
                 'psi_n':str(psi),'D':D,'a_to_D':str(a**D),'psi_quotient':str(quotient),
                 'J':J,'cubic_value':str(cubic),'cube_success':x is not None,'x':x}
            if x is not None:
                y0=J*m; z0=e*J*J
                assert x**3+y0*y0*z0+z0*z0==2
                A=x**3-2
                U0=Q(-e*J*J); V0=U0*J*m
                assert V0*V0==U0**3+A*U0
                P1=mul(n,(U0,V0),Q(A))
                if P1 is None:
                    row.update({'P0_surface':[x,y0,z0],'P1':'O','P1_weierstrass_integral':None,'P1_surface':None,
                                'P1_nonintegral':False,'fixed_t_double':{'defined':False,'reason':'P1 is O'}})
                else:
                    U1,V1=P1
                    w_integral=U1.denominator==V1.denominator==1
                    if U1==0:
                        row.update({'P0_surface':[x,y0,z0],'P1':[str(U1),str(V1)],'P1_weierstrass_integral':w_integral,
                                    'P1_surface':None,'P1_surface_integral':False,'P1_nonintegral':True,
                                    'fixed_t_double':{'defined':False,'reason':'U1=0 has no affine surface y=V1/U1'}})
                    else:
                        y1=V1/U1; t=-U1; z1=t
                        assert x**3+y1*y1*z1+z1*z1==2
                        surf_integral=(x.denominator if isinstance(x,Q) else 1)==1 and y1.denominator==1 and z1.denominator==1
                        doubled=fixed_z_double(x,y1,t)
                        row.update({'P0_surface':[x,y0,z0],'P1':[str(U1),str(V1)],'P1_weierstrass_integral':w_integral,
                                    'P1_surface':[str(x),str(y1),str(z1)],'P1_surface_integral':surf_integral,
                                    'P1_nonintegral':not surf_integral,'fixed_t':str(t),'fixed_t_double':doubled})
            mrows.append(row)
        all_rows.append({'e':e,'n':n,'D':D,'C_signed':C,'C_factorization':factors,
                         'odd_m_count':len(mlist),'m_results':mrows,
                         'cube_success_count':sum(r['cube_success'] for r in mrows),
                         'P1_nonintegral_count':sum(bool(r.get('P1_nonintegral')) for r in mrows),
                         'fixed_t_double_integral_count':sum(bool(r.get('fixed_t_double',{}).get('integral')) for r in mrows)})
    return {'input_file':str(input_path.resolve()),'inputs_and_certificates_sha256':__import__('hashlib').sha256(input_path.read_bytes()).hexdigest(),
            'rows':all_rows,'totals':{'e_n_rows':len(all_rows),'m_cases':sum(r['odd_m_count'] for r in all_rows),
                    'cube_successes':sum(r['cube_success_count'] for r in all_rows),
                    'P1_nonintegral':sum(r['P1_nonintegral_count'] for r in all_rows),
                    'fixed_t_double_integral':sum(r['fixed_t_double_integral_count'] for r in all_rows),
                    'pratt_primes_verified':len(verified)},'elapsed_seconds':time.monotonic()-started,
            'python':sys.version,'platform':platform.platform(),'exact_arithmetic':'integers and fractions.Fraction; Pratt certificate verified in pure Python'}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input',type=Path,default=Path(__file__).resolve().parent/'inputs_and_certificates.json')
    ap.add_argument('--output',type=Path,default=Path(__file__).resolve().parent/'results.json')
    a=ap.parse_args()
    if not a.input.is_absolute():a.input=a.input.resolve()
    if not a.output.is_absolute():a.output=a.output.resolve()
    out=run(a.input); a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'totals':out['totals'],'row_summary':[{'e':r['e'],'n':r['n'],'C_factorization':r['C_factorization'],'odd_m_count':r['odd_m_count'],'cube_success_count':r['cube_success_count'],'P1_nonintegral_count':r['P1_nonintegral_count'],'fixed_t_double_integral_count':r['fixed_t_double_integral_count']} for r in out['rows']],
                      'elapsed_seconds':out['elapsed_seconds'],'python':out['python']},indent=2))
if __name__=='__main__':main()

