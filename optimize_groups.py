"""Explicit finite-state grouping under two costs. Not a runtime bandwidth benchmark.
Uses exact scene labels and a synthetic design target, not visual ground truth."""
from itertools import combinations
from math import hypot, sqrt
from pathlib import Path
import json
from experiment import cost

sites = [(0,0),(1,0),(.5,sqrt(3)/2),(.5,sqrt(3)/6),(2.0,0),(2.5,.5)]
names = ["water","foam","wet sand","reflection","stone","plant"]
# Equal reward for all cross-role pairs inside the author-selected near-shore group;
# small weight for stone/plant sharing. These are authored constraints.
weights = {tuple(p): 2 for p in combinations(range(4),2)}
weights[(4,5)] = 1
def partitions(n):
    if n==0:
        yield ()
        return
    for p in partitions(n-1):
        yield p+((n-1,),)
        for j in range(len(p)):
            yield p[:j]+(p[j]+(n-1,),)+p[j+1:]
def reward(p):
    return sum(weights.get(tuple(sorted(pair)),0) for g in p for pair in combinations(g,2))
def wire(g):
    # Minimal spanning tree of pairwise shared wires. Not the ATG asymptotic optimum.
    if len(g)<=1:return 0.
    visited={g[0]}; remaining=set(g[1:]); total=0.
    while remaining:
        d,j=min((hypot(sites[i][0]-sites[j][0],sites[i][1]-sites[j][1]),j) for i in visited for j in remaining)
        total+=2*d
        visited.add(j);remaining.remove(j)
    return total
def geom(g):return cost([sites[i] for i in g],4)
def solve(budget,metric):
    options=[(reward(p),sum(metric(g) for g in p),p) for p in partitions(len(sites))]
    val,spent,p=min((x for x in options if x[1]<=budget+1e-9),key=lambda x:(-x[0],x[1],x[2]))
    return {"reward":val,"cost":spent,"groups":[[names[i] for i in g] for g in p]}
rows=[{"budget":b,"ATG_explicit_label":solve(b,geom),"pairwise_spanning_tree":solve(b,wire)} for b in [0,1,2,3,4,5,6]]
assert len(list(partitions(6)))==203
assert rows[3]["ATG_explicit_label"]["reward"]==12
assert rows[3]["pairwise_spanning_tree"]["reward"]<12
p=Path(__file__).parent/'results'/'group_budget.json'
p.write_text(json.dumps({"sites":sites,"names":names,"author_weights":{str(k):v for k,v in weights.items()},"evaluated_partitions":203,"results":rows},indent=2))
print(p.read_text())
