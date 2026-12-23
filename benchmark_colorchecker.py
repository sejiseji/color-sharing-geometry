"""Measured reflectances, simulated illumination, finite codebook comparison.

No source spectra are redistributed. Run with --download or point --sources
at the three pinned upstream source files. Parse literal dictionaries only;
never execute the downloaded Python.
"""
import argparse, ast, hashlib, json, pathlib, urllib.request, statistics, random, math
from itertools import combinations
from sharing_optimizer import distances,solve,best_cover,fixed_choices,width
REV="0c6f868c4b5c5ae861f868ba8015be3abf0f92f0"
SOURCES={
 "checker.py":("colour/characterisation/datasets/colour_checkers/sds.py","fca45b3c8c3644f361755b56bce1358c4f61737c6a2073603535acdc3233d80d"),
 "illuminants.py":("colour/colorimetry/datasets/illuminants/sds.py","19a49285551b64ea7aabec36880423a0aae7bca65e0fbd9d43a4ae041d8d48ad"),
 "cmfs.py":("colour/colorimetry/datasets/cmfs.py","a53076b9e6be4843443067986c925898d40a3c32c4eef9cb32ff08ca42e6493d")}
def source_bytes(path,name,download):
    relative,sha=SOURCES[name]; p=path/name
    if download and not p.exists():
        path.mkdir(parents=True,exist_ok=True)
        url=f"https://raw.githubusercontent.com/colour-science/colour/{REV}/{relative}"
        with urllib.request.urlopen(url,timeout=30) as response:
            downloaded=response.read()
        if hashlib.sha256(downloaded).hexdigest()!=sha:
            raise ValueError("downloaded upstream hash mismatch")
        p.write_bytes(downloaded)
    data=p.read_bytes()
    if hashlib.sha256(data).hexdigest()!=sha:
        raise ValueError("upstream hash mismatch")
    return data
def literal(data,name):
    for node in ast.parse(data).body:
        targets=[node.target] if isinstance(node,ast.AnnAssign) else node.targets if isinstance(node,ast.Assign) else []
        if any(isinstance(t,ast.Name) and t.id==name for t in targets):
            return ast.literal_eval(node.value)
    raise KeyError(name)
def xyz(r,spd,cmf,w):
    k=sum(spd[n]*cmf[n][1] for n in w)
    return tuple(sum(r[n]*spd[n]*cmf[n][i] for n in w)/k for i in range(3))
def lab(x,white):
    d=6/29
    def f(t):return t**(1/3) if t>d**3 else t/(3*d*d)+4/29
    a,b,c=(f(p/q) for p,q in zip(x,white))
    return (116*b-16,500*(a-b),200*(b-c))
def make_table(refl,spds,cmf,lights,step=10):
    w=list(range(380,731,step))
    assert all(n in t for t in [cmf,*(spds[l] for l in lights),spds['D65']] for n in w)
    def sample(r,n):
        if n in r:return r[n]
        lo=max(k for k in r if k<n); hi=min(k for k in r if k>n)
        return r[lo]+(r[hi]-r[lo])*(n-lo)/(hi-lo)
    refl={key:{n:sample(r,n) for n in w} for key,r in refl.items()}
    white=xyz({n:1 for n in w},spds['D65'],cmf,w)
    assert abs(white[1]-1)<1e-12 and max(abs(v) for v in lab(white,white)[1:])<1e-12
    return [[lab(xyz(r,spds[l],cmf,w),white) for r in refl.values()] for l in lights]
def measure(D,plan):
    sites=set(plan['sites']); q=len(D[0])
    es=[D[x][a][plan['mapping'][a] if x in sites else plan['fixed'][x]] for x in range(len(D)) for a in range(q)]
    return {'max':max(es),'mean':statistics.mean(es),'rmse':math.sqrt(statistics.mean(e*e for e in es))}
