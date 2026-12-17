"""Exact negative regression testing the moving inputs of XIII.58."""
from fractions import Fraction as Q
from pathlib import Path
import runpy
assert __debug__
evaluate = runpy.run_path(str(Path(__file__).with_name('verify_laurent_seed.py')))['evaluate']
for h in (1,5,25):
    a = 3**h
    t = 3*a*a
    e = -t
    p = Q(4,1-t)
    q = Q(4,2+t)
    l = q-1-p/4
    v = dict(m=3,A=[0,a],p=[str(p),0],Q=[str(q),0],r=[0,str(Q(1,18*a**3))],
             B=0,D=2*e**3,F=str(e**2-l*l/4),M='1/4',e=e)
    try:
        evaluate(v)
    except ValueError as err:
        assert str(err).startswith('identity fails at formal r='),err
        print('h',h,'seed accepted, identity rejected:',err)
    else:
        raise AssertionError('nonidentity passed')
