from itertools import product
from collections import Counter
import json
# A finitely labeled test with integer real/imag components. Decode to a
# three-coordinate color-code tuple (not a colorimetric measurement).
Z=list(product((-2,-1,0,1,2),repeat=2))
def complex_decode(z):
    return (int(z.real)+2,int(z.imag)+2,int(z.real*z.real+z.imag*z.imag))
def pair_decode(p):
    r,i=p
    return (r+2,i+2,r*r+i*i)
C=[complex_decode(complex(*z)) for z in Z]
R=[pair_decode(z) for z in Z]
assert C==R and Counter(C)==Counter(R)
# A noninjective decoder: equal magnitudes coarsen phase distinctions.
mag=lambda z:z[0]*z[0]+z[1]*z[1]
assert len(set(map(mag,Z)))<len(Z)
# Three bounded sRGB code components can be embedded as three real complex values.
for color in product((0,1,128,255),repeat=3):
    assert tuple(int(complex(x,0).real) for x in color)==color
print(json.dumps({'complex_pair_labels':len(Z),'display_law_equal':True,
                  'magnitude_response_classes':len(set(map(mag,Z))),
                  'real_color_embedding_cases':64,'same_declared_geometry_assumed':True},indent=2))
