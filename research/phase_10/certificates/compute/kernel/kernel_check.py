import csv, json, math, platform, sys
from decimal import Decimal, getcontext
from pathlib import Path

HERE=Path('.')
getcontext().prec=50
TOL=2e-8

def is_square(w):
    if w<0:return False
    z=math.isqrt(w)
    return z*z==w

def direct_kernel(w):
    s=math.sqrt(w); R=2.0*s
    hmax=math.ceil(R)-1
    terms=[]
    for h in range(-hmax,hmax+1):
        terms.append(((R-abs(h))/(R*R))*math.cos(2.0*math.pi*h*s))
    return math.fsum(terms),R

def sine_kernel(w):
    s=math.sqrt(w); R=2.0*s
    j=math.floor(R); t=R-j
    den=math.sin(math.pi*s)**2
    num=(1.0-t)*math.sin(math.pi*j*s)**2+t*math.sin(math.pi*(j+1)*s)**2
    return num/(R*R*den)

# X.17: three-way cross-check for every integer w in the requested interval.
w_rows=[]
for w in range(1,1001):
    kd,R=direct_kernel(w)
    square=is_square(w)
    indicator=int(square)
    ks=None if square else sine_kernel(w)
    bound=4.0/w
    diff=0.0 if ks is None else kd-ks
    err=kd-indicator
    row={'w':w,'R':R,'integer_square':square,'indicator':indicator,'direct_triangle_kernel':kd,'sine_interpolation_kernel':ks,'direct_minus_sine':diff,'kernel_minus_indicator':err,'bound_4_over_w':bound,'direct_bound_ok_with_float_tolerance':(-TOL<=err<=bound+TOL),'sine_vs_direct_ok_with_float_tolerance':(ks is None or abs(diff)<=TOL)}
    w_rows.append(row)
assert all(r['direct_bound_ok_with_float_tolerance'] for r in w_rows)
assert all(r['sine_vs_direct_ok_with_float_tolerance'] for r in w_rows)

# X.18-style counting, deliberately using the user's relaxed interval N<d<=2N.
Ns=[32,64,128]
DELTA=Decimal(1)/Decimal(321)
exp=Decimal(1)-DELTA/Decimal(2)
all_pairs=[]; group_rows=[]
for N in Ns:
    hcut=int((Decimal(6)*(Decimal(N)**exp)).to_integral_value(rounding='ROUND_FLOOR'))
    pairs=[]
    for n in range(N+1,2*N+1):
        A=n**3+2
        for d in range(N+1,2*N+1):
            if A%d:continue
            v=A//d; w=v-d
            if w<=0:continue
            sq=is_square(w); K,R=direct_kernel(w)
            hmax=math.ceil(R)-1
            assert hcut>=hmax, (N,n,d,w,hcut,hmax)
            pterm=1.0/R
            vterm=math.fsum(2.0*((R-h)/(R*R))*math.cos(2.0*math.pi*h*math.sqrt(w)) for h in range(1,hmax+1))
            row={'N':N,'n':n,'d':d,'n_cubed_plus_2':A,'v':v,'w':w,'R':R,'square':sq,'P_term':pterm,'V_term':vterm,'direct_triangle_kernel':K,'pair_P_plus_V':pterm+vterm,'kernel_minus_square_indicator':K-int(sq),'bound_4_over_w':4.0/w}
            pairs.append(row);all_pairs.append(row)
    P=math.fsum(r['P_term'] for r in pairs)
    V=math.fsum(r['V_term'] for r in pairs)
    S=sum(r['square'] for r in pairs)
    kernel_sum=math.fsum(r['direct_triangle_kernel'] for r in pairs)
    bound=math.fsum(r['bound_4_over_w'] for r in pairs)
    error=P+V-S
    cross_error=P+V-kernel_sum
    assert abs(cross_error)<TOL*max(1.0,abs(kernel_sum)), (N,cross_error)
    assert error>=-TOL and error<=bound+TOL,(N,error,bound)
    group_rows.append({'N':N,'n_interval':'N<n<=2N','d_interval':'N<d<=2N','divisor_pairs_with_w_positive':len(pairs),'H_floor_6N_power':hcut,'P':P,'V':V,'P_plus_V':P+V,'integer_square_count_S':S,'error_P_plus_V_minus_S':error,'direct_triangle_kernel_sum':kernel_sum,'PplusV_minus_direct_kernel_sum_float_diagnostic':cross_error,'sum_4_over_w_bound':bound,'bound_check_with_float_tolerance':True,'pair_rows':pairs})

with (HERE/'X17_w_1_1000.csv').open('w',newline='',encoding='utf-8-sig') as f:
    fields=list(w_rows[0].keys()); w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(w_rows)
with (HERE/'relaxed_divisor_pairs.csv').open('w',newline='',encoding='utf-8-sig') as f:
    fields=list(all_pairs[0].keys()) if all_pairs else ['N','n','d','n_cubed_plus_2','v','w','R','square','P_term','V_term','direct_triangle_kernel','pair_P_plus_V','kernel_minus_square_indicator','bound_4_over_w']
    wr=csv.DictWriter(f,fieldnames=fields);wr.writeheader();wr.writerows(all_pairs)
report={'classification':'Python标准库有限实验；X.17逐项三角和/插值/整数平方交叉核验，X.18式有限枚举采用用户指定放宽区间','X17':{'w_min':1,'w_max':1000,'rows':len(w_rows),'integer_squares':sum(r['integer_square'] for r in w_rows),'max_abs_direct_minus_sine_float_diagnostic':max(abs(r['direct_minus_sine']) for r in w_rows),'max_kernel_minus_indicator_float_diagnostic':max(r['kernel_minus_indicator'] for r in w_rows),'all_numeric_bound_checks_passed_with_tolerance':all(r['direct_bound_ok_with_float_tolerance'] for r in w_rows),'all_sine_direct_cross_checks_passed_with_tolerance':all(r['sine_vs_direct_ok_with_float_tolerance'] for r in w_rows),'tolerance':TOL,'roundoff_note':'All trigonometric values are binary64 diagnostics, not exact certificates; exact square status uses math.isqrt.'},'relaxed_enumeration':{'Ns':Ns,'delta':'1/321','d_interval':'N<d<=2N (intentionally different from X.18 N^(1+delta)<d<=N^(1+2delta))','n_interval':'N<n<=2N','groups':group_rows},'total_relaxed_pairs':len(all_pairs)}
(HERE/'results.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'X17':report['X17'],'groups':[{k:v for k,v in g.items() if k!='pair_rows'} for g in group_rows],'total_pairs':len(all_pairs)},indent=2,ensure_ascii=False))
