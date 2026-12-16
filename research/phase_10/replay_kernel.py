"""Small diagnostic only. No writes to archived inputs."""
from pathlib import Path
import json, tempfile, shutil, sys, subprocess, math, csv
src=Path(__file__).resolve().parent/'certificates/compute/kernel'
def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for l,r in zip(a,b):compare(l,r)
    elif isinstance(a,float):
        assert math.isclose(a,b,rel_tol=5e-9,abs_tol=5e-9),(a,b)
    else:assert a==b,(a,b)
def read_csv(f):
    with f.open(encoding='utf-8-sig', newline='') as fp:
        return list(csv.DictReader(fp))
def as_value(t):
    if t.isdigit():return int(t)
    try:return float(t)
    except ValueError:return t
with tempfile.TemporaryDirectory(prefix='G22-X-kernel-') as temp:
    dest=Path(temp)
    shutil.copy2(src/'kernel_check.py',dest/'kernel_check.py')
    subprocess.run([sys.executable,'-B','-X','utf8','kernel_check.py'],cwd=dest,stdout=subprocess.PIPE,check=True)
    compare(*[json.loads((x/'results.json').read_text('utf8')) for x in [src,dest]])
    for file in ['relaxed_divisor_pairs.csv','X17_w_1_1000.csv']:
        rows=read_csv(src/file)
        assert len(rows)==len(read_csv(dest/file))
        for a,b in zip(rows,read_csv(dest/file)):
            assert set(a)==set(b)
            for k in a:compare(as_value(a[k]),as_value(b[k]))
        print('PASS',file,len(rows))
    print('Floating results are diagnostic only. Integer square tests are exact.')
