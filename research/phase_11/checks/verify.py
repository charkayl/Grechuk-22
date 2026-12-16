"""Replay Phase XI arithmetic and compare the archived digests. No network access."""
import csv
import json
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys

if not __debug__:
    raise SystemExit("Enable Python assertions")
base = Path(__file__).resolve().parent

def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

with TemporaryDirectory() as work:
    target = Path(work) / "checks"
    target.mkdir()
    run([sys.executable, "-B", "-X", "utf8", str(base / "test.py")], cwd=work, check=True)
    assert load(target / "test.json") == load(base / "test.json")
source = {item["file"]: item for item in load(base / "source_manifest.json")}
assert len(source) == 34
with (base.parent / "agent_lit/mit_hash_check.csv").open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
assert len(rows) == len({item["file"] for item in rows}) == 18
for item in rows:
    obj = source[item["file"]]
    assert obj["sha256"] == item["MIT sha256"] == item["computed sha256"]
    assert obj["git_blob"] == item["git blob"]

slopes=[]
for a,b,d in [(Q(3,2),Q(1,2),0),(4,Q(1,6),0),(2,Q(1,6),Q(1,2))]:
    assert 2*(a*b+d)-1-(1+2*a)*Q(1,100)>0
    slopes.append(str(2*(a*b+d)-1))
admiss=[(n,w,16*n//3-2*w) for n in range(3,34,3) for w in range(4,n,4) if 6*w>=5*n+3]
assert admiss[:5]==[(9,8,32),(18,16,64),(21,20,72),(27,24,96),(30,28,104)]
strict=[];zero=[]
for N in (9,18):
 for W in range(1,25):
  for f in range(3):
   for b in range(3):
    if W<=3*f+5*b or N>W+b:continue
    if W<=Q(7*N,9)+f:strict.append([N,W,f,b])
    if W==8*N//3+f-b:zero.append([N,W,f,b])
assert strict==[[9,9,2,0]]
assert all(N==9 and W>=22 and f<=b for N,W,f,b in zero)
result = dict(mit_hashes=len(rows), net_pair_slopes=slopes,
              admissible_through_33=[list(t) for t in admiss], strict_branch=strict, zero_branch=zero)
assert result == load(base / "verification.json")
print("PASS XI sample, digest comparisons, slopes and local arithmetic")
