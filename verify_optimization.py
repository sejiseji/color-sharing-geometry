import json, random
from itertools import product,combinations
from sharing_optimizer import distances,solve,fixed_choices,best_cover,evaluate
def brute(D,p,eps):
    mandatory,fixed=fixed_choices(D,eps); best=None; count=0
    for bits in product((0,1),repeat=len(p)):
        S=[x for x,b in enumerate(bits) if b]
        if not set(mandatory)<=set(S):continue
        Q,mapping,_=best_cover(D,S,eps)
        row=evaluate(D,p,S,Q,mapping,fixed); count+=1
        if best is None or row['cost']<best:best=row['cost']
    return best,count
rng=random.Random(41)
n=0; candidates=0
p=[(0,0),(2,0),(5,3),(13,2)]
for i in range(120):
    q=5
    table=[[(rng.randrange(0,15),) for x in p] for a in range(q)]
    D=distances(table)
    for eps in [0,1,3,5]:
        out=solve(D,p,eps)
        b,c=brute(D,p,eps)
        assert abs(out['cost']-b)<1e-9
        n+=1;candidates+=c
table=[[(30,),(80,),(150,),(210,)],[(31,),(83,),(151,),(212,)],
       [(60,),(140,),(151,),(212,)],[(61,),(144,),(152,),(214,)]]
p=[(0,0),(2,0),(7,0),(13,0)]
D=distances(table)
curve=[{'epsilon':eps,'optimized':solve(D,p,eps),'global_codebook':solve(D,p,eps,keep_all=True)}
       for eps in (0,1,2,3,4,8,30,64)]
for r in curve:assert r['optimized']['cost']<=r['global_codebook']['cost']+1e-9
print(json.dumps({'brute_cases':n,'feasible_site_subsets_checked':candidates,'curve':curve},indent=2))
