import csv
ps=[5,7,11,17,19,23,29,31,37,41,43]
with open('diagnostics.csv','w',newline='',encoding='utf8') as f, open('witnesses.csv','w',newline='',encoding='utf8') as g:
 out=csv.writer(f);out.writerow(['p','c','covered_t','failed_t','all'])
 wit=csv.writer(g);wit.writerow(['p','c','t','B','w','h'])
 for p in ps:
  good=[];sq={x*x%p:x for x in range(p)}
  for c in range(1,p):
   failed=[]
   for t in range(p):
    F=(pow(t,24,p)+540*pow(t,12,p)-108)%p
    B=c*F%p
    w0=-pow(t,4,p)*(pow(t,12,p)+738)*pow(468,-1,p)%p
    ws=[w0] if B==0 else range(p)
    for w in ws:
     A=(3*t*w*w+6*pow(t,5,p)*w+2*pow(t,3,p)*(pow(t,6,p)-B))%p
     C=(w**3+(B-pow(t,6,p)-3*t*t*w)**2-2)%p
     D=(A*A-4*B*C)%p
     if D in sq:
      wit.writerow([p,c,t,B,w,sq[D]]);break
    else:failed.append(t)
   out.writerow([p,c,p-len(failed),' '.join(map(str,failed)),int(not failed)])
   if not failed:good.append(c)
  print('p',p,'all c',good,flush=True)
