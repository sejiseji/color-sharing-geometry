"""Sampled directional mean-width checks for the draft. Standard library only."""
from itertools import product
from math import pi, sqrt, cos, sin, log2
import json

def width3(points, n=32768):
    # deterministic Fibonacci sphere. Numeric approximation, not geometry proof.
    points = list(points)
    if not points: raise ValueError("nonempty support required")
    if len(points)==1: return 0.0
    origin=points[0]
    points=[tuple(x-y for x,y in zip(p,origin)) for p in points]
    step=pi*(3-sqrt(5))
    total=0.0
    for i in range(n):
        z=1-2*(i+.5)/n
        r=sqrt(max(0.,1-z*z))
        u=(r*cos(i*step),r*sin(i*step),z)
        projs=[sum(a*b for a,b in zip(p,u)) for p in points]
        total += max(projs)-min(projs)
    return 2*total/n

def project(points): return [(x,y,0) for x,y,z in points]
def rotate(points):
    a=.71; b=.39
    out=[]
    for x,y,z in points:
        x,y=x*cos(a)-y*sin(a),x*sin(a)+y*cos(a)
        y,z=y*cos(b)-z*sin(b),y*sin(b)+z*cos(b)
        out.append((x+10,y-7,z+2))
    return out

box=list(product((0,2),(0,3),(0,4)))
rect=list(product((0,2),(0,3),(0,)))
half=list(product((0,1),(0,3),(0,4)))
segment=[(0,0,0),(0,0,4)]
cases={"vertical_pair":(segment,4,0),"flat_rectangle":(rect,5,5),"box":(box,9,5),"box_plus_interior":(box+[(1,1.5,2)],9,5)}
results={}
for name,(p,exact,flat) in cases.items():
    w=width3(p); wp=width3(project(p))
    assert abs(w-exact)<.003 and abs(wp-flat)<.003
    assert wp<=w+.003
    results[name]={"exact_W":exact,"sampled_W":w,"exact_projected_W":flat,"sampled_projected_W":wp,"G_q4":exact*2,"projected_G_q4":flat*2}
rot=width3(rotate(box))
assert abs(rot-9)<.003
assert abs(width3(box+[(1,1.5,2)])-width3(box))<1e-12
split=2*width3(half)*log2(4)
assert abs(split-32)<.01
results["rotated_box"]={"sampled_W":rot,"exact_W":9}
results["split_box"]={"sampled_G":split,"exact_G":32,"whole_box_G":18}
print(json.dumps(results,indent=2))
