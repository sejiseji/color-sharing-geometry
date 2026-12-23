# Color Sharing Geometry: operations 1 (v0.1-FO1)

2026-12-23. Extends [v0.1-FR](https://github.com/sejiseji/color-sharing-geometry/tree/v0.1-FR). [Japanese manuscript](OPERATIONS.ja.md).

These operations combine the declared generative structure, not RGB color values. No ring or field is asserted. Take two factors of a common alphabet size q, on supports S and T, with a specified identification of labels.

**Independent composition.** Keep both axes. The state space is their Cartesian product, the tensor construction their tensor product, and the declared price is G_ind = (W(S)+W(T)) log2 q. When the supports coincide, replacing the two axes with a single q²-state axis preserves all inputs and the cost, because log2(q²)=2 log2 q. Different alphabet sizes also work by multiplying.

**Synchronization.** Restrict the existing model C_x(a,b,t) to C_x(z,z,t) after fixing a label correspondence. The unified support is S union T, and the price is G_sync = W(S union T) log2 q. Outputs on the diagonal are preserved exactly. The independent full joint color pattern space is not generally preserved: when the pair of labels can be uniquely recovered from the joint color output, off-diagonal patterns disappear for q>1. If independently specified models disagree about the displayed color at an overlapping site, a local output rule is needed before composing them.

## Overlapping-support inequality

If S intersection T is nonempty, then

    W(S union T) + W(S intersection T) <= W(S) + W(T).

For each direction, the projection intervals of S and T overlap. The width of their union plus the width of their interval intersection equals the sum of the two widths. The projection interval of the actual shared sites lies inside that interval intersection. Average over directions and normalize as in v0.1-F3D. The inequality follows in every finite Euclidean dimension.

Consequently G_ind - G_sync >= W(S intersection T) log2 q >= 0. This is a reduction in declared cost when synchronizing is allowed, not a lossless reduction of independent color patterns. For S={0,4,6} and T={4,6,10} meters with one bit each, the independent price 12 becomes 10 on the diagonal; four color patterns become two. For the disjoint example S={0,1}, T={10,11}, synchronization increases cost from 2 to 11.

For disjoint nonempty supports at nearest-point distance d, W(S union T) <= W(S)+W(T)+d: use a segment connecting nearest points and apply the overlapping inequality twice to the three supports.

With fixed label identity in an existing shared-label model, support union is associative, commutative and idempotent. Ordinary independent composition is a different operation. Observational and state restriction need not be invertible; subtraction or division should not be asserted by analogy.

## Checks and limitations

Operations.lean proves the directional integer-endpoint inequality, equality on the diagonal, impossibility of encoding a distinct independently chosen pair on the diagonal, and a three-way diagonal identity. The continuous real-valued directional integration is an analytic argument, not Lean-formalized here. verify_operations.py exhausts 3,969 ordered pairs of nonempty subsets of six collinear positions, including disjoint cases, and checks synthetic color examples.

The width geometry comes from [Euclidean tensor geometry](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) and relates to existing [diversity theory](https://arxiv.org/abs/1312.5408). We make no claim to novelty of the geometric inequality or of the independent/synchronized constructions. This note develops their meaning in the declared color-generation model.

    lean Operations.lean
    python3 verify_operations.py

Review clarification: synchronization is diagonal restriction of the response function. Its probability law is a separate declaration. Conditioning independent nonuniform laws p and q on the diagonal yields p(z)q(z)/sum_j p(j)q(j), requiring positive normalization; it need not preserve either marginal or be uniform.
