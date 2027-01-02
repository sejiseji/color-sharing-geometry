"""Finite exact RGB-code distance, not a perceptual or color-space claim."""
import itertools as I, random, json, time, statistics
from functools import lru_cache

def exact(a,b): return sum((x-y)**2 for x,y in zip(a,b))
def bucket(a,k):return tuple(x//k*k for x in a)
def bounds(x,y,k):
    r=k-1;d=[abs(a-b) for a,b in zip(x,y)]
    return sum(max(0,z-r)**2 for z in d),sum((z+r)**2 for z in d)
def classify(lo,hi,t):
    return True if hi<=t else False if t<lo else None
def decision(a,b,t,k):
    lo,hi=bounds(bucket(a,k),bucket(b,k),k)
    c=classify(lo,hi,t)
    return exact(a,b)<=t if c is None else c

def exhaustive():
    n=0
    for k in (1,2,4,8,16,31):
        for a,b in I.product(range(256),repeat=2):
            x,y=a//k*k,b//k*k;lo,hi=bounds((x,),(y,),k);d=(a-b)**2
            assert lo<=d<=hi;n+=1
    return n

def samples():
    rng=random.Random(20270103); n=naive_wrong=0;counts={'accept':0,'reject':0,'fallback':0}
    for k in (1,2,4,8,16,31):
        for i in range(3000):
            a=tuple(rng.randrange(256) for _ in range(3)); b=tuple(rng.randrange(256) for _ in range(3))
            d=exact(a,b);x,y=bucket(a,k),bucket(b,k);lo,hi=bounds(x,y,k)
            assert lo<=d<=hi
            for t in {max(0,d-1),d,d+1,rng.randrange(195076),64**2}:
                naive=exact(x,y)<=t; oracle=d<=t;c=classify(lo,hi,t)
                counts['fallback' if c is None else 'accept' if c else 'reject']+=1
                assert (oracle if c is None else c)==oracle
                naive_wrong+=naive!=oracle;n+=1
    return dict(decisions=n,naive_wrong=naive_wrong,**counts)

def feasible(table,threshold,k,use_filter):
    # a complete all-site predicate; no claim about nearest-center tie-breaks.
    n=len(table);q=len(table[0])
    match=lambda x,a,b:decision(table[x][a],table[x][b],threshold,k) if use_filter else exact(table[x][a],table[x][b])<=threshold
    mandatory=tuple(x for x in range(n) if not any(all(match(x,a,b) for a in range(q)) for b in range(q)))
    feasible=[]
    for m in range(1,q+1):
        for Q in I.combinations(range(q),m):
            if all(any(all(match(x,a,b) for x in mandatory) for b in Q) for a in range(q)):
                feasible.append(Q)
        if feasible:return mandatory,tuple(feasible)
    raise AssertionError('self labels must be feasible')

def plans():
    rng=random.Random(731);n=0
    for _ in range(80):
        table=[[tuple(rng.randrange(32) for _ in range(3)) for b in range(5)] for x in range(4)]
        for t in (0,9,36,100,400):
            assert feasible(table,t,8,True)==feasible(table,t,8,False);n+=1
    return n

def perf():
    rng=random.Random(55)
    palette=[tuple(rng.randrange(256) for _ in range(3)) for i in range(32)]
    # Fixed RGB table, repeated pairs and varying threshold, not actual colorchecker.
    P=[(palette[rng.randrange(32)],palette[rng.randrange(32)],rng.choice([32,64,96])**2) for _ in range(35000)]
    def direct():
        return [exact(a,b)<=t for a,b,t in P]
    @lru_cache(None)
    def direct_cached(a,b):return exact(a,b)
    def fullcache():
        direct_cached.cache_clear();return [direct_cached(a,b)<=t for a,b,t in P]
    @lru_cache(None)
    def box(a,b):return bounds(a,b,16)
    def cert():
        box.cache_clear();return [decision_cached(a,b,t) for a,b,t in P]
    def decision_cached(a,b,t):
        lo,hi=box(bucket(a,16),bucket(b,16));c=classify(lo,hi,t)
        return exact(a,b)<=t if c is None else c
    refs=direct();tim={};info={}
    for name,fn in [('direct',direct),('exact_pair_cache',fullcache),('certified_bucket_cache',cert)]:
        seq=[]
        for _ in range(5):
            t=time.perf_counter();r=fn();seq.append((time.perf_counter()-t)*1000);assert r==refs
        tim[name]=statistics.median(seq)
        if name=='exact_pair_cache':info[name]=direct_cached.cache_info()._asdict()
        if name=='certified_bucket_cache':info[name]=box.cache_info()._asdict()
    fall=sum(classify(*bounds(bucket(a,16),bucket(b,16),16),t) is None for a,b,t in P)
    return dict(queries=len(P),fallback=fall,median_ms=tim,cache=info)

if __name__=='__main__':
    out=dict(seed=[20270103,731,55],one_channel_exhaustive=exhaustive(),rgb=samples(),cover_feasibility_cases=plans(),perf=perf(),
             examples={'false_accept':{'a':[0,0,0],'b':[7,7,7],'k':8,'threshold2':0,'exact2':147,'bucket2':0},
                       'ranking_not_certified':{'a':[1,0,0],'candidates':[[0,0,0],[2,0,0]],'threshold2':1,'note':'both feasible; threshold does not choose tie order'}})
    print(json.dumps(out,indent=2))
