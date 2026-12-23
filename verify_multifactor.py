"""Small two-factor witness: geometric objective changes a feasible choice.
Uses exact integer L1 errors and distances. Not empirical image evidence.
"""
from itertools import product
import json

states=list(product((0,1),repeat=2))
def scene(a,b): return ((2*a,0),(a,b),(0,2*b))
def l1(p,q):return sum(abs(a-b) for a,b in zip(p,q))
# Each factor is active at its outer endpoint and optionally middle.
# State reduction to a single label at an outer endpoint must fail.
def plans(positions):
    out=[]
    for outer_a, keep_a, keep_b, outer_b in product((False,True),repeat=4):
        for fa0,fix_a,fix_b,fb2 in states_for_fixed():
            rendered=[((2*(a if outer_a else fa0),0),
                       (a if keep_a else fix_a,b if keep_b else fix_b),
                       (0,2*(b if outer_b else fb2))) for a,b in states]
            errors=[[l1(p,q) for p,q in zip(scene(a,b),row)] for (a,b),row in zip(states,rendered)]
            if max(max(row) for row in errors)>1:continue
            assert outer_a and outer_b, "outer endpoints must retain their label"
            assert keep_a or keep_b, "freezing both middle inputs violates bound"
            cost=(positions[1]-positions[0])*int(outer_a and keep_a)+(positions[2]-positions[1])*int(keep_b and outer_b)
            out.append({'keep_a':keep_a,'keep_b':keep_b,'fix_a':fix_a,'fix_b':fix_b,
                        'cost':cost,'max_color_error':max(max(row) for row in errors),
                        'mean_middle_error':sum(row[1] for row in errors)/len(errors)})
    return out
def states_for_fixed(): return product((0,1),repeat=4)
results=[]
for p in [(0,1,11),(0,10,11)]:
    feasible=plans(p)
    best=min(feasible,key=lambda r:(r['cost'],r['mean_middle_error'],r['fix_a'],r['fix_b']))
    assert best['cost']==1 and best['max_color_error']==1
    # At least two choices have equal color errors but different geometric prices.
    a=next(r for r in feasible if r['keep_a'] and not r['keep_b'])
    b=next(r for r in feasible if r['keep_b'] and not r['keep_a'])
    assert a['max_color_error']==b['max_color_error']==1 and a['mean_middle_error']==b['mean_middle_error']
    assert a['cost']!=b['cost']
    results.append({'positions':p,'keep_a_only':a,'keep_b_only':b,'best':best})
assert results[0]['best']['keep_a'] and not results[0]['best']['keep_b']
assert results[1]['best']['keep_b'] and not results[1]['best']['keep_a']
print(json.dumps({'cases':results,'plans_checked_per_layout':256,'no_both_frozen':True,'both_outer_fixed_invalid':True},indent=2))
