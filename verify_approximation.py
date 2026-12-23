from itertools import product
from collections import Counter
from math import log2
import json

# grayscale displayed sRGB code values (neutral axis; one-dimensional distance).
positions=[0,2,7,13]
table=[[30,80,150,210],[31,83,151,212],[60,140,151,212],[61,144,152,214]]
q=len(table)
tau=4; eps=4
diam=[max(row[x] for row in table)-min(row[x] for row in table) for x in range(4)]
keep=[x for x in range(4) if diam[x]>tau]
centers=[0,2]
def sigd(a,b):return max((abs(table[a][x]-table[b][x]) for x in keep),default=0)
mapping=[min(centers,key=lambda b:(sigd(a,b),b)) for a in range(q)]
approx=[tuple(table[mapping[a] if x in keep else 0][x] for x in range(4)) for a in range(q)]
errors=[max(abs(x-y) for x,y in zip(table[a],approx[a])) for a in range(q)]
assert max(errors)<=max(tau,eps)
assert max(sigd(a,mapping[a]) for a in range(q))<=eps
assert keep==[0,1]
assert table[0]!=list(approx[-1])
# For 2 axes, all binary increments and all single-axis representatives, check
# per-axis bound on all contexts and sequential replacement bound.
count=0
for values in product(range(3),repeat=4):
    C=lambda a,b:values[2*a+b]
    for r,s in product(list(product((0,1),repeat=2)),repeat=2):
        u=max(abs(C(a,b)-C(r[a],b)) for a,b in product((0,1),repeat=2))
        v=max(abs(C(a,b)-C(a,s[b])) for a,b in product((0,1),repeat=2))
        assert all(abs(C(a,b)-C(r[a],s[b]))<=u+v for a,b in product((0,1),repeat=2))
        count+=1
print(json.dumps({'positions':positions,'source_table':table,'tau':tau,'epsilon':eps,'site_diameter':diam,
                  'kept_sites':keep,'centers':centers,'mapping':mapping,'center_multiplicity':dict(Counter(mapping)),
                  'approx_table':approx,'max_per_state_error':errors,'max_error':max(errors),
                  'original_cost':13*log2(4),'approx_cost':2*log2(2),
                  'two_axis_cases':count},indent=2))
