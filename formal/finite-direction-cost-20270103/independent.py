"""Independent interval-cell and multi-direction audit, exact integers."""
from itertools import combinations,product
from random import Random
import json
subsets=[s for k in range(1,7) for s in combinations(range(-3,3),k)]
n=ins=0
for A,B in product(subsets,repeat=2):
    # Count actual unit cells, not endpoint arithmetic.
    a=set(range(min(A),max(A))); b=set(range(min(B),max(B)))
    h=set(range(min(A+B),max(A+B)))
    assert len(h)==len(a)+len(b)-len(a&b)+len(h-(a|b))
    n+=1
    for x in range(-5,6):
        new=set(range(min(A+(x,)),max(A+(x,))))
        assert len(new-a)==max(0,min(A)-x)+max(0,x-max(A))
        assert (not (new-a))==(min(A)<=x<=max(A))
        ins+=1
rng=Random(81793);cases=0
for _ in range(5000):
    A=[(rng.randrange(-5,6),rng.randrange(-5,6)) for i in range(rng.randrange(1,8))]
    B=[(rng.randrange(-5,6),rng.randrange(-5,6)) for i in range(rng.randrange(1,8))]
    lhs=rhs=gap=overlap=0
    for (u,v),w in zip([(1,0),(0,1),(1,1),(1,-1),(2,3)], [rng.randrange(0,9) for _ in range(5)]):
        p=[u*x+v*y for x,y in A]; q=[u*x+v*y for x,y in B]
        a=set(range(min(p),max(p)));b=set(range(min(q),max(q)));h=set(range(min(p+q),max(p+q)))
        lhs+=w*len(h);rhs+=w*(len(a)+len(b))
        gap+=w*len(h-(a|b));overlap+=w*len(a&b)
    assert lhs-rhs==gap-overlap and ((lhs<=rhs)==(gap<=overlap))
    cases+=1
print(json.dumps({"interval_pairs":n,"insertions":ins,"weighted_sample_cases":cases,"scope":"exact integer finite cells; no continuum or runtime claim"},indent=2))
