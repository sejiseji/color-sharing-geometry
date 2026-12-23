"""Finite reproducible checks for a fixed factorization, not global ATG optima."""
from collections import Counter
from itertools import product
from math import log2
from fractions import Fraction
import json

def analyze(qs, sites, color):
    omega = list(product(*(range(q) for q in qs)))
    table = {z: tuple(color(x,z) for x in sites) for z in omega}
    maps, reps, weights, supports = [], [], [], []
    for e,q in enumerate(qs):
        contexts = [z for z in omega if z[e] == 0]
        def replace(z,l):
            return z[:e]+(l,)+z[e+1:]
        signatures = [tuple(table[replace(z,l)] for z in contexts) for l in range(q)]
        unique = list(dict.fromkeys(signatures))
        m = [unique.index(s) for s in signatures]
        maps.append(m)
        reps.append([m.index(k) for k in range(len(unique))])
        weights.append([m.count(k) for k in range(len(unique))])
        supports.append([x for i,x in enumerate(sites)
                         if any(len({table[replace(z,l)][i] for l in range(q)})>1
                                for z in contexts)])
    def decode(k):
        # Use fixed representative at nonresponsive sites.
        return tuple(table[tuple(reps[e][k[e]] if x in supports[e] else 0
                                  for e in range(len(qs)))][i]
                     for i,x in enumerate(sites))
    for z in omega:
        assert decode(tuple(maps[e][l] for e,l in enumerate(z))) == table[z]
    old = Counter(table.values())
    new = Counter()
    uniform = Counter()
    for k in product(*(range(len(r)) for r in reps)):
        n=1
        for e,l in enumerate(k):
            n *= weights[e][l]
        new[decode(k)] += n
        uniform[decode(k)] += 1
    assert new == old
    assert sum(new.values()) == len(omega)
    def probability(c):
        return {str(k):str(Fraction(v,sum(c.values()))) for k,v in c.items()}
    return {"effective_support":supports, "quotient_sizes":[len(r) for r in reps],
            "class_sizes":weights,"original_probability":probability(old),
            "weighted_quotient_probability":probability(new),
            "uniform_quotient_probability":probability(uniform),
            "state_count":len(omega), "quotient_state_count":sum(uniform.values())}

palette = {
    "lower_wall":("#3C8993","#79ABB2"),
    "upper_wall":("#D7E3DA","#F2E8CD"),
    "sign":("#A9A298","#A9A298"),
}
def walls(x,z):
    return palette[x][int(z[0]==3)]
case=analyze([4],list(palette),walls)
# Collinear 3D support; normalized mean width equals span.
heights={"lower_wall":0,"upper_wall":4,"sign":10}
span=lambda ss: max((heights[x] for x in ss),default=0)-min((heights[x] for x in ss),default=0)
case["declared_cost"] = span(list(palette))*log2(4)
case["effective_cost"] = span(case["effective_support"][0])*log2(case["quotient_sizes"][0])
assert case["declared_cost"] == 20 and case["effective_cost"] == 4
assert case["uniform_quotient_probability"] != case["original_probability"]
xor=analyze([2,2], ["a","b","c"],lambda x,z: {"a":z[0],"b":z[1],"c":z[0]^z[1]}[x])
assert xor["quotient_sizes"] == [2,2] and xor["effective_support"] == [["a","c"],["b","c"]]
# Exhaust every 2-site binary output table of two binary factor axes.
n=0
for vals in product(range(2),repeat=8):
    analyze([2,2], [0,1], lambda x,z: vals[4*x+2*z[0]+z[1]])
    n+=1
print(json.dumps({"walls_synthetic":case,"xor_example":xor,"exhaustive_binary_tables":n},ensure_ascii=False,indent=2))
