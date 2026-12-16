"""Corrected finite-field switching transitions; pure Python standard library."""
import argparse,json,platform,sys,time
from collections import deque
from pathlib import Path

PRIMES=(3,5,7,11,13,17,19,23,29,31,37,41,43,47)
SWITCH_SETS=((2,3),(2,3,5))

def is_prime(n):
    if n<2:return False
    d=2
    while d*d<=n:
        if n%d==0:return False
        d+=1
    return True

def swap_last_two(v): return (v[0],v[2],v[1])

def raw_step(x,t,b,k,p=None):
    if p is None:
        xp=x-k*t
        bp=b-k*(x*x+x*xp+xp*xp)
        return (xp,bp,t)
    xp=(x-k*t)%p
    bp=(b-k*(x*x+x*xp+xp*xp))%p
    return (xp,bp,t%p)

def transition(s,k,p):
    return raw_step(*s,k,p)

def get_states(p):
    squares={i*i%p for i in range(p)}
    states=[]
    for x in range(p):
        rhs=(x*x*x-2)%p
        for t in range(p):
            if t:
                bs=[rhs*pow(t,-1,p)%p]
            elif rhs==0:
                bs=range(p)
            else:
                continue
            for b in bs:
                if (-t-b)%p in squares:states.append((x,t,b))
    return states,squares

def functional_cycle_state_count(states,idx,k,p,squares):
    next_index=[]
    for s in states:
        out=transition(s,k,p)
        assert out[1]*out[2]%p==(out[0]**3-2)%p
        next_index.append(idx[out] if out in idx else -1)
    color=bytearray(len(states)); oncycle=bytearray(len(states))
    for start in range(len(states)):
        if color[start]:continue
        path=[];position={};v=start
        while v!=-1 and color[v]==0:
            color[v]=1;position[v]=len(path);path.append(v);v=next_index[v]
        if v!=-1 and color[v]==1 and v in position:
            for w in path[position[v]:]:oncycle[w]=1
        for w in path:color[w]=2
    return sum(oncycle)

def graph_layers(states,idx,ks,p,squares):
    adj=[{} for _ in states]
    for i,s in enumerate(states):
        for k in ks:
            out=transition(s,k,p)
            assert out[1]*out[2]%p==(out[0]**3-2)%p
            if (-out[1]-out[2])%p in squares and out in idx:
                adj[i].setdefault(idx[out],[]).append(k)
    distinct=[set(row) for row in adj];indeg=[0]*len(states)
    for row in distinct:
        for j in row:indeg[j]+=1
    remaining=set(range(len(states)));layers=[]
    while remaining:
        layer=sorted(i for i in remaining if indeg[i]==0)
        if not layer:break
        layers.append(layer)
        for i in layer:
            remaining.remove(i)
            for j in distinct[i]:indeg[j]-=1
    edge_count=sum(len(r) for r in distinct)
    if not remaining:
        layerof={v:L for L,layer in enumerate(layers) for v in layer}
        assert all(layerof[j]>layerof[i] for i,row in enumerate(distinct) for j in row)
        return {'ks':list(ks),'acyclic':True,'vertices':len(states),'edge_count':edge_count,
                'residual_vertex_count':0,'elimination_layers':layers,'layer_count':len(layers),'cycle_witness':[]}
    # Find a labelled cycle among the residual vertices.
    color={};parent={};cycle=None
    def dfs(v):
        nonlocal cycle
        color[v]=1
        for w in sorted(distinct[v]):
            if w not in remaining:continue
            if color.get(w,0)==0:
                parent[w]=(v,adj[v][w][0])
                if dfs(w):return True
            elif color[w]==1:
                back=[(v,w,adj[v][w][0])];cur=v
                while cur!=w:
                    prev,k=parent[cur];back.append((prev,cur,k));cur=prev
                cycle=list(reversed(back));return True
        color[v]=2;return False
    for v in sorted(remaining):
        if color.get(v,0)==0 and dfs(v):break
    witness=[]
    for u,v,k in cycle or []:
        witness.append({'source':list(states[u]),'k':k,'target':list(states[v])})
    return {'ks':list(ks),'acyclic':False,'vertices':len(states),'edge_count':edge_count,
            'residual_vertex_count':len(remaining),'elimination_layers':layers,
            'peeled_vertex_count':sum(map(len,layers)),'remaining_vertex_indices':sorted(remaining),
            'cycle_witness':witness}

