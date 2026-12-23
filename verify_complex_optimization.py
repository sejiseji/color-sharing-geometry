from itertools import product
from math import log2
import json
phases=[(1,0),(0,1)]
states=list(product(range(2),repeat=2))
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def I(a,b):s=add(a,b);return s[0]**2+s[1]**2
ref=(1,0)
def single(z):return 2*(I(z,ref)-2)
def middle(a,b):return(single(a),single(b),I(a,b)-2)
def end(z):return(single(z),)*3
def scene(a,b):return(end(phases[a]),middle(phases[a],phases[b]),end(phases[b]))
def err(a,b):return sum(abs(x-y) for x,y in zip(a,b))
def run(p,bound=6):
    feasible=[]; rejected=0
    for flags in product((0,1),repeat=4):
        for fixed in product((0,1),repeat=4):
            a0,ac,bc,b2=flags
            errors=[]
            for a,b in states:
                src=scene(a,b); alt=(end(phases[a if a0 else fixed[0]]),
                 middle(phases[a if ac else fixed[1]],phases[b if bc else fixed[2]]),
                 end(phases[b if b2 else fixed[3]]))
                errors.append([err(x,y) for x,y in zip(src,alt)])
            if max(map(max,errors))>bound:rejected+=1;continue
            cost=(p[1]-p[0])*int(a0 and ac)+(p[2]-p[1])*int(bc and b2)
            feasible.append({'flags':flags,'fixed':fixed,'cost':cost,'max_error_numerator':max(map(max,errors)),
                             'mean_middle_error_numerator':sum(row[1] for row in errors)/len(errors)})
    best=min(feasible,key=lambda r:(r['cost'],r['mean_middle_error_numerator'],r['fixed']))
    assert all(r['flags'][0] and r['flags'][3] for r in feasible)
    assert all(r['flags'][1] or r['flags'][2] for r in feasible)
    meaningful={tuple(None if flag else val for flag,val in zip(r['flags'],r['fixed'])) for r in feasible}
    assert len(meaningful)==5
    return {'positions':p,'feasible_plans_including_duplicate_flag_values':len(feasible),'rejected_including_duplicates':rejected,
            'distinct_plans':81,'distinct_feasible':len(meaningful),'distinct_rejected':81-len(meaningful),'best':best,
            'left_only':next(r for r in feasible if r['flags']==(1,1,0,1)),
            'right_only':next(r for r in feasible if r['flags']==(1,0,1,1))}
rows=[run((0,1,11)),run((0,10,11))]
assert all(r['best']['cost']==1 for r in rows)
assert rows[0]['best']['flags'][1:3]==(1,0)
assert rows[1]['best']['flags'][1:3]==(0,1)
assert all(r['left_only']['max_error_numerator']==r['right_only']['max_error_numerator']==6 for r in rows)
assert all(r['left_only']['mean_middle_error_numerator']==r['right_only']['mean_middle_error_numerator'] for r in rows)
print(json.dumps({'phase_alphabet':phases,'colour_code_denominator':4,'bound_numerator':6,'layouts':rows},indent=2))
