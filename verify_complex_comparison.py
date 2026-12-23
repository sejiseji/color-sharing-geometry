"""Matched complex and real-pair models: code generation equivalence, not color quality."""
import cmath, math, json
from itertools import product
q=16
states=list(product(range(q),repeat=2))
positions=[(x,y) for y in range(4) for x in range(6)]
# Fixed position-dependent phase-reference / local weights, same in both paths.
A=[cmath.exp(2j*math.pi*k/q) for k in range(q)]
R=[(z.real,z.imag) for z in A]
weights=[(A[(x+2*y)%q],A[(2*x+y+3)%q]) for x,y in positions]
refs=[A[(3*x+y)%q]/2 for x,y in positions]
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def complex_path():
    return [tuple(abs(A[u]*w[0]+A[v]*w[1]+r)**2/6.25 for w,r in zip(weights,refs)) for u,v in states]
wr=[((a.real,a.imag),(b.real,b.imag)) for a,b in weights]
rr=[(z.real,z.imag) for z in refs]
def real_path():
    out=[]
    for u,v in states:
        row=[]
        for w,r in zip(wr,rr):
            a=mul(R[u],w[0]);b=mul(R[v],w[1])
            real=a[0]+b[0]+r[0];imag=a[1]+b[1]+r[1]
            row.append((real**2+imag**2)/6.25)
        out.append(tuple(row))
    return out
C=complex_path();P=real_path()
max_diff=max(abs(c-p) for a,b in zip(C,P) for c,p in zip(a,b))
assert max_diff<1e-12 and all(-1e-12<=v<=1+1e-12 for row in C for v in row)
# Third, independently expanded trigonometric expression.
def expanded(u,v,x,y):
    omega=2*math.pi/q
    alpha=(u+x+2*y)*omega
    beta=(v+2*x+y+3)*omega
    gamma=(3*x+y)*omega
    return (2.25+2*math.cos(alpha-beta)+math.cos(alpha-gamma)+math.cos(beta-gamma))/6.25
T=[tuple(expanded(u,v,x,y) for x,y in positions) for u,v in states]
trig_diff=max(abs(t-c) for a,b in zip(T,C) for t,c in zip(a,b))
assert len(C)==len(P)==len(T)==q*q and all(len(r)==len(positions) for r in C+P+T)
assert trig_diff<1e-12
# Weaker magnitude-only sum of individual contribution powers.
base=[tuple((abs(A[u]*w[0])**2+abs(A[v]*w[1])**2+abs(r)**2)/6.25
            for w,r in zip(weights,refs)) for u,v in states]
diam=[max(r[x] for r in C)-min(r[x] for r in C) for x in range(len(positions))]
base_spread=max(max(r[x] for r in base)-min(r[x] for r in base) for x in range(len(positions)))
assert base_spread<1e-12 and all(v>0.5 for v in diam)
base_max=max(abs(c-p) for a,b in zip(C,base) for c,p in zip(a,b))
factor_support=[]; effective_min=[]
for e in (0,1):
    per_site=[]
    for x in range(len(positions)):
        delta=0.
        for t in range(q):
            vals=[C[a*q+t if e==0 else t*q+a][x] for a in range(q)]
            delta=max(delta,max(vals)-min(vals))
        per_site.append(delta)
    factor_support.append([positions[i] for i,v in enumerate(per_site) if v>1e-12])
    effective_min.append(min(per_site))
assert all(len(s)==24 for s in factor_support)
# These supports include every point of the rectangular chart; half-perimeter is a+b.
widths=[max(p[0] for p in s)-min(p[0] for p in s)+max(p[1] for p in s)-min(p[1] for p in s) for s in factor_support]
out={'q_per_factor':q,'joint_label_combinations':len(states),'sites':len(positions),
     'display_samples':len(states)*len(positions),'maximum_complex_vs_pair_abs_difference':max_diff,
     'independent_trigonometric_max_difference':trig_diff,
     'phase_sensitive_sites':sum(v>0 for v in diam),'min_site_diameter':min(diam),
     'constant_magnitude_baseline':base[0][0],'baseline_max_error':base_max,'baseline_state_spread':base_spread,
     'any_constant_decoder_worst_error_at_least':min(diam)/2,
     'effective_support_sizes':[len(s) for s in factor_support],'minimum_factor_response_diameters':effective_min,
     'declared_widths':widths,'declared_cost_both_models':sum(w*math.log2(q) for w in widths),
     'empirical_beauty_tested':False}
print(json.dumps(out,indent=2))
