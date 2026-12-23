from itertools import product
import json
P=list(product(range(2),repeat=2))
rels=[{p for p,b in zip(P,bits) if b} for bits in product((0,1),repeat=4)]
def comp(r,s):return {(a,c) for a,b in r for x,c in s if b==x}
def proj(r):return {a for a,b in r}
n=0; failed_inter=0
for r,s,t in product(rels,repeat=3):
    assert comp(comp(r,s),t)==comp(r,comp(s,t))
    assert comp(r|s,t)==comp(r,t)|comp(s,t)
    assert comp(r,s|t)==comp(r,s)|comp(r,t)
    assert comp(r&s,t)<=comp(r,t)&comp(s,t)
    failed_inter+=comp(r&s,t)!=comp(r,t)&comp(s,t)
    n+=1
ident={(0,0),(1,1)}
assert all(comp(r,ident)==r==comp(ident,r) for r in rels)
R={(0,0)};S={(0,1)};T={(0,0),(1,0)}
assert comp(R&S,T)==set() and comp(R,T)&comp(S,T)=={(0,0)}
assert proj(R&S)==set() and proj(R)&proj(S)=={0}
A={(0,1)};B={(1,0)}
assert comp(A,B)=={(0,0)} and comp(B,A)=={(1,1)}
one=({(0,0)},{(0,0)})
two=({(0,0),(0,1)},{(0,0),(1,0)})
count_paths=lambda r,s:sum(b==x for a,b in r for x,c in s if a==0 and c==0)
assert comp(*one)==comp(*two)=={(0,0)}
assert count_paths(*one)==1 and count_paths(*two)==2
print(json.dumps({'triples':n,'intersection_distribution_strict_counterexamples':failed_inter,
                  'composition_not_commutative':True,'projection_intersection_counterexample':True,
                  'witness_counts_example':{'A_to_C_same_compatibility':True,'one_intermediate_paths':count_paths(*one),'two_intermediate_paths':count_paths(*two)}},indent=2))
