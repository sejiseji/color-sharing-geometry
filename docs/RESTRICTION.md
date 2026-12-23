# Color Sharing Geometry: operations 2 (v0.1-FO2)

2026-12-23. Extends [v0.1-FO1](https://github.com/sejiseji/color-sharing-geometry/tree/v0.1-FO1). [Japanese manuscript](RESTRICTION.ja.md).

## Restrictions

Restricting observation sites to a subset Y intersects each declared support with Y. Keep the original color maps on those sites and the original state law; the observable joint distribution is its marginal. Declared cost cannot increase. This is a restriction of the representation, not removal of a physical light source.

Restricting a factor's alphabet to a nonempty subset preserves its color maps on that subset and conditions its law on the remaining states. For the original uniform law this is again uniform. Declared cost cannot increase. Observation and state restrictions commute for fixed choices; intervening reoptimization is a different operation.

## Regional response equivalence

For a factor label a, define R_A(a) as the tuple of C_x(a,t) for all sites x in A and all assignments t of the other factors. Let a ~_A b mean equality of these tuples.

    ~_(A union B) = ~_A intersection ~_B.

This follows by testing equality on both sets. A covering family of regional responses determines the global response, not necessarily the original label. Smaller regions coarsen response equivalence. If r_A, r_B, r_AB count distinct responses, then max(r_A,r_B) <= r_AB <= r_A r_B because the response on the union is determined by the regional pair.

## Independent splitting

Partition one factor's effective support E into nonempty disjoint regions A_i. Let R_i be the set of distinct regional response signatures, r_i = |R_i|, and J the image of original labels under the tuple of regional signatures. Then J is a subset of the Cartesian product of R_i. Independently selecting regional signatures introduces no unrealizable response tuples if and only if J equals this product. Merely storing regions separately while retaining the same shared label does not eliminate the global sharing cost.

For q original equally weighted labels, let n(c) count occurrences of response tuple c and n_i(c_i) count occurrences of regional response c_i. With the independent local laws n_i(c_i)/q, exact preservation of the joint response law is equivalent to

    n(c) q^(k-1) = product_i n_i(c_i)

for every tuple c. This is the usual mutual independence condition by comparing probabilities. Full Cartesian support alone is insufficient; unequal quotient-class weights matter. Pairwise independence is not sufficient for three or more regions, as the parity example (u,v,u XOR v) shows.

This is a condition on the complete response signatures over all other-factor assignments, stronger than preservation of a single displayed snapshot or a joint output distribution averaged over other factors. Original label identity and generating history need not be preserved.

## Geometric cost bound for exact splitting

If J equals the Cartesian product, r=|J|=product_i r_i. By width monotonicity the split cost is

    G_split = sum_i W(A_i) log2 r_i
            <= W(E) sum_i log2 r_i
            = W(E) log2 r.

Here the right side is the exact single-factor response-reduced cost. If the signature law is also independent, the weighted independent construction preserves that law as well. This bound concerns a fixed original factor and partition, not global tensor optimization.

At positions 0, 2, 8 and 10 m, a shared four-state label (u,v) whose left region reads u and right region reads v admits exact independent splitting: original cost 20, split cost 4. If both regions see the same one bit, a similar cost decrease from 10 to 4 introduces impossible color-response tuples. If all four binary pairs occur with multiplicities (2,1,1,1), the support matches after splitting but probabilities do not. With multiplicities (2,2,1,1), the independent weighted split is exact.

## Verification and limits

Restriction.lean proves union equivalence, observation/state restriction commutation, monotonicity of restriction, determination by a cover, the incompatibility obstruction, and exact product-label reconstruction. The general real geometry and probability formulas are analytic arguments, not formalized there. verify_restriction.py exhausts 5,460 binary regional response tables for 1–6 original labels, including 1,224 independent tables and 1,080 full-support but dependent tables, using exact rational probabilities; the parity and geometric examples are included.

The independence condition is standard probability theory. Common-information and functional-decomposition research predates this work, e.g. [Assisted Common Information](https://arxiv.org/abs/1002.1916). This note connects response signatures to the geometric cost of the declared color-sharing representation. Novelty, empirical usefulness and general ATG optimality are not established.

    lean Restriction.lean
    python3 verify_restriction.py
