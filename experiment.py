"""Reproducible ATG-inspired finite-state color representation experiment.
Python stdlib only. This is not an empirical human color-perception model.
"""
from itertools import product
from collections import Counter
from math import log2, log, hypot, sqrt, gcd
from pathlib import Path
import json

OUT=Path(__file__).parent/'results'
OUT.mkdir(exist_ok=True)
# Three equilateral vertices. Fourth lies strictly inside their convex hull.
A=[(0.,0.),(1.,0.),(.5,sqrt(3)/2)]
I=(.5,sqrt(3)/6)

def hull(points):
    p=sorted(set(points))
    if len(p)<2:return p
    def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];hi=[]
    for x in p:
        while len(lo)>=2 and cross(lo[-2],lo[-1],x)<=0:lo.pop()
        lo.append(x)
    for x in reversed(p):
        while len(hi)>=2 and cross(hi[-2],hi[-1],x)<=0:hi.pop()
        hi.append(x)
    return lo[:-1]+hi[:-1]

def width(points):
    p=hull(points)
    return sum(hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(p,p[1:]+p[:1]))/2

def cost(points,q):return width(points)*log2(q)
palettes=[
    ['#328c89','#45a09d','#67b8ad','#9bcdb9'], # water
    ['#84775e','#96856b','#aa997d','#c0ad8e'], # wet sand
    ['#598783','#719c91','#93b3a2','#b6c9b3'], # seaweed
]
# local lookup tables, injective for all four labels.
def srgb_to_oklab(h):
    vals=[int(h[n:n+2],16)/255 for n in (1,3,5)]
    r,g,b=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals]
    l=(.4122214708*r+.5363325363*g+.0514459929*b)**(1/3)
    m=(.2119034982*r+.6806995451*g+.1073969566*b)**(1/3)
    s=(.0883024619*r+.2817188376*g+.6299787005*b)**(1/3)
    return (.2104542553*l+.7936177850*m-.0040720468*s,
            1.9779984951*l-2.4285922050*m+.4505937099*s,
            .0259040371*l+.7827717662*m-.8086757660*s)
def delta(a,b):return sqrt(sum((x-y)**2 for x,y in zip(srgb_to_oklab(a),srgb_to_oklab(b))))
# Compare identical number of samples, identical marginals and identical selected snapshot.
shared=[(j,j,j) for j in range(4) for _ in range(16)]
independent=list(product(range(4),repeat=3))
def mi(rows,i,j):
    n=len(rows); a=Counter(r[i] for r in rows);b=Counter(r[j] for r in rows)
    c=Counter((r[i],r[j]) for r in rows)
    return sum(k/n*log2(k*n/(a[x]*b[y])) for (x,y),k in c.items())
def palette_hist(rows):return [dict(Counter(palettes[i][r[i]] for r in rows)) for i in range(3)]
def sv(A):
    a,b=A[0];c,d=A[1];g=gcd(gcd(abs(a),abs(b)),gcd(abs(c),abs(d)))
    det=abs(a*d-b*c)
    assert g and det, "full-rank 2x2 only"
    return g,det//g
def val(d,p):
    k=0
    while d%p==0:
        d//=p;k+=1
    return k
def apply(A,z,m):return tuple(sum(a*b for a,b in zip(row,z))%m for row in A)
def matrix_check(A):
    d=sv(A);cases=[]
    for p in (2,3,5):
        for k in (1,2,3):
            m=p**k
            # exhaustive p^k<=125 -> at most 15625 inputs
            image={apply(A,z,m) for z in product(range(m),repeat=2)}
            collisions=p**sum(min(k,val(di,p)) for di in d)
            assert len(image)*collisions==m*m
            cases.append(dict(p=p,k=k,modulus=m,distinct=len(image),kernel=collisions))
    loss={str(p):log(2/sum(p**(-val(di,p)) for di in d)) for p in (2,3,5)}
    norm_log=log(sqrt(sum(x*x for row in A for x in row)))
    assert sum(loss.values()) <= norm_log+1e-12
    return dict(A=A,smith=d,loss_natural_log=loss,loss_sum=sum(loss.values()),log_frobenius=norm_log,cases=cases)
