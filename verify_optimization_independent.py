"""Independent oracle for the published 480 finite optimization cases.
No calls to optimizer helpers except the final width/cost comparisons.
"""
import itertools as I
import math, random, json
import sharing_optimizer as target

def independent_width(points):
    p=list(set(points)); n=len(p)
    if n<2:return 0.
    cross=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    if all(cross(p[0],p[1],x)==0 for x in p):
        return max(math.dist(a,b) for a,b in I.combinations(p,2))
    edges=[]
    for a,b in I.combinations(p,2):
        signs=[cross(a,b,x) for x in p]
        if min(signs)<0<max(signs):continue
        d2=sum((a[i]-b[i])**2 for i in (0,1))
        if any(s==0 and not 0 <= sum((x[i]-a[i])*(b[i]-a[i]) for i in (0,1)) <= d2
               for x,s in zip(p,signs)):continue
        edges.append(math.dist(a,b))
    return sum(edges)/2

rng=random.Random(41); n=0; plans=0
for i in range(120):
    points=[(0,0),(2,0),(5,3),(13,2)]
    table=[[rng.randrange(15) for x in points] for a in range(5)]
    D=[[[abs(table[a][x]-table[b][x]) for b in range(5)]for a in range(5)]for x in range(4)]
    for eps in [0,1,3,5]:
        best=float("inf")
        for flags in I.product([False,True],repeat=4):
            S=[x for x,b in enumerate(flags) if b]
            if any(not any(all(abs(table[a][x]-table[b][x])<=eps for a in range(5))
                           for b in range(5)) for x in range(4) if x not in S):continue
            w=independent_width([points[x] for x in S])
            assert abs(w-target.width([points[x] for x in S]))<1e-9
            for k in range(1,6):
                for Q in I.combinations(range(5),k):
                    plans+=1
                    if all(any(all(abs(table[a][x]-table[b][x])<=eps for x in S)
                               for b in Q) for a in range(5)):
                        best=min(best,w*math.log2(k))
        assert abs(best-target.solve(D,points,eps)["cost"])<1e-9
        n+=1
# Accept the documented invalid cases only as explicit failures.
bad=[([],[],0),([[[0]]],[],0),([[[0]]],[(0,0)],-1),
     ([[[float("nan")]]],[(0,0)],0),([[[1]]],[(0,0)],0)]
for D,P,e in bad:
    try:target.solve(D,P,e)
    except ValueError:pass
    else:raise AssertionError("invalid input accepted")
print(json.dumps({"cases":n,"candidate_center_sets":plans,"invalid_inputs_rejected":len(bad)},indent=2))
