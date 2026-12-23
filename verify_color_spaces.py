import json
from math import dist
from colorsys import hsv_to_rgb
from itertools import product

def linear(v): return v / 12.92 if v <= .04045 else ((v+.055)/1.055)**2.4
# For an ideal neutral gray, OKLab a=b=0 and L=linear(gray)**(1/3).
# This follows from neutral LMS and the published OKLab transform.
maps={
    "sRGB":lambda n:(n/255,)*3,
    "linear-sRGB":lambda n:(linear(n/255),)*3,
    "OKLab":lambda n:(linear(n/255)**(1/3),0.,0.)
}
# One shared binary factor, same displayed gray-code changes everywhere.
pos=[0,2,7,13]
gray=[(16,32),(16,32),(192,208),(192,208)]
res={}
for name,f in maps.items():
    responses=[dist(f(a),f(b)) for a,b in gray]
    tau=.8*max(responses)
    support=[p for p,v in zip(pos,responses) if v>tau]
    cost=max(support)-min(support) if support else 0
    # Freeze omitted sites at label 0; retain label 1 only on selected sites.
    error=max((v for p,v in zip(pos,responses) if p not in support),default=0.)
    assert error <= tau
    # Full response-width curve; no single cutoff required.
    levels=sorted({0.,*(v/max(responses) for v in responses)})
    area=0.; curve=[]
    for lo,hi in zip(levels,levels[1:]):
        active=[p for p,v in zip(pos,responses) if v/max(responses)>(lo+hi)/2]
        width=max(active)-min(active) if active else 0
        area+=(hi-lo)*width
        curve.append({"from":lo,"to":hi,"width_m":width})
    assert 0<=area<=13
    res[name]={"normalized_width_integral":area,"profile":curve,"responses":responses,"threshold":tau,"support_positions_m":support,
               "declared_cost":13,"approximate_cost":cost,"max_omitted_error":error}
assert [res[x]["support_positions_m"] for x in maps]==[[0,2,7,13],[7,13],[0,2]]
# HSV hue is periodic; hue is powerless on the neutral axis.
def hue_distance(a,b):
    v=abs((a-b)%360)
    return min(v,360-v)
assert hue_distance(359,1)==2
assert hsv_to_rgb(0,0,.5)==hsv_to_rgb(.5,0,.5)
# Exact equality is unchanged for invertible transforms, but quantizing can merge.
assert round(100/255*15)==round(101/255*15)
# Metric tolerance relation not transitive.
assert abs(0-1)<=1 and abs(1-2)<=1 and abs(0-2)>1
print(json.dumps({"same_display_changes":gray,"positions_m":pos,
                  "relative_threshold":.8,"by_color_space":res,
                  "hue_wrap_deg":hue_distance(359,1),
                  "neutral_hue_different_but_display_equal":True,
                  "quantization_can_merge":True,
                  "threshold_equivalence_counterexample":[0,1,2]},indent=2))
