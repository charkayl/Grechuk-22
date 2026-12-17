"""Local mathematical replay, no network or code download. Run on a trusted copy.
Uses the Python interpreter running this script and python-flint 0.9.0."""
from pathlib import Path
import os,subprocess,sys,hashlib
if not __debug__ or os.environ.get("PYTHONOPTIMIZE"): raise SystemExit("Enable assertions")
root=Path(__file__).resolve().parents[1]
env=dict(os.environ,PYTHONUTF8='1',PYTHONIOENCODING='utf8')
def call(script,*args,record=None,require=()):
    p=root/script
    out=subprocess.check_output([sys.executable,'-B',p.name,*args],cwd=p.parent,env=env).decode('utf8').replace('\r\n','\n')
    if record:
        other=(root/record).read_text(encoding='utf8')
        assert out.splitlines()==other.splitlines(),('output differs',script,args,record)
    for term in require:assert term in out,(script,args,term)
    print('PASS',script,*args,'same text as '+record if record else 'completed',hashlib.sha256(out.encode()).hexdigest()[:16],flush=True)
call('scripts/census_check.py','--refactor',record='checks/census_check.expected.txt')
call('scripts/vertex_general.py','0',record='checks/vertex_exception.expected.txt')
call('scripts/vertex_general.py','1',record='checks/vertex_general.expected.txt')
call('scripts/vertex_two.py',record='checks/vertex_two.expected.txt')
call('scripts/vertex_ram.py','../checks/vertex_general.expected.txt',require=['(17, 16, 9, 16, 8)','(31, 6, 16, 23, 26)'])
call('agent_analytic/ramified_verify.py',require=['PASS; only T2 left here'])
call('agent_geo/vertex_u_audit.py',require=['max wt 30'])
call('agent_geo/vertex_t3_audit.py',require=['min gap (2,'])
call('agent_geo/vertex_t0_audit.py',require=['119','13','18'])
call('agent_geo/proportional_critical_audit.py')
call('agent_geo/proportional_genus3_audit.py',require=['H gcd Hprime 1'])
call('agent_analytic/verify_exchange.py',require=['16938'])
call('agent_analytic/verify_variable.py',require=['identities of degrees <=24 verified'])
print('Replay finished. Asserts and stored outputs have the scope described in Reproduction.md.')
