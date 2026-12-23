"""Exact combinatorial search in a restricted one-factor representative family.

Distances are precomputed per site, original label, representative label.
Metric-specific distances may be rounded floating-point values.
The geometric width is exact as a real formula on planar point sets; the
implementation evaluates it numerically.
"""
from itertools import combinations
from math import hypot, log2, dist

def width(points):
    p=sorted(set(tuple(x) for x in points))
    if len(p)<2:return 0.
    def cross(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lower=[];upper=[]
    for x in p:
        while len(lower)>=2 and cross(lower[-2],lower[-1],x)<=0:lower.pop()
        lower.append(x)
    for x in reversed(p):
        while len(upper)>=2 and cross(upper[-2],upper[-1],x)<=0:upper.pop()
        upper.append(x)
    hull=lower[:-1]+upper[:-1]
    return sum(hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(hull,hull[1:]+hull[:1]))/2

def distances(table):
    # table[label][site] = coordinate tuple (one context)
    return [[[dist(a[x],b[x]) for b in table] for a in table] for x in range(len(table[0]))]

def fixed_choices(D,eps):
    q=len(D[0]); radii=[min((max(dx[a][b] for a in range(q)),b) for b in range(q)) for dx in D]
    return [x for x,(r,b) in enumerate(radii) if r>eps], [b for r,b in radii]

def best_cover(D,sites,eps):
    q=len(D[0]); full=(1<<q)-1
    ds=[[max((D[x][a][b] for x in sites),default=0.) for b in range(q)] for a in range(q)]
    masks=[sum(1<<a for a in range(q) if ds[a][b]<=eps) for b in range(q)]
    count=0
    for k in range(1,q+1):
        for Q in combinations(range(q),k):
            count+=1
            mask=0
            for b in Q:mask|=masks[b]
            if mask==full:
                mapping=[min(Q,key=lambda b:(ds[a][b],b)) for a in range(q)]
                return Q,mapping,count
    raise ValueError("no feasible cover")

def evaluate(D,points,sites,Q,mapping,fixed):
    active=set(sites); q=len(D[0])
    error=max(D[x][a][mapping[a] if x in active else fixed[x]] for x in range(len(D)) for a in range(q))
    return {'sites':list(sites),'centers':list(Q),'mapping':list(mapping),'fixed':list(fixed),
            'cost':width([points[x] for x in sites])*log2(len(Q)), 'max_error':error}

def solve(D,points,eps,keep_all=False):
    mandatory,fixed=fixed_choices(D,eps)
    sites=list(range(len(points))) if keep_all else mandatory
    Q,mapping,count=best_cover(D,sites,eps)
    out=evaluate(D,points,sites,Q,mapping,fixed)
    assert out['max_error']<=eps
    out['candidate_center_sets_checked']=count
    return out
