import json
from itertools import product
from math import log2
Z=list(product(range(-2,3),repeat=2))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def rot(a):return (-a[1],a[0])
def power(a):return a[0]**2+a[1]**2
for a,b in product(Z,repeat=2):
    assert power(add(a,b))==power(a)+power(b)+2*(a[0]*b[0]+a[1]*b[1])
    assert power(add(rot(a),rot(b)))==power(add(a,b))
phases=[(1,0),(0,1),(-1,0),(0,-1)]
refs=[(1,0),(-1,0),(0,1)]
mag=[tuple(power(z) for _ in refs[:2]) for z in phases]
two=[tuple(power(add(z,r)) for r in refs[:2]) for z in phases]
three=[tuple(power(add(z,r)) for r in refs) for z in phases]
assert len(set(mag))==1 and len(set(two))==3 and len(set(three))==4
print(json.dumps({'pair_checks':len(Z)**2,'phases':phases,'two_sites_intensity_numerator_over_4':two,
                  'add_interior_reference':three,'declared_cost_two_and_three':3*log2(4),
                  'reduced_cost_two':3*log2(len(set(two))),'reduced_cost_three':3*log2(len(set(three))),
                  'magnitude_only_classes':len(set(mag))},indent=2))
