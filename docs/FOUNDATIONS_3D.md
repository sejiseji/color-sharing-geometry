# Color Sharing Geometry in 3D and arbitrary finite dimension

Foundational extension v0.1-F3D, 2026-12-23. [Original Japanese specification](FOUNDATIONS_3D.ja.md). Extends the published [v0.1-F](https://github.com/sejiseji/color-sharing-geometry/tree/v0.1-F) color-generation representation, without replacing its color maps or asserting a new color appearance model.

## 1. Color-generation structure

Let X be a finite set of color sites with positions p:X→R^d for d≥1, in a fixed orthogonal coordinate system and unit of length. Sites can be samples on surfaces or inside a volume. Fix allowed display colors A_x at each site.

Each independent factor e declares a nonempty support S_e⊆X and finite state alphabet L_e={0,…,q_e−1}. Supports may overlap. For a full product state z∈Ω=∏_e L_e, site x decodes its incident state tuple z_x via its own map f_x into A_x:
C_x(z)=f_x(z_x).

The shared-label tensor D_S(q)=Σ_j ⊗_{x∈S} e_j and the product of declared factors are the same as in the planar foundation. Applying the local color maps on bases gives the finite joint color-count tensor N(c)=|{z:C(z)=c}|. For uniform full-product sampling, P(c)=N(c)/|Ω|. Identical displayed colors do not imply identical declared sharing structures.

## 2. Normalized mean width

For K=conv p(S), the directional projection width along a unit vector u is

w_K(u)=max_{x∈K}⟨u,x⟩−min_{x∈K}⟨u,x⟩.

For U uniformly distributed over the unit sphere in R^d, set

W_d(K)=E[w_K(U)]/E|U₁|.

The denominator is Γ(d/2)/(√π Γ((d+1)/2)). The normalization multiplier is 1 in 1D, π/2 in 2D, and 2 in 3D; a segment always has its Euclidean length as width. A singleton has width zero. Equivalently, for g a standard d-dimensional Gaussian,

W_d(K)=√(2π) E[max_{x∈K}⟨g,x⟩].

This follows from radial symmetry, independence of Gaussian radius and direction, and E|g₁|=√(2/π). Translation adds a centered linear Gaussian to the maximum and leaves its expectation unchanged.

The explicit color-sharing cost is

G_e=W_d(conv p(S_e)) log₂(q_e),      G=Σ_e G_e.

The unit is length × bit of declared state capacity, not entropy of a nonuniform state, perceptual difference, memory, power, or runtime. This is not a minimization over all equivalent tensor constructions.

## 3. Properties

- In 2D, the ordinary mean projected width is perimeter/π, so the normalization recovers the original half-perimeter, including a segment's length.
- Translation, rotation, reflection and isometric embedding into higher dimensions preserve W. A uniform scaling by a>0 scales W by a.
- Adding a site inside or on the boundary of the existing convex hull of the same factor leaves W and its cost unchanged. It need not leave memory or color decoding unchanged.
- For nested supports, the width is nondecreasing pointwise in direction; so is W, and for fixed q, G_e.
- Orthogonal projection Π onto a lower-dimensional subspace satisfies W(ΠK)≤W(K). In the Gaussian formula, split g into its independent projected and orthogonal components; conditioned on the first component, Jensen's inequality for a maximum of affine functions yields the inequality. It does not extend automatically to perspective projections.
- If two compact convex hulls have Hausdorff distance at most ε, all directional widths differ by at most 2ε. In 3D this gives |ΔW₃|≤4ε. The bound does not include numerical quadrature error.

The cost is not proportional to area or volume. A planar surface has zero 3D volume and can still have positive W.

## 4. Reproducible examples

For four declared states (2 bits) and meters as coordinate units:

| Sites | Projected xy cost | 3D cost |
| --- | ---: | ---: |
| Two points sharing the same xy position, 4 m apart vertically | 0 | 8 |
| Flat 2 m × 3 m rectangle | 10 | 10 |
| Eight corners of a 2 m × 3 m × 4 m box | 10 | 18 |
| Same box plus an interior site | 10 | 18 |

For an axis-aligned box of side lengths a,b,c, projection width is a|u₁|+b|u₂|+c|u₃|; each absolute coordinate averages to 1/2 over the sphere, so W₃=a+b+c. Rotation preserves the exact result.

Splitting this box along its width into two 1×3×4 boxes, each with an independent four-state factor, gives 16+16=32, versus 18 for the single factor. Each component is smaller, but two separate factors need not have a smaller total declared cost. No minimum or physical interpretation is claimed.

Run `python3 verify_3d.py` to reproduce the directional numerical integration. The sampled values in [results](../results/foundations_3d.json) match the known analytic examples to the stated tolerance. These finite numerical checks are not a formal proof of the general theorem.

## 5. Volume color and fog

An example application is a declared shared fog-tone factor acting on volumetric samples and material-specific background color maps. A second shared illumination factor may overlap it, and each receiving site decodes the incident states separately. Support sets can contain holes or disconnected pieces; the convex hull is used only for cost evaluation and does not imply that all its interior is affected.

Time-indexed positions, supports and states can describe changing sharing costs G(t). Advection, fluid mechanics, density, scattering, absorption, label inheritance on splitting/merging, and temporal causality are separate choices, not derived from this representation. This extension contains no empirical fog simulation or claim of improved rendering.

## 6. Scope and attribution

The normalized mean-width construction in arbitrary finite dimension is already provided by OpenAI's [Euclidean geometry in the asymptotic spectrum of tensors (Nov 24, 2026)](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026), which states the shared-label price in real Hilbert spaces. We use that geometry for the declared, finite color-sharing factor representation, not to claim a new geometric theorem. Novelty and empirical benefit remain unestablished.

Review clarification: joint counts N are nonnegative integer coefficients (or their embedding in characteristic zero); over a positive-characteristic field counts may collapse modulo the characteristic and must not be read as occurrence counts. The site and label sets are nonempty, with W(empty)=0 for removed supports. The factor set is finite; an empty factor product has one state and zero declared cost.