def conventional_prepass(D,eps):
    # Independent implementation: no coordinate access, no geometry or optimizer helpers.
    q=len(D[0]); n=len(D)
    fixed=[min(range(q),key=lambda b:(max(D[x][a][b] for a in range(q)),b)) for x in range(n)]
    sites=[x for x in range(n) if any(D[x][a][fixed[x]]>eps for a in range(q))]
    for k in range(1,q+1):
        for Q in combinations(range(q),k):
            mapping=[min(Q,key=lambda b:(max((D[x][a][b] for x in sites),default=0.),b)) for a in range(q)]
            if all(D[x][a][mapping[a]]<=eps for a in range(q) for x in sites):
                return {'sites':sites,'centers':list(Q),'mapping':mapping,'fixed':fixed}
    raise AssertionError("no codebook")
def summarize(D,plan,eps):
    return {'sites':len(plan['sites']),'site_indices':plan['sites'],'centers':len(plan['centers']),
            'center_indices':plan['centers'],'cost':plan['cost'],'color_table_entries':len(plan['sites'])*len(plan['centers'])+len(D)-len(plan['sites']), 'error':measure(D,plan),
            'search_sets':plan['candidate_center_sets_checked'],'contract_pass':plan['max_error']<=eps}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--sources',type=pathlib.Path,required=True);p.add_argument('--download',action='store_true')
    p.add_argument('--step',type=int,choices=(5,10),default=10)
    args=p.parse_args()
    checker=source_bytes(args.sources,'checker.py',args.download)
    b=literal(checker,'DATA_BABELCOLOR_AVERAGE'); o=literal(checker,'DATA_COLORCHECKER_N_OHTA')
    assert set(b)==set(o) and len(b)==24
    o={k:o[k] for k in b}
    spds=literal(source_bytes(args.sources,'illuminants.py',args.download),'DATA_ILLUMINANTS_CIE')
    cmf=literal(source_bytes(args.sources,'cmfs.py',args.download),'DATA_CMFS_STANDARD_OBSERVER')['CIE 1931 2 Degree Standard Observer']
    # Coordinates in units of one chart patch spacing, not calibrated real-world metres.
    points=[(i%6,i//6) for i in range(24)]
    shuffled=points.copy();random.Random(41).shuffle(shuffled)
    datasets={}
    for name,lights in [('daylight',['D50','D55','D60','D65','D75']),
                        ('mixed',['A','D50','D55','D60','D65','D75','E','FL2','FL7','FL11'])]:
        tables={k:make_table(ref,spds,cmf,lights,args.step) for k,ref in [('BabelColor',b),('Ohta',o)]}
        D={k:distances(t) for k,t in tables.items()}
        rows=[]
        for train,test in [('BabelColor','Ohta'),('Ohta','BabelColor')]:
            for eps in (0,1,2,3,5,8,12,20,30):
                A=solve(D[train],points,eps)
                B=solve(D[train],points,eps,keep_all=True)
                # Conventional mandatory-site prepass + minimum representative cover,
                # with no geometric objective: independently compute the same plan.
                no_geom=conventional_prepass(D[train],eps)
                Q=no_geom['centers']
                assert all(A[k]==no_geom[k] for k in no_geom)
                assert A['max_error']<=eps and B['max_error']<=eps and A['cost']<=B['cost']+1e-9
                assert A['centers']==list(Q)
                rows.append({'train':train,'transfer':test,'epsilon_DE76':eps,
                             'cs_geometry':summarize(D[train],A,eps),
                             'whole_chart_codebook':summarize(D[train],B,eps),
                             'ordinary_prepass_same_plan':True,
                             'permuted_layout_cost':width([shuffled[i] for i in A['sites']])*math.log2(len(Q)),
                             'transfer_geometry_error':measure(D[test],A),
                             'transfer_global_error':measure(D[test],B)})
        datasets[name]={'lights':lights,'rows':rows}
    print(json.dumps({'source_commit':REV,'source_sha256':{k:v[1] for k,v in SOURCES.items()},
                      'wavelength_nm':[380,730,args.step],'patches':24,'grid_spacing_unit':1,
                      'reference_white':'fixed D65, same wavelength sampling',
                      'metric':'CIELAB Euclidean deltaE76',
                      'cases':datasets},indent=2))
if __name__=='__main__':main()
