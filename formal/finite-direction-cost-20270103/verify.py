#!/usr/bin/env python3
"""Exact Fraction oracle; no external dependencies or repository writes."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import json

def span(points):
    p=sorted(points)
    return p[-1]-p[0]

def intervals(A,B):
    a,b=min(A),max(A); c,d=min(B),max(B)
    ends=sorted({a,b,c,d})
    # Cell classification independent of closed endpoint formula.
    counts=[F(0),F(0),F(0)]
    for u,v in zip(ends,ends[1:]):
        mid=(u+v)/2
        n=int(a<=mid<=b)+int(c<=mid<=d)
        counts[n]+=v-u
    g,_,o=counts
    assert o==max(F(0),min(b,d)-max(a,c))
    assert g==max(F(0),max(a,c)-min(b,d))
    return span(A),span(B),span(A|B),o,g

def main():
    coords=[F(x,3) for x in range(-3,4)]
    sets=[set(q) for n in range(1,len(coords)+1) for q in combinations(coords,n)]
    stats=dict(interval_pairs=0,intersecting=0,disjoint=0,point_increments=0,
               direction_lists=0,direction_values=0,merge_raises=0,merge_lowers=0,merge_equal=0,
               sampled_zero=0,sampled_positive=0,convex_combinations=0)
    for A,B in product(sets,repeat=2):
        a,b,h,o,g=intervals(A,B)
        assert h==a+b-o+g and o*g==0
        if A&B:
            assert h+span(A&B)<=a+b
            stats['intersecting']+=1
        else:
            stats['disjoint']+=1
        stats['interval_pairs']+=1
    for A in sets:
        for x in [F(i,6) for i in range(-8,9)]:
            inc=span(A|{x})-span(A)
            assert (inc==0)==(min(A)<=x<=max(A))
            assert inc>=0
            stats['point_increments']+=1
    r=Random(930179)
    def frac(): return F(r.randint(-30,30),r.randint(1,11))
    def pts(): return {tuple(frac() for _ in range(3)) for _ in range(r.randint(1,9))}
    def pr(A,d): return {sum((a*b for a,b in zip(p,d)),F(0)) for p in A}
    for _ in range(2500):
        A,B=pts(),pts()
        if r.randrange(2): B.add(next(iter(A)))
        X=tuple(frac() for _ in range(3))
        t=[F(0)]*5
        inside=True; inc=F(0)
        for __ in range(r.randint(1,12)):
            d=tuple(frac() for _ in range(3))
            w=F(r.randint(1,10),r.randint(1,10))
            U,V=pr(A,d),pr(B,d)
            s=intervals(U,V)
            t=[x+w*y for x,y in zip(t,s)]
            H=next(iter(pr({X},d)))
            inc+=w*(span(U|{H})-span(U))
            inside=inside and min(U)<=H<=max(U)
            P,Q=r.choice(list(A)),r.choice(list(A)); n,m=r.randint(0,20),r.randint(0,20)
            if n+m:
                Y=tuple((n*p+m*q)/(n+m) for p,q in zip(P,Q))
                assert span(U|pr({Y},d))==span(U)
                stats['convex_combinations']+=1
            stats['direction_values']+=1
        a,b,h,o,g=t
        assert h==a+b-o+g
        assert (h<=a+b)==(g<=o)
        if A&B: assert h<=a+b
        assert (inc==0)==inside
        stats['sampled_zero' if inc==0 else 'sampled_positive']+=1
        stats['merge_raises' if h>a+b else 'merge_lowers' if h<a+b else 'merge_equal']+=1
        stats['direction_lists']+=1
    # Triangle, outside point hidden by axis strips. x+y direction detects it.
    A={(F(0),F(0)),(F(1),F(0)),(F(0),F(1))}
    X={(F(1),F(1))}
    assert all(span(pr(A|X,d))==span(pr(A,d)) for d in [(1,0),(0,1)])
    assert span(pr(A|X,(1,1)))-span(pr(A,(1,1)))==1
    # Mixed directional budget: gap in x, overlap in y; for differing weights,
    # sign of the merge change can be positive, negative, or zero.
    A={(F(0),F(0)),(F(1),F(3))}
    B={(F(2),F(0)),(F(3),F(3))}
    x=intervals(pr(A,(1,0)),pr(B,(1,0)))
    y=intervals(pr(A,(0,1)),pr(B,(0,1)))
    assert (x[3],x[4],y[3],y[4])==(0,1,3,0)
    assert [w*x[4]-y[3] for w in [1,3,4]]==[-2,0,1]
    # Missing positive-weight hypothesis: zero weight hides an outside point.
    assert 0*(span({F(0),F(1),F(2)})-span({F(0),F(1)}))==0
    # Cost-zero singleton merge counterexample.
    assert intervals({F(0)},{F(5)})==(0,0,5,0,5)
    print(json.dumps({'status':'PASS','seed':930179,'counts':stats,'negatives':{
        'axis_strip_false_convex_membership':True,'mixed_direction_merge_delta':[-2,0,1],
        'zero_weight_hides_external_point':True,'disjoint_singletons_width':[0,0,5],
        'overlap_without_same_site':True}},indent=2))
if __name__=='__main__': main()
