from search import search,primes
import csv
missing=[]
with open('witnesses_d4.csv','w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow('p d t r H B C lambda u L'.split())
 for p in primes(30000):
  ans=search(p,4)
  if ans:w.writerow(ans)
  else:missing.append(p)
print('missing',missing,'p<=100',[p for p in missing if p<=100])
