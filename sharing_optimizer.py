"""Exact combinatorial search in a restricted one-factor representative family.

Distances are precomputed per site, original label, representative label.
Metric-specific distances may be rounded floating-point values.
The geometric width is exact as a real formula on planar point sets; the
implementation evaluates it numerically.
"""
from itertools import combinations
from math import hypot, log2, dist, isfinite

def width(points):
    p=sorted(set(tuple(x) for x in points))
    if any(len(x)!=2 or any(not isfinite(v) for v in x) for x in p):
        raise ValueError("width accepts finite planar points only")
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
    if not isfinite(eps) or eps < 0:
        raise ValueError("epsilon must be finite and nonnegative")
    if not points or not D or len(points)!=len(D):
        raise ValueError("nonempty matching points and distance tables required")
    if any(len(p)!=2 or any(not isfinite(v) for v in p) for p in points):
        raise ValueError("finite planar points required")
    q=len(D[0])
    if q==0 or any(len(dx)!=q or any(len(row)!=q for row in dx) for dx in D):
        raise ValueError("every site requires a nonempty square distance table of common size")
    if any(not isfinite(v) or v<0 for dx in D for row in dx for v in row):
        raise ValueError("finite nonnegative distances required")
    if any(dx[a][a]!=0 for dx in D for a in range(q)):
        raise ValueError("the distance from a label to itself must be zero")
    mandatory,fixed=fixed_choices(D,eps)
    sites=list(range(len(points))) if keep_all else mandatory
    Q,mapping,count=best_cover(D,sites,eps)
    out=evaluate(D,points,sites,Q,mapping,fixed)
    assert out['max_error']<=eps
    out['candidate_center_sets_checked']=count
    return out
