"""Exact finite affine/clip/quantization cases, plus illustrative binary64 sRGB."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product,combinations_with_replacement
from pathlib import Path
import hashlib,json,random,math
rng=random.Random(202701030221)
C=Counter()
def mix(x,w):return sum(a*b for a,b in zip(x,w))/sum(w)
def clamp(x,lo=Q(0),hi=Q(1)):return min(hi,max(lo,x))
def certificate(values,lo=Q(0),hi=Q(1)):
    return max(values)<=lo or (min(values)>=lo and max(values)<=hi) or min(values)>=hi
def branch(x,lo=0,hi=1):
    return 'low' if x<lo else 'high' if x>hi else 'mid'
def affine_rows(row,c):return sum(a*b for a,b in zip(row[:3],c))+row[3]
# Finite linear RGB values, exact arbitrary signed affine rows.
for _ in range(1800):
    n=rng.randrange(2,7)
    cols=[tuple(Q(rng.randrange(256),255) for _ in range(3)) for _ in range(n)]
    w=[rng.randrange(0,9) for _ in range(n)]
    if not any(w):w[0]=1
    blended=tuple(mix(ch,w) for ch in zip(*cols))
    for k in range(3):
        # Include negative matrix coefficients, offsets, gain variation.
        row=tuple(Q(rng.randrange(-4,9),4) for _ in range(4))
        raw=[affine_rows(row,c) for c in cols]
        raw_mix=affine_rows(row,blended)
        assert raw_mix==mix(raw,w);C['affine_rows']+=1
        direct=clamp(raw_mix);shared=mix([clamp(v) for v in raw],w)
        valid=certificate(raw)
        if valid:
            assert direct==shared;C['clip_certified']+=1
        else:
            C['clip_fallback']+=1
            if direct==shared:C['clip_conservative_reject']+=1
            else:C['clip_actual_disagreement']+=1
        # Zero-weight endpoints need not constrain the blend, optional.
        valid_active=certificate([v for v,a in zip(raw,w) if a>0])
        if valid_active:
            assert direct==shared
            if not valid:C['zero_weight_only_cert_recovery']+=1
        assert (shared if valid else direct)==direct
        C['policy_exact']+=1
# Exhaustive scalar clamp with two endpoints (including signed/extreme values)
# and positive weights 1..3, covers all 3 regimes and boundary equalities.
for a,b,wa,wb in product(range(-4,9),range(-4,9),range(1,4),range(1,4)):
    vs=(Q(a,4),Q(b,4));w=(wa,wb)
    x=clamp(mix(vs,w)); y=mix(tuple(map(clamp,vs)),w)
    if certificate(vs):assert x==y;C['exhaustive_scalar_cert']+=1
    else:C['exhaustive_scalar_fallback']+=1
# Quantize floor into bins of width 1/16. Certified one-bin blends preserve
# the floor index, not arbitrary interpolation of quantized colors.
def quant(x):return math.floor(16*x)
for _ in range(2200):
    n=rng.randrange(2,6);lo=rng.randrange(-10,17)
    values=[Q(lo*16+rng.randrange(16),256) for _ in range(n)]
    w=[rng.randrange(1,8) for _ in range(n)]
    assert all(quant(x)==lo for x in values)
    assert quant(mix(values,w))==lo;C['floor_same_bin']+=1
assert math.floor((Q(1,2)+Q(3,2))/2)==1
assert math.floor(Q(math.floor(Q(1,2))+math.floor(Q(3,2)),2))==0
# IEC-style formulas as used by upstream verify_color_spaces.py.
# Lower branch exact rational, upper branch nonaffine; binary64 illustrations
# do not certify exact nonlinear equality or perceptual differences.
def decode(v):return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
def encode(v):return 12.92*v if v<=.0031308 else 1.055*(v**(1/2.4))-.055
low_codes=[Q(i,255) for i in range(256) if Q(i,255)<=Q(809,20000)]
for a,b in combinations_with_replacement(low_codes,2):
    for w in (1,2,3):
        M=mix([a,b],[w,4-w]);d=lambda v:v*Q(25,323)
        assert d(M)==mix([d(a),d(b)],[w,4-w]);C['srgb_exact_lower_decode']+=1
# Lower encode branch tested with actual finite linear intensities on fine grid.
lower_linear=[Q(i,65535) for i in range(206) if Q(i,65535)<=Q(7827,2500000)]
for _ in range(1200):
    a,b=rng.choices(lower_linear,k=2);w=rng.randrange(1,8)
    e=lambda v:v*Q(323,25)
    assert e(mix([a,b],[w,8-w]))==mix([e(a),e(b)],[w,8-w]);C['srgb_exact_lower_encode']+=1
max_delta=0;witness=None
for a,b in combinations_with_replacement(range(256),2):
    for w in (1,2,3):
        u,v=a/255,b/255
        raw=decode((w*u+(4-w)*v)/4)
        blend=(w*decode(u)+(4-w)*decode(v))/4
        delta=abs(raw-blend);max_delta=max(max_delta,delta)
        C['srgb_numeric_pairs']+=1
        if u>.04045 and v>.04045 and a!=b:
            C['srgb_upper_distinct_pairs']+=1
            if delta>1e-12:C['srgb_upper_noncommute_numeric']+=1
        if a==64 and b==192 and w==2:witness={'codes':[a,b],'decode_after_mix':raw,'mix_after_decode':blend,'abs_diff':delta}
rgb_black_white={'encoded_midpoint':.5,'decode_encoded_midpoint':decode(.5),'linear_midpoint':.5,'encode_linear_midpoint':encode(.5)}
# Alpha normalization can be nonlinear when alpha varies.
# Straight RGB colors red and green, alpha 1 and 0.
assert mix([1,0],[1,1])==Q(1,2)  # naive straight red
assert Q(1,2)/Q(1,2)==1           # premult red / blended alpha
res={'seed':202701030221,'counts':dict(C),'max_decode_commutation_diff_binary64':max_delta,'upper_branch_witness':witness,'black_white':rgb_black_white,'witnesses':{'clip_crossing':'[-2,+2], weights 1/2 each, clamp after mix=0; clip endpoints then mix=1','crossing_accidental_equal':'[-1,3], clip [0,2], both yield 1','signed_extrapolation':'weights -1,2 and endpoints 255,0 produce -255 (postclip 0) even same middle regime','quantization_order':'floor endpoints (1/2,3/2) then floor mean 0; floor original mean 1','alpha':'varying alpha straight-vs-premult normalization can differ even for fixed RGB matrix'},'lean_sha256':hashlib.sha256(Path('AffineCell.lean').read_bytes()).hexdigest()}
Path('results.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
