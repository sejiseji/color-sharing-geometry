#!/usr/bin/env python3
"""Independent integer RGB threshold / partial-bin / cover oracle review.

Imported candidate code is tested against interval endpoint and direct integer
oracles. Run with PYTHONDONTWRITEBYTECODE=1 to avoid cache files.
"""
import itertools as it
import json
import random
import audit_threshold as candidate

widths=(1,2,3,7,8,17,31,63,127,128,255,256,257,1024)
def exact(a,b):
    assert len(a)==len(b)==3
    ar,ag,ab=a;br,bg,bb=b
    return (ar-br)**2+(ag-bg)**2+(ab-bb)**2
def interval(z,k):
    return z*k,min(255,(z+1)*k-1)
def endpoint_range(alo,ahi,blo,bhi):
    lo=max(0,blo-ahi,alo-bhi)
    hi=max(abs(alo-bhi),abs(ahi-blo))
    return lo*lo,hi*hi

channel_checks=0; truncated_checks=0; loose_bounds=0
for k in widths:
    bb=[interval(z,k) for z in range(255//k+1)]
    for i,a in enumerate(bb):
        for j,b in enumerate(bb):
            lo_true,hi_true=endpoint_range(*a,*b)
            lo,hi=candidate.bounds((a[0],),(b[0],),k)
            assert lo<=lo_true<=hi_true<=hi
            if (a[1]-a[0]!=k-1) or (b[1]-b[0]!=k-1):
                truncated_checks+=1
                loose_bounds+=int((lo,hi)!=(lo_true,hi_true))
            # Endpoints and overlapping interval points realize exact range.
            corners=[(x-y)**2 for x,y in it.product(a,b)]
            assert max(corners)==hi_true
            if lo_true==0:assert max(a[0],b[0])<=min(a[1],b[1])
            else:assert min(corners)==lo_true
            channel_checks+=1

rng=random.Random(970137)
rgb_pairs=0; decisions=0; naive_wrong=0
counts={"accept":0,"reject":0,"fallback":0,"false_accept":0,"false_reject":0}
for k in widths:
    edges=sorted({v for j in range(255//k+1) for v in (j*k-1,j*k,j*k+1,(j+1)*k-1,(j+1)*k) if 0<=v<=255}|{0,1,254,255})
    # Edge-focused, all channels independently sampled from partial/adjacent bins.
    source=[(tuple(rng.choice(edges) for _ in range(3)),tuple(rng.choice(edges) for _ in range(3))) for _ in range(1200)]
    source.extend((tuple(rng.randrange(256) for _ in range(3)),tuple(rng.randrange(256) for _ in range(3)))for _ in range(400))
    # Deliberate extremal same-/adjacent-bin cases plus largest RGB separation.
    source.extend([((0,0,0),(255,255,255)),((255,0,255),(0,255,0)),((255,255,255),(255,255,255)),
                   ((0,0,0),(min(k-1,255),)*3),((min(k-1,255),)*3,(min(k,255),)*3)])
    for a,b in source:
        d=exact(a,b)
        ba=tuple((z//k)*k for z in a);bb=tuple((z//k)*k for z in b)
        lo,hi=candidate.bounds(ba,bb,k)
        exact_box=[endpoint_range(*interval(x//k,k),*interval(y//k,k)) for x,y in zip(a,b)]
        assert lo<=sum(v[0] for v in exact_box)<=d<=sum(v[1] for v in exact_box)<=hi
        rgb_pairs+=1
        for t in {max(0,d-1),d,d+1,max(0,lo-1),lo,lo+1,max(0,hi-1),hi,hi+1,0,195075,rng.randrange(195076)}:
            got=candidate.decision(a,b,t,k)
            expected=d<=t
            counts["false_accept"]+=int(got and not expected)
            counts["false_reject"]+=int(not got and expected)
            assert got==expected
            c=candidate.classify(lo,hi,t)
            counts["fallback" if c is None else "accept" if c else "reject"]+=1
            naive_wrong+=int((exact(ba,bb)<=t)!=expected)
            decisions+=1

def independent_cover(table,t):
    n=len(table);q=len(table[0]); mandatory=[]
    for x in range(n):
        if not any(max(exact(table[x][a],table[x][b])for a in range(q))<=t for b in range(q)):
            mandatory.append(x)
    cover_sets={}
    for b in range(q):
        cover_sets[b]={a for a in range(q) if all(exact(table[x][a],table[x][b])<=t for x in mandatory)}
    feasible=[]
    universe=set(range(q))
    for selection in range(1,1<<q):
        reps=tuple(b for b in range(q) if selection>>b&1)
        if set().union(*(cover_sets[b]for b in reps))==universe:
            feasible.append(reps)
    best=min(map(len,feasible))
    return tuple(mandatory),tuple(sorted(x for x in feasible if len(x)==best))

cover_cases=0
for n,q in ((1,1),(1,4),(3,4),(4,5),(5,6)):
    for k in (1,3,7,16,31,256,257):
        for _ in range(12):
            # Mixture of exact duplicate and endpoint colors, including all mandatory-empty cases.
            pal=[(0,0,0),(255,255,255),(254,1,255),(min(k-1,255),)*3,(min(k,255),)*3]
            tab=[[rng.choice(pal) if rng.randrange(2)==0 else tuple(rng.randrange(256)for _ in range(3))for a in range(q)]for x in range(n)]
            for t in (0,1,9,64**2,195075):
                expected=independent_cover(tab,t)
                assert candidate.feasible(tab,t,k,False)==expected
                assert candidate.feasible(tab,t,k,True)==expected
                cover_cases+=1

# Not only a tie: ranking order can reverse, despite equal certified feasibility.
a=(7,0,0);b=(1,0,0);c=(8,0,0);k=8;t=36
assert candidate.decision(a,b,t,k) and candidate.decision(a,c,t,k)
assert exact(a,b)>exact(a,c)
assert exact(candidate.bucket(a,k),candidate.bucket(b,k))<exact(candidate.bucket(a,k),candidate.bucket(c,k))

print(json.dumps({"status":"PASS","seed":970137,"bin_widths":widths,"independent_box_pairs":channel_checks,
    "partial_last_bin_pairs":truncated_checks,"looser_partial_bin_pairs":loose_bounds,
    "rgb_pairs":rgb_pairs,"threshold_decisions":decisions,"branch_counts":counts,
    "naive_wrong":naive_wrong,"independent_cover_cases":cover_cases,
    "ranking_reversal":{"query":a,"candidates":[b,c],"true_distances2":[36,1],"bin_distances2":[0,64],"threshold2":36},
    "scope":"Finite exact RGB code distance, no perceptual distance or rank equivalence; partial bin bound conservative; valid positive widths only"},indent=2))
