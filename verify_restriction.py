from itertools import product
from collections import Counter
from fractions import Fraction
from math import log2
import json

def assess(rows):
    q=len(rows)
    counts=Counter(rows)
    axes=[Counter(row[i] for row in rows) for i in range(len(rows[0]))]
    combos=list(product(*(sorted(a) for a in axes)))
    actual={c:Fraction(counts[c],q) for c in combos}
    split={}
    for c in combos:
        p=Fraction(1)
        for a,v in zip(axes,c):
            p*=Fraction(a[v],q)
        split[c]=p
    exact=actual==split
    # Compare the joint count identity using exact integer arithmetic.
    for c in combos:
        expected=1
        for a,v in zip(axes,c): expected*=a[v]
        assert (actual[c]==split[c])==(counts[c]*q**(len(axes)-1)==expected)
    full=len(counts)==len(combos)
    if exact:
        assert full
        assert len(combos)<=q
    return {"q":q,"r_joint":len(counts),"r_regions":[len(a) for a in axes],
            "same_support":full,"same_distribution":exact,
            "new_patterns":[list(c) for c in combos if c not in counts],
            "original_law":{str(c):str(p) for c,p in actual.items() if p},
            "split_law":{str(c):str(p) for c,p in split.items() if p}}

n=0; support_only=0; exact=0
for q in range(1,7):
    for rows in product(list(product(range(2),repeat=2)),repeat=q):
        r=assess(rows)
        n+=1
        exact+=r['same_distribution']
        support_only+=r['same_support'] and not r['same_distribution']
assert n==5460
examples={
    "independent_bits": assess(list(product(range(2),repeat=2))),
    "shared_bit": assess([(0,0),(1,1)]),
    "full_support_but_dependent":assess([(0,0),(0,0),(0,1),(1,0),(1,1)]),
    "nonuniform_independent":assess([(0,0),(0,0),(0,1),(0,1),(1,0),(1,1)]),
    "parity_three":assess([(a,b,a^b) for a,b in product(range(2),repeat=2)])
}
assert examples['independent_bits']['same_distribution']
assert not examples['shared_bit']['same_support']
assert examples['full_support_but_dependent']['same_support'] and not examples['full_support_but_dependent']['same_distribution']
assert examples['nonuniform_independent']['same_distribution']
assert not examples['parity_three']['same_support']
for i,j in [(0,1),(0,2),(1,2)]:
    assert assess([(row[i],row[j]) for row in [(a,b,a^b) for a,b in product(range(2),repeat=2)]])['same_distribution']
# Positions 0,2,8,10; two local color maps see only their corresponding bit.
examples['independent_bits']['original_cost']=10*log2(4)
examples['independent_bits']['split_cost']=2*log2(2)+2*log2(2)
examples['shared_bit']['original_cost']=10*log2(2)
examples['shared_bit']['split_cost']=2*log2(2)+2*log2(2)
print(json.dumps({"exhaustive_tables":n,"independent_tables":exact,
                  "full_support_but_dependent_tables":support_only,
                  "examples":examples},indent=2))
