from itertools import product
from collections import Counter
import json

def width(S): return max(S)-min(S) if S else 0
def subsets(X):
    return [{x for x,b in zip(X,bits) if b} for bits in product((0,1),repeat=len(X)) if any(bits)]
X=list(range(6))
n=0; m=0
for S,T in product(subsets(X),repeat=2):
    if S&T:
        assert width(S|T)+width(S&T)<=width(S)+width(T)
        n+=1
    else:
        distance=min(abs(x-y) for x,y in product(S,T))
        assert width(S|T)<=width(S)+width(T)+distance
        m+=1
S,T={0,4,6},{4,6,10}
# Two independent latent color axes; shared sites use both.
def colors(a,b):
    return ('#214C70' if a==0 else '#A4C9D8',
            '#785B41' if a==b else '#A97965',
            '#785B41' if a==b else '#A97965',
            '#C4C5B7' if b==0 else '#ECE0C3')
independent=Counter(colors(a,b) for a,b in product((0,1),repeat=2))
sync=Counter(colors(z,z) for z in (0,1))
assert len(independent)==4 and len(sync)==2
res={"overlapping_pairs_checked":n,"disjoint_pairs_checked":m,
     "overlap_example":{"S":sorted(S),"T":sorted(T),"widths":[width(S),width(T)],
                       "intersection_width":width(S&T),"union_width":width(S|T),
                       "independent_declared_cost":width(S)+width(T),
                       "synchronized_declared_cost":width(S|T),
                       "independent_patterns":len(independent),"synchronized_patterns":len(sync)},
     "disjoint_counterexample":{"S":[0,1],"T":[10,11],
                                 "independent_cost":2,"synchronized_cost":11}}
print(json.dumps(res,indent=2))
