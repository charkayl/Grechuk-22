from search import search
import csv
ps=[int(s) for s in open('missing.txt') if s.strip()]
missing=[]
with open('extra.csv','w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow('p d t r H B C lambda u L'.split())
 for p in ps:
  for d in [1,2,-2,3,-3,6,-6,-4]:
   if d%p==0:continue
   ans=search(p,d)
   if ans:
    w.writerow(ans);break
  else:missing.append(p)
print('remaining',missing)
