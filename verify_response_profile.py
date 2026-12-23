"""Choquet layer integral: absolute monotonicity versus max normalization."""
from fractions import Fraction as F
from itertools import product
import json

p=(0,1)
def layer(values):
    levels=sorted({0,*values}); out=F(0)
    for a,b in zip(levels,levels[1:]):
        support=[x for x,v in zip(p,values) if v>a]
        width=max(support)-min(support) if support else 0
        out+=(b-a)*width
    return out
def norm(v):
    return layer(v)/max(v) if max(v)>0 else F(0)
assert layer((1,1))==layer((1,2))==1
assert norm((1,1))==1 and norm((1,2))==F(1,2)
n=0
for a,b in product(product(range(4),repeat=2),repeat=2):
    if all(x<=y for x,y in zip(a,b)):
        assert layer(a)<=layer(b)
        n+=1
print(json.dumps({"normalization_counterexample":[1,0.5],"absolute_integral":[1,1],
                  "ordered_response_pairs":n,"absolute_monotonicity_pass":True},indent=2))
