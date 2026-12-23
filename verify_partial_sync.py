from itertools import product
from collections import Counter
from fractions import Fraction
import json
from math import log2
def components(rows):
    edges=set(rows); rem=set(('A',a) for a,b in rows)|set(('B',b) for a,b in rows)
    out=[]
    while rem:
        group={min(rem)}
        while True:
            new=group|{('B',b) for a,b in edges if ('A',a) in group}|{('A',a) for a,b in edges if ('B',b) in group}
            if new==group:break
            group=new
        rem-=group
        out.append(group)
    return out

def assess(rows):
    out=[]; joint=Counter(rows); q=len(rows)
    for comp in components(rows):
        aa=sorted(v for side,v in comp if side=='A')
        bb=sorted(v for side,v in comp if side=='B')
        pairs=[(a,b) for a,b in rows if a in aa and b in bb]
        n=len(pairs); ma=Counter(a for a,b in pairs); mb=Counter(b for a,b in pairs)
        conditional_independent=all(joint[a,b]*n==ma[a]*mb[b] for a,b in product(aa,bb))
        out.append({'left':aa,'right':bb,'weight':str(Fraction(n,q)),
                    'conditional_independent':conditional_independent,
                    'rectangular_support':all(joint[a,b]>0 for a,b in product(aa,bb))})
    return {'components':out,'exact_common_private_law':all(c['conditional_independent'] for c in out)}
rows=[((k,u),(k,v)) for k,u,v in product((0,1),repeat=3)]
partial=assess(rows)
assert len(partial['components'])==2 and partial['exact_common_private_law']
triangular=assess([(0,0),(0,1),(1,1)])
assert len(triangular['components'])==1 and not triangular['exact_common_private_law']
weighted=assess([(0,0),(0,0),(0,1),(1,0),(1,1),(2,2)])
assert len(weighted['components'])==2 and not weighted['exact_common_private_law']
counts=Counter()
for q in range(1,6):
    for rs in product(list(product((0,1),repeat=2)),repeat=q):
        x=assess(rs); counts['tables']+=1
        counts['exact']+=x['exact_common_private_law']
        counts['connected_dependent']+=len(x['components'])==1 and not x['exact_common_private_law']
        assert all(not c['conditional_independent'] or c['rectangular_support'] for c in x['components'])
print(json.dumps({'partial':partial,'triangle':triangular,'weighted_dependent':weighted,
                  'exhaustive':dict(counts),'balanced_cost':{'original_8_states':10*log2(len(rows)),
                   'shared_plus_private':10*log2(2)+2*log2(2)+2*log2(2),
                   'independent_4x4_invalid':2*log2(4)+2*log2(4),
                   'original_patterns':len(set(rows)),'partial_patterns':len(set(rows)),
                   'independent_patterns':len(set(a for a,b in rows))*len(set(b for a,b in rows))}},indent=2))
