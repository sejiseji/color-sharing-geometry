#!/usr/bin/env python3
"""Independent exact clamp-cell and quantization audit; finite algebra only."""
from fractions import Fraction as F
from itertools import product
from random import Random
import json
def clip(x,l,h):
    if x<l:return l
    if x>h:return h
    return x
def cases(vals,ws,l,h):
    D=sum(ws); assert D>0 and all(w>=0 for w in ws)
    active=[x for x,w in zip(vals,ws) if w]
    a=sum((F(w,D)*x for x,w in zip(vals,ws)),F(0))
    b=sum((F(w,D)*clip(x,l,h) for x,w in zip(vals,ws)),F(0))
    # Classify the positive-weight convex interval by whether one affine law
    # applies everywhere; not the author code's branch routine.
    m=min(active);M=max(active)
    valid=(M<=l) or (l<=m and M<=h) or (h<=m)
    if valid:assert b==clip(a,l,h)
    return valid,b!=clip(a,l,h)
n=cert=fail=accidental=0
for vals in product(range(-2,5),repeat=3):
    for w in product(range(3),repeat=3):
        if not sum(w):continue
        for lo,hi in [(0,2),(0,0),(-1,3)]:
            c,d=cases(vals,w,lo,hi); n+=1;cert+=c;fail+=d;accidental+=not c and not d
rng=Random(280113);m=matrix_cert=0
for _ in range(3000):
    k=rng.randrange(1,7); RGB=[tuple(rng.randrange(0,256) for _ in range(3)) for j in range(k)]
    ws=[rng.randrange(0,6) for j in range(k)]
    if sum(ws)==0:ws[0]=1
    t=[sum((F(w,sum(ws))*v[i] for w,v in zip(ws,RGB)),F(0)) for i in range(3)]
    for j in range(3):
        row=[F(rng.randrange(-6,7),rng.randrange(1,6)) for i in range(3)];off=F(rng.randrange(-50,51))
        y=[sum(x*v for x,v in zip(row,px))+off for px in RGB]
        assert sum((F(w,sum(ws))*p for w,p in zip(ws,y)),F(0))==sum(c*v for c,v in zip(row,t))+off
        c,d=cases(y,ws,0,255);m+=1;matrix_cert+=c
floor=0
for k in range(-5,6):
    for p,q in product(range(8),repeat=2):
        a=F(k)+F(p,8);b=F(k)+F(q,8)
        for w in range(9):
            x=F(w,8)*a+F(8-w,8)*b
            assert x//1==k;floor+=1
# Same nonlinear sRGB branch, different values. Illustrative binary64 only.
def decode(v): return v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
a,b=64/255,192/255
assert a>0.04045 and b>0.04045
upper=abs(decode((a+b)/2)-(decode(a)+decode(b))/2)
assert upper>0.07
# Negative weights and a genuine exceptional cross-cell equality.
assert clip(-255,0,255)!=-255
assert (clip(-1,0,2)+clip(3,0,2))/2==clip(1,0,2)
print(json.dumps(dict(scalar_cases=n,certified=cert,cross_cell_disagreements=fail,cross_cell_accidental_equal=accidental,matrix_rows=m,matrix_certified=matrix_cert,floor_cases=floor,binary64_same_gamma_branch_difference=upper),indent=2))
