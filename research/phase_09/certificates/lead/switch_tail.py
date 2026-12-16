"""Discard states with no possible predecessor or successor in synchronised graphs."""
from switch_product import run
import json
K=[2,3,5,6,7,8,10,11]
factors=[8,9,11,13,17]
report=run(K,factors)
assert report['acyclic'] and len(report['joint'])==5
print(json.dumps(report,indent=2))
