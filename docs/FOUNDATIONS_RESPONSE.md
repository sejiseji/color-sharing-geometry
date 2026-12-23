# Color Sharing Geometry: response reduction and color-space dependence (v0.1-FR)

2026-12-23. Extension of [v0.1-F3D](https://github.com/sejiseji/color-sharing-geometry/tree/v0.1-F3D). [Full Japanese manuscript](FOUNDATIONS_RESPONSE.ja.md).

## Exact response structure

Keep the finite independent product of declared factors, local color maps and normalized mean width W. For factor e, write a for its label and t for the assignments of all other factors. Define the effective support

    E_e = {x in S_e : exists a,b,t, C_x(a,t) != C_x(b,t)}.

E_e is the inclusion-minimal support when preserving every original output with the other factor axes fixed: outside E_e a can be replaced by any fixed representative; inside E_e some two labels at the same context yield different colors.

The response signature of a label is the function R_e(a) = (C_x(a,t)) over all sites and other-factor assignments. Two labels are equivalent exactly when these signatures coincide. Encoding into the image of R_e is lossless; any exact recoding of this single original axis must distinguish labels with different signatures. The number r_e of classes is therefore minimal for this restricted form of recoding. Replacing representatives one axis at a time preserves every full-product input's displayed color.

The resulting fixed-axis cost is

    G_eff = sum_e W(E_e) log2(r_e) <= sum_e W(S_e) log2(q_e),

by monotonicity of width, r_e <= q_e and nonnegativity. Set W(empty)=0. This is not a minimum over arbitrary alternatives for the whole tensor. Probabilities of quotient labels must be weighted by their original class multiplicities. Four uniform labels in classes of sizes three and one are not equivalent to two uniform labels. The explicit example at heights 0, 4, 10 m has cost 20 before reduction and 4 after reduction, with probabilities 3/4 and 1/4 preserved.

Marginal distributions alone do not detect this structure: for XOR of independent binary factors, the distribution conditioned on one factor can be identical for both labels even when the response changes upon holding the other fixed.

## Color-coordinate invariance

For any site-wise injective color map g_x, equality of displayed colors is preserved in both directions. Thus effective support and response classes, and their geometric costs, are unchanged under such maps. A noninjective map can merge classes or shrink support but cannot split previously equivalent responses. Invertible exact color conversions require fixed reference conditions and no rounding or gamut clipping. Raw hue coordinates at zero saturation are not distinct displayed colors.

## Color-space-dependent response profile

Choose a color distance d and define the maximum response at x by

    Delta_e(x) = max_{a,b,t} d(C_x(a,t), C_x(b,t)).

If d is a metric, the positive-response sites are exactly E_e. If the metric is transported with a coordinate conversion, Delta is unchanged. If separately chosen distances in different coordinates are used, response magnitude and ordering may differ.

For threshold tau, define S_e(tau) = {x : Delta_e(x) > tau} and G_e(tau) = W(S_e(tau)) log2(q_e). These are nested supports and nonincreasing costs. Fixing the omitted site's factor to any representative incurs at most tau error, uniformly over other axes. Under a metric's triangle inequality, multiple such replacements accumulate error at most the sum of their individual bounds. A max-of-distances response metric on labels is a pseudometric, becoming a metric on exact response classes. A positive tolerance relation is not transitive in general; do not treat it as an equivalence relation.

For neutral gray code changes 16 to 32 at sites 0 and 2 m, and 192 to 208 at sites 7 and 13 m, compare Euclidean distances in sRGB, linear sRGB and OKLab. At a relative cutoff of 80% of each space's maximum response, the retained sets have widths 13, 6 and 2 m respectively. All exact supports have width 13 m. The cutoff is illustrative, not calibrated. Distances and costs do not establish perceptual or artistic superiority.

An optional full-curve descriptor, when M = max_x Delta_e(x) > 0, is

    H_e = log2(q_e) * integral_0^1 W({x : Delta_e(x)/M > t}) dt.

Set H_e = 0 for M=0. This is a finite weighted sum of widths between successive distinct normalized response levels: it lies between 0 and the declared cost, is invariant under uniform positive scaling of the distance, and recovers the declared cost if all sites in S_e have the same positive response. Absolute response M should be reported alongside it. This is a proposal, not a communication or perceptual metric established by ATG.

## Reproduction and scope

- Response.lean gives universal proofs of the response equivalence, exact decoding, separation of distinct responses by any lossless recoding, support results, injective map invariance, two-axis reconstruction, and a two-axis triangle bound for natural-number-valued distances. General real geometry and integration are not formalized here.
- verify_response.py exhausts all 256 binary two-site output tables for two binary factor axes, preserving every output and weighted joint distribution. It checks the four-label reduction and XOR examples.
- verify_color_spaces.py produces the grayscale response profiles, and checks hue wraparound, quantization, and nontransitivity of approximate equality.

Functional decomposition via distinct cofactors or column multiplicity is established, e.g. [ICCAD 2008](https://cecs.uci.edu/~papers/iccad08/PDFs/Papers/01B.2.pdf). The width is from [Euclidean tensor geometry](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026); color coordinate definitions follow [CSS Color 4](https://www.w3.org/TR/css-color-4/) and [OKLab](https://bottosson.github.io/posts/oklab/). The combination with finite color-response supports and profiles is a research direction; novelty and empirical usefulness remain unestablished. No new standard color space, general ATG optimization or beauty guarantee is claimed.

Review clarification: tolerances tau and epsilon are nonnegative; finite original alphabets are nonempty. The maximum response distance on an empty support is zero. The numerical optimizer only supports nonempty planar site sets, not arbitrary-dimensional numerical mean width.

### Integral and normalization review
The threshold integral is a finite Choquet integral with respect to the monotone set function W, not a new integral ([Choquet 1954](https://numdam.org/articles/10.5802/aif.53/), [Faigle & Grabisch 2011](https://arxiv.org/abs/1102.1340)). W need not be submodular on disjoint supports; no general convexity claim follows. With two sites at distance one and a one-bit factor, normalized responses (1,1) give H=1 while increasing one to (1,2) gives H=1/2. The unnormalized counterpart J=log2(q) integral_0^infinity W({x:Delta(x)>t}) dt is monotone in absolute responses and positively homogeneous; its unit additionally contains the chosen color-distance unit. Report alongside M when comparing absolute responses. See verify_response_profile.py.