def verify_step_example():
    s=(-2,1,-10);k=-2;out=raw_step(*s,k)
    assert out==(0,-2,1),out
    un=swap_last_two(out)
    assert un==(0,1,-2) and swap_last_two(un)==out
    # Same check in every field under consideration (using residues).
    modular=[]
    for p in PRIMES:
        oi=raw_step(*(v%p for v in s),k,p)
        expected=tuple(v%p for v in out)
        assert oi==expected
        assert swap_last_two(oi)==tuple(v%p for v in un)
        modular.append({'p':p,'input':[v%p for v in s],'k':k%p,'output_order_xprime_bprime_t':list(oi),
                        'inverse_permutation_xprime_t_bprime':list(swap_last_two(oi))})
    return {'integer_input':list(s),'integer_k':k,'expected_output_order_xprime_bprime_t':list(out),
            'inverse_permutation_xprime_t_bprime':list(un),'modular_checks':modular}

def run():
    results=[]
    for p in PRIMES:
        assert is_prime(p)
        states,squares=get_states(p);idx={s:i for i,s in enumerate(states)}
        # Verify every stored state and all transitions in the requested coordinate order.
        assert all((t*b-x**3+2)%p==0 and (-t-b)%p in squares for x,t,b in states)
        counts=[{'k':k,'cycle_state_count':functional_cycle_state_count(states,idx,k,p,squares)} for k in range(p)]
        zero=[r['k'] for r in counts if r['cycle_state_count']==0]
        graphs=[]
        for rawset in SWITCH_SETS:
            ks=tuple(sorted(set(k%p for k in rawset)))
            g=graph_layers(states,idx,ks,p,squares)
            if g['acyclic']:
                assert g['residual_vertex_count']==0 and sum(map(len,g['elimination_layers']))==len(states)
            else:
                w=g['cycle_witness']; assert w
                for i,edge in enumerate(w):
                    src=tuple(edge['source']);dst=tuple(edge['target'])
                    assert transition(src,edge['k'],p)==dst
                    assert dst==tuple(w[(i+1)%len(w)]['source'])
            graphs.append(g)
        results.append({'p':p,'state_count':len(states),'states':[list(s) for s in states],
                        'fixed_k_cycle_state_counts':counts,'zero_cycle_k_classes':zero,'switch_graphs':graphs})
    return {'prime_bound':47,'primes':list(PRIMES),'state_definition':'(x,t,b) with tb=x^3-2 and -t-b a square including 0',
            'transition_output_order':'(xprime,bprime,t), stored as next state (xprime,tnew=bprime,bnew=t)',
            'switch_sets':[[2,3],[2,3,5]],'step_order_and_inverse_check':verify_step_example(),'results':results,
            'python':sys.version,'platform':platform.platform()}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path,default=Path(__file__).resolve().parent/'results.json')
    a=ap.parse_args();start=time.monotonic();out=run();out['elapsed_seconds']=time.monotonic()-start
    if not a.output.is_absolute():a.output=a.output.resolve()
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    summary=[]
    for r in out['results']:
        summary.append({'p':r['p'],'state_count':r['state_count'],'zero_cycle_k_classes':r['zero_cycle_k_classes'],
                        'switch_graphs':[{'ks':g['ks'],'acyclic':g['acyclic'],'residual_vertex_count':g['residual_vertex_count'],
                                          'layer_count':g.get('layer_count')} for g in r['switch_graphs']]})
    brief={'summary':summary,'elapsed_seconds':out['elapsed_seconds'],'step_check':out['step_order_and_inverse_check']}
    print(json.dumps(brief,indent=2))
    Path(a.output.parent/'summary.json').write_text(json.dumps(brief,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':main()
