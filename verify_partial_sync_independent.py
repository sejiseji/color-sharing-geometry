"""Independent exact-rational reconstruction of deterministic common components.
Compared with verify_partial_sync.assess for binary exhaustive tables plus ternary random cases.
"""
from itertools import product
from collections import Counter
from fractions import Fraction
import random, io, contextlib, json
with contextlib.redirect_stdout(io.StringIO()):
    from verify_partial_sync import assess

def oracle(rows):
    # Independent connectivity via union-find.
    root={("A",a):("A",a) for a,b in rows}
    root.update({("B",b):("B",b) for a,b in rows})
    def find(x):
        while root[x]!=x:
            x=root[x]
        return x
    for a,b in rows:
        root[find(("A",a))]=find(("B",b))
    groups={}
    for a,b in rows:
        groups.setdefault(find(("A",a)),[]).append((a,b))
    rebuilt= Counter()
    # Explicitly simulate conditional independent law on every component.
    for vals in groups.values():
        p_k=Fraction(len(vals),len(rows))
        aa=Counter(x for x,y in vals);bb=Counter(y for x,y in vals)
        for x,y in product(aa,bb):
            rebuilt[x,y]+=p_k*Fraction(aa[x],len(vals))*Fraction(bb[y],len(vals))
    original=Counter({p:Fraction(n,len(rows)) for p,n in Counter(rows).items()})
    return original==rebuilt

count=0
for q in range(1,6):
    for rows in product(list(product((0,1),repeat=2)),repeat=q):
        assert oracle(rows)==assess(rows)["exact_common_private_law"]
        count+=1
rng=random.Random(41)
for i in range(2000):
    rows=[(rng.randrange(3),rng.randrange(3)) for _ in range(rng.randrange(1,10))]
    assert oracle(rows)==assess(rows)["exact_common_private_law"]
print(json.dumps({"binary_tables":count,"ternary_random_tables":2000,"all_exact_rational_checks_agree":True},indent=2))
