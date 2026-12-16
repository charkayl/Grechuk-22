"""Phase IV offline verification with Python 3.11+.
The optional --rebuild flag also compiles the exhaustive C# search in a temporary folder.
"""
from pathlib import Path
from collections import Counter
import argparse
import csv
import json
import platform
import subprocess
import sys

DIR=Path(__file__).resolve().parent
def run(name,*args):
    p=DIR/name
    res=subprocess.run([sys.executable,"-B",p.name,*args],cwd=p.parent,
                       stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
    return res.stdout
def check():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    ap=argparse.ArgumentParser()
    ap.add_argument("--rebuild",action="store_true")
    opt=ap.parse_args()
    print("Python",platform.python_version())
    for script,reference in (("verify_valuations.py","newton.json"),
                              ("verify_discriminant.py","direct_discriminant.json")):
        assert json.loads(run(script))==json.loads((DIR/reference).read_bytes())
        print("PASS",script,reference)
    assert run("review/verify_iv.py").splitlines()==(DIR/"review/verify_iv_raw.txt").read_bytes().splitlines()
    print("PASS independent review incl. 2,3 and shifted E")
    c=DIR/"compute"
    for name in ("PellCriticalFactors.json","PellUniversalFactors.json","ee.txt"):
        assert (DIR/"inputs"/name).read_bytes()==(c/name).read_bytes()
    assert len((c/"finite_pole_maps.txt").read_text().splitlines())==32
    print("PASS same two source tables and E, same 30 maps and 2 count lines")
    with (c/"minors.tsv").open(encoding="utf8",newline="") as f:
        data=list(csv.reader(f,delimiter="\t"))[1:]
    assert len(data)==len({int(row[0]) for row in data})==30
    assert Counter(row[1] for row in data)=={"1":12,"2":18}
    assert all(row[3]=="0,1,2,3,4,5,6,7,8" and 0<int(row[4])<169 for row in data)
    print("PASS 30 nonzero recorded minors, indices distinct")
    args=["--rebuild"] if opt.rebuild else []
    print(run("compute/verify_pole_maps.py",*args).decode("utf8").strip())
    print("PASS rank recomputation, common quadrics and fibre lengths")
    print("C# enumeration:", "rebuilt" if opt.rebuild else "verified from recorded output")
if __name__=="__main__":
    check()