perms=[[[1,1],[0,1]],[[4,0],[0,6]]]
costs=dict(shared=cost(A,4),same_label_inside=cost(A+[I],4),independent=sum(cost([x],4) for x in A),two_edges=cost(A[:2],4)+cost(A[1:],4))
assert abs(costs['shared']-3)<1e-10
assert abs(costs['same_label_inside']-3)<1e-10
assert costs['independent']==0
assert palette_hist(shared)==palette_hist(independent)
assert shared[0]==independent[0]
assert abs(mi(shared,0,1)-2)<1e-10 and abs(mi(independent,0,1))<1e-10
# A conventional common latent-state LUT is the exact visual negative control.
common_lut=[tuple(palettes[i][j] for i in range(3)) for j in range(4)]
atg_lut=[tuple(palettes[i][j] for i in range(3)) for j in range(4)]
# Construction identity, not an independent implementation comparison.
assert common_lut==atg_lut
result=dict(cost_distance_bits=costs,identical_histograms=True,identical_first_snapshot=True,
    pairs_mutual_information_bits={'shared':[mi(shared,i,j) for i,j in ((0,1),(1,2),(2,0))],
                                'independent':[mi(independent,i,j) for i,j in ((0,1),(1,2),(2,0))]},
    pairwise_material_oklab_distances=[[delta(palettes[i][j],palettes[i][j+1]) for j in range(3)] for i in range(3)],
    conventional_shared_lut_pixel_identical=True,matrices=[matrix_check(M) for M in perms],palettes=palettes)
(OUT/'experiment.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
# interactive-free, standalone evidence board: every swatch directly from palettes
def bar(cols):
    return ''.join(f'<span style="background:{c};width:76px;height:32px;display:inline-block" title="{c}"></span>' for c in cols)
s='<meta charset=utf-8><title>ATG 色共有実験</title><style>body{font:16px system-ui;background:#192222;color:#e8eeee;padding:28px;max-width:850px;margin:auto}section{background:#283737;border-radius:10px;padding:16px;margin:16px 0}code{color:#a4e3d5}small{color:#c4cece}</style><h1>ATG 色共有実験: v0.1</h1><p>同じ見た目でも、情報共有構造は異なりうる。三材質・4状態。実測は有限状態の数学例であり、実風景の画質評価ではない。</p>'
s+='<section><h2>同じ瞬間、別の生成構造</h2><p>共有型: '+bar([p[0] for p in palettes])+'</p><p>独立型: '+bar([p[0] for p in palettes])+'</p><small>水・濡れた砂・海藻。全サンプルで各材質の色ヒストグラムも同じ。</small></section>'
s+='<section><h2>時間／状態をまたぐと差が現れる</h2><p>共有型（4状態）</p>'+''.join('<div>'+bar([p[j] for p in palettes])+'</div>' for j in range(4))+'<p>独立型の一部（全64組を列挙）</p>'+''.join('<div>'+bar([palettes[i][j] for i,j in enumerate(row)])+'</div>' for row in independent[:4])+'<p>ペア相互情報量: 共有型 2 bit / 独立型 0 bit。<br>ただし普通の共有LUTとのピクセル差はゼロ。</p></section>'
s+='<section><h2>幾何コスト</h2><p>正三角形の各頂点で4状態を共有: 3 距離×bit。内点を追加: 3。独立: 0。2辺に2bitずつ載せる素朴な構成: 4。</p><svg viewBox="0 0 360 180" width="100%" style="max-width:360px"><polygon points="75,145 285,145 180,25" fill="none" stroke="#91c9c0" stroke-width="3"/><circle cx="75" cy="145" r="8" fill="#328c89"/><circle cx="285" cy="145" r="8" fill="#84775e"/><circle cx="180" cy="25" r="8" fill="#598783"/><circle cx="180" cy="104" r="6" fill="#eee"/><text x="195" y="105" fill="white">内点</text></svg></section>'
s+='<section><h2>算術層: 整数コードが潰れる例</h2><p>可逆行列 [[1,1],[0,1]] → mod 4: 16/16 distinct keys<br>非可逆行列 [[4,0],[0,6]] → mod 4: 2/16 distinct keys</p><p>色の知覚ではなく、共有状態の有限リング符号化の損失。Smith因子の予測と全入力列挙が一致。</p></section>'
(OUT/'demo.html').write_text(s)
print(json.dumps(result,ensure_ascii=False,indent=2))
