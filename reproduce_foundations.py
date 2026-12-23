"""Finite color distributions and exact small-case cost checks."""
from collections import Counter
from itertools import product
from math import log2

palettes = (
    ("#C9C9C5", "#A8B6BF"),
    ("#BDAA83", "#969B98"),
    ("#426D64", "#477D8D"),
)
def render(row):
    return tuple(p[i] for p, i in zip(palettes, row))

independent = [render(row) for row in product(range(2), repeat=3)]
shared_pairs = [render((u,v,u^v)) for u,v in product(range(2), repeat=2) for _ in range(2)]
shared_all = [render((z//2,z%2,(z//2)^(z%2))) for z in range(4) for _ in range(2)]
def marginal(xs, i, j):
    return Counter((x[i],x[j]) for x in xs)
for i,j in ((0,1),(0,2),(1,2)):
    assert marginal(independent,i,j)==marginal(shared_pairs,i,j)
assert len(set(independent))==8
assert len(set(shared_pairs))==4
assert Counter(shared_pairs)==Counter(shared_all)
cost_pair=(4+5)*log2(2)
cost_all=(3+4+5)/2*log2(4)
assert (cost_pair,cost_all)==(9,12)
print("All pairwise color distributions equal; joint patterns: 8 vs 4")
print("Equal joint color distributions, explicit costs:",cost_pair,cost_all)
