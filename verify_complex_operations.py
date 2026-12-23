from itertools import product
from fractions import Fraction as F
import json
Z=list(product(range(-3,4),repeat=2))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def norm(a):return a[0]**2+a[1]**2
def probes(z): return tuple(norm(add(z,r)) for r in ((0,0),(1,0),(0,1)))
for a,b in product(Z,repeat=2):
    assert norm(mul(a,b))==norm(a)*norm(b)
    if norm(a)==norm(b):
        for w in ((1,0),(0,1),(-1,1)):
            assert norm(mul(a,w))==norm(mul(b,w))
for z in Z:
    i0,i1,ii=probes(z)
    assert (F(i1-i0-1,2),F(ii-i0-1,2))==z
assert len(set(map(probes,Z)))==len(Z)
phases=[(1,0),(0,1),(-1,0),(0,-1)]
sync=[]
for k,u,v in product(phases,phases,phases):
    # Common phase cannot affect a coherent sum where every contribution rotates.
    assert norm(add(mul(k,u),mul(k,v)))==norm(add(u,v))
    sync.append(norm(add(mul(k,u),mul(k,v))))
assert norm(add((1,0),(1,0)))!=norm(add((1,0),(-1,0)))
print(json.dumps({'pair_checks':len(Z)**2,'probe_injective_labels':len(Z),
                  'common_partial_sync_checks':len(sync),'single_magnitude_classes':len(set(map(norm,Z)))},indent=2))
