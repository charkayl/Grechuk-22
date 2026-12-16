"""Read-only replay."""
import argparse,json,sys,subprocess,tempfile,shutil,os
from pathlib import Path
if not __debug__:raise ValueError("Use Python without -O")
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
root=Path(__file__).resolve().parent
c=root/'certificates';l=c/'lead';cpt=c/'compute';a=c/'assist'/'symmetry'
p=argparse.ArgumentParser()
args=p.parse_args()
def read(f):return json.loads(f.read_text('utf8'))
def run(file,*inputs,cwd=None,py=None,mathenv=False):
 env=dict(os.environ,PYTHONIOENCODING='utf8',PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1')
 return subprocess.check_output([str(py or sys.executable),'-B',str(file),*map(str,inputs)],env=env,cwd=cwd).decode('utf8').replace('\r','')
def same(j,k):assert j==k,'certificate mismatch'
def ok(name):print('PASS',name,flush=True)
with tempfile.TemporaryDirectory(prefix='g22-ix-')as tmp:
 w=Path(tmp)
 for stem,inp in [('norm13',[a/'results.json']),('short_steps',[cpt/'two_step/inputs_and_certificates.json']),
                  ('switch_product',[]),('switch_tail',[]),('verify_fibers',[c])]:
  same(json.loads(run(l/(stem+'.py'),*inp,cwd=w)),read(l/(stem+'.json')))
  ok(stem)
 same(run(c/'review/verify.py',cwd=w).strip(),(l/'verify.expected.txt').read_text('utf8').strip())
 ok('review exact checks')
 for path,file,fields in [
     ('primitive','check.py',['all_representatives','successful_actual_point_count','actual_point_count']),
     ('two_step','run_two_step.py',['rows','totals']),
     ('switch_final','compute.py',['primes','step_order_and_inverse_check','results'])]:
  out=w/(path+'.json')
  run(cpt/path/file,'--output',out,cwd=w)
  j,k=read(out),read(cpt/path/'results.json')
  for field in fields:same(j[field],k[field])
  ok(path)

print('PASS Phase IX selected checks')
