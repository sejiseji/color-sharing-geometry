import cmath, math, json
from itertools import product
R=1.0;B=2.0
def nearest_phase_index(k,q,N):
    lo,rem=divmod(q*k,N)
    hi=(lo+1)%q
    return lo if 2*rem<N else hi if 2*rem>N else min(lo,hi)
out=[]
for q in (4,8,16,32,64):
    # q equally spaced phase states, nearest deterministic representative
    palette=[cmath.exp(2j*math.pi*k/q) for k in range(q)]
    delta=2*R*math.sin(math.pi/(2*q))
    # compare |z+1|^2/4 to quantized representation
    m=0.; ie=0.
    for k in range(4096):
        z=cmath.exp(2j*math.pi*k/4096)
        y=palette[nearest_phase_index(k,q,4096)]
        err=abs(z-y)
        intensity_error=abs(abs(z+1)**2-abs(y+1)**2)/(B*B)
        assert err<=delta+1e-12
        assert intensity_error<=2*delta/B+1e-12
        assert intensity_error<=2*delta/(B*B)+1e-12
        m=max(m,err);ie=max(ie,intensity_error)
    out.append({'q':q,'state_bits':math.log2(q),'amplitude_bound':delta,
                'observed_amplitude_max':m,'display_bound':2*delta/B,'observed_display_max':ie,'fixed_radius_reference_bound':2*delta/(B*B)})
# A 3-level amplitude alphabet including zero times four phase codes.
labels=[r*cmath.exp(2j*math.pi*k/4) if r else 0j for r,k in product((0,.5,1),range(4))]
assert len(labels)==12 and len(set(labels))==9
extra=0
for q in range(1,33):
    N=257
    for R in (0,.5,1,2):
        B=R+1; delta=2*R*math.sin(math.pi/(2*q))
        for k in range(N):
            z=R*cmath.exp(2j*math.pi*k/N)
            w=R*cmath.exp(2j*math.pi*nearest_phase_index(k,q,N)/q)
            assert abs(z-w)<=delta+1e-12
            error=abs(abs(z+1)**2-abs(w+1)**2)/(B*B)
            assert error<=2*delta/B+1e-12 and error<=2*delta/(B*B)+1e-12
            extra+=1
print(json.dumps({'samples_per_q':4096,'extra_tests':extra,'bounds':out,'radius_phase_codes':12,'distinct_complex_values':9},indent=2))
