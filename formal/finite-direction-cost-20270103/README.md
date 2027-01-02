# Finite directional sharing cost: overlap and gap decomposition

**Result:** When a fixed common label can actually be shared, the declared width cost of a merge, on a fixed finite directional quadrature, changes by the weighted gap minus the weighted overlap. Zero incremental width is an exact sampled-strip membership test, not a convex-hull membership test.

## Relation to previous work
OpenAI math #379 ([pinned a2bbc6f...](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026), ew.tex, “Copying a common label” and “Mean width of a shared label”) establishes tensor prices under spectral-space and Euclidean embedding hypotheses. An earlier internal literature survey already recorded the normalized mean width, interior insertion invariance and intersecting support submodularity. Color Sharing Geometry's [Operations.lean](https://github.com/sejiseji/color-sharing-geometry/blob/cea5e5563e41d6ef305711d09d725bc59fb206d3/Operations.lean) and [OPERATIONS.md](https://github.com/sejiseji/color-sharing-geometry/blob/cea5e5563e41d6ef305711d09d725bc59fb206d3/docs/OPERATIONS.md) already prove integer endpoint submodularity and give its analytic mean-width argument and disjoint counterexample. We do not present these again as discoveries.

The useful addition is a signed identity including disjoint pairs, its exact finite weighted budget comparison, and explicit limits of the zero-increment test. This is a supporting derivation using standard interval arithmetic, not a novelty claim.

## Formulation
For each fixed direction, let a≤b,c≤d be the actual projection extrema of nonempty finite supports A,B. Put W_A=b−a, W_B=d−c, H=max(b,d)−min(a,c), overlap O=max(0,min(b,d)−max(a,c)), gap D=max(0,max(a,c)−min(b,d)). H measures the hull of the two intervals, not just the Lebesgue length of their union.

**H=W_A+W_B−O+D**. Both O,D are nonnegative and at least one is zero. For a fixed nonnegative weight list let T(F)=Σw_i F_i. Then T(H)≤T(W_A)+T(W_B) iff T(D)≤T(O). An actual shared site forces zero gap in every direction, and the projected interval of the shared sites lies inside the overlap; the established submodularity follows. The converse is false.

Inserting projected point x into [a,b] changes width by max(0,a−x)+max(0,x−b). With strictly positive weights the total increment is zero iff all projection intervals contain the point. A true convex hull interior point satisfies this, but the reverse is false: axis directions miss (1,1) outside the triangle {(0,0),(1,0),(0,1)}, while (1,1) as a direction detects it.

A common fixed q>1 alphabet, with a justified exact label identification, multiplies both sides by the same positive log₂q. q=1 gives zero cost regardless of the width, so the reverse implication is not claimed for q=1. Independent labels, changed alphabet, distinct responses and observation fidelity need separate treatment. This is declared finite sampled width, not a physical or runtime cost guarantee; directions, weights, units and the common label contract must match.

Lean proves 15 integer endpoint/weight statements; finite rationals can clear a common positive denominator. Continuous integration and the original tensor theorem are not re-proved. Arbitrary reals, floating-point rounding and empty supports are outside scope. The two-point segment convex combination result is a denominator-cleared inequality, not a general convex hull membership algorithm.

## Evidence
Lean 4.19.0 `lean CrossCost.lean`, 15 named declarations, audit all transitive axioms. Independent `python3 verify.py` uses Fraction and a cell-classification oracle: 16,129 ordered nonempty support pairs (14,197 actually intersecting), 2,159 point additions, 2,500 3D direction lists and 16,064 direction values, 16,029 convex combinations. 215 merges raised cost, 2,061 reduced and 224 unchanged; 765 zero and 1,735 positive increments. All pass.

Negative cases: distinct singletons at 0 and 5 have individual widths zero, merged width five; x gap one and y overlap three yields signed changes −2,0,+1 for x weights 1,3,4 respectively, despite disjoint supports. A zero-weight direction hides an external point. Axis directions can miss a nonconvex-hull point. No original public source changed.

Independent exhaustive cell oracle: 3,969 interval pairs, 43,659 insertion checks and 5,000 weighted direction cases passed. [Code](independent.py) · [Results](independent.json).
