# Color sharing: finite piecewise-affine cell certificate

**Conclusion:** In the same coordinate space, a fixed affine RGB transform commutes with normalized weighted mixing. A later clamp also commutes if, for each output channel, every nonzero-weight transformed endpoint lies in one affine clamp regime (all low, all interior, all high). Crossing a regime boundary makes this certificate inconclusive, so restore the original evaluation order. It does not imply that every crossing changes the result.

This is distinct from the existing support/synchronization operations, response-distance approximation, complex intensity observables and R3 threshold proxy. It applies standard finite affine/convex algebra; no mathematical novelty claimed.

For nonnegative weights w_i and D=Σw_i>0, m=Σw_i x_i/D. A fixed row f(x)=aR+bG+cB+d satisfies f(m)=Σw_i f(x_i)/D. Offsets in integer common-denominator numerators are multiplied by D. A clamp C(z)=min(hi,max(lo,z)) preserves the identity if every relevant f(x_i) belongs to one shared closed affine regime. Zero-weight endpoints may be removed exactly. Half-open quantization bin membership is also preserved by positive normalized convex mixing, not by arbitrary cross-bin quantization and mixing. Explicit coordinate space, transform, thresholds, quantization rule and ordering are part of the contract.

26 Lean4.19.0 Std-only theorem declarations compiled: scalar and RGB affine row, all clamp regimes, zero-weight filtering, half-open integer bin, counterexamples. This is common-denominator arithmetic, not an IEEE, general gamma, perceptual or runtime theorem.

Exact finite synthetic linear RGB: 1,800 input groups ×3 signed affine rows (5,400), all affine equality. 3,282 same-cell checks passed, 2,118 returned to direct evaluation; 1,915 were genuine differences and 203 conservatively rejected but equal (all recovered here by dropping zero weights). Active-only certificate therefore allows 3,485 rows, with 1,915 direct fallbacks, all outputs exact. Also 1,521 exhaustive scalar clip conditions and 2,200 same-bin floor checks.

The existing verify_color_spaces.py sRGB decoding uses v/12.92 for encoded v≤0.04045; this lower affine branch passed 198 exact rational cases. The lower encoding branch (linear v≤0.0031308, 12.92v) passed 1,200. Upper sRGB branches are powers, not affine. Binary64 numerical illustrations: 89,670 distinct upper-branch pairs all differed by >1e-12 under exchange of mixing order. Gray codes64 and192 equal blend: decode after mix 0.215861; mix after decode 0.289192. Encoding linear midpoint 0.5 yields ~0.735357, not encoded midpoint 0.5. No perceptual claim or exact inverse guarantee across the rounded standard thresholds.

Counterexamples: equal weighted [-2,2] yields 0 after clamp [0,255] of the mix, 1 after mixing the clipped endpoints. Conversely [-1,3] with clamp [0,2] happens to agree. Weights(-1,2) produce extrapolation despite interior endpoints. Floor quantization of 1/2 and3/2 before mixing yields floor mean0 instead of1. Varying alpha and premultiplied normalization may introduce division, outside the fixed affine contract.

Candidate safe filter only; no implementation speed claim, since checking and retaining source inputs/fallback all have costs. Reassess if transform, space or clip changes. Reproduce using Lean4.19.0 AffineCell.lean and python3 check.py; results.json and lean.log. Public repository unchanged.

Independent exact-oracle audit: 26,754 scalar cases, 16,602 certified, 6,558 crossing disagreements and 3,594 accidental equalities; 9,000 RGB rows, 6,006 certified; 6,336 half-open floor-bin cases. All certified cases matched. [Code](independent.py) · [Results](independent.json).
