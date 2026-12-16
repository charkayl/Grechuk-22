"""Finish the previously archived |x|<=4000 seed set, retaining every singular branch."""
import json
from pathlib import Path
import sys
from unbounded_anchors import certificate
from anchor_lifts import normalized_possibilities, normalized_residual, inverse_jacobian,singular_first_digit

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'phase_02'))
from experiments import canonical_points,full_orbits

EXCEPTIONAL={(-1680,377,-170018),(-1627,494,-260565),(-1627,494,16529)}


def run():
    seeds=sorted(s for s in full_orbits(canonical_points(4000)) if 400<abs(s[0]) and s[1]>=0)
    assert len(seeds)==40
    data=[]
    for seed in seeds:
        if seed in EXCEPTIONAL:continue
        initials=list(normalized_possibilities(seed))
        regular=0
        empty=[]
        for v in initials:
            if inverse_jacobian(seed,v,normalized_residual) is not None:
                regular+=1
            else:
                assert not singular_first_digit(seed,v,normalized_residual)
                empty.append(dict(initial=v,status='empty mod 169'))
        c=certificate(seed) if regular else dict(seed=seed,rows=empty)
        assert all(r.get('candidate') is None for r in c['rows'])
        data.append(c)
        print(seed,'regular',regular,'empty at second digit',len(empty),flush=True)
        dest=ROOT/'additional_anchors.json'
        tmp=dest.with_suffix('.partial')
        tmp.write_text(json.dumps(data,separators=(',',':'))+'\n',encoding='utf-8')
        tmp.replace(dest)


if __name__=='__main__':
    run()
