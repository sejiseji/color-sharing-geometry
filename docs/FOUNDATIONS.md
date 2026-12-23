# Foundations — v0.1-F

The Japanese [foundational draft](FOUNDATIONS.ja.md) is the original full specification. This English document describes its core definitions and scope.

## 1. Color-generation representation

Fix a finite set X of color sites, a planar position map p:X→R² with fixed units, and allowed display colors A_x at every site. A site may be a pixel, surface sample or designated object-color location, but must be held fixed within a comparison.

A factor e has a nonempty support S_e subset of X and a finite alphabet L_e of q_e states. The product state space Ω=∏_e L_e allows every tuple in this foundational model. In examples involving probability, axes are independent and uniform. The local structural coordinate of a site is the tuple of states for its incident factors. A site-specific map f_x sends this tuple into A_x. Local maps need not be injective.

A color description includes the display color, site, local structural coordinates, and references to declared shared factors. The display color remains in an existing color representation such as sRGB. The structural axes do not imply a new perceptual metric.

## 2. Tensor and observation

The explicit shared-label factor is D_S(q)=Σ_j ⊗_{x∈S} e_j. The construction is the tensor product of all declared factors; at an overlapping site, incident axes form a local tensor product. Applying the linear maps on bases induced by each f_x gives a finite joint color-count tensor N(c)=|{z∈Ω:C(z)=c}|. Divide by |Ω| for the joint distribution under uniform sampling.

Distinguish equality of a single rendered state; per-site marginal distributions; the full joint distribution; and the generating construction up to consistent renamings of factors and states. Equality of the construction implies equality of the joint distribution, which implies equality of marginals. Neither converse holds generally. Even the same joint distribution need not determine the declared sharing structure.

## 3. Geometry

For a factor, W(S) is half the perimeter of the convex hull of its fixed planar locations, with a segment assigned its length and a singleton zero. Define

G=Σ_e W(S_e) log₂(q_e).

G is invariant under rigid motions and consistent label renamings, scales with position units, and is additive for additional declared factors. For a fixed factor, adding a site inside its existing convex hull does not increase its cost. A site still requires a local color map; zero geometric increment does not imply zero storage or processing.

This is a cost of a declared construction, not an intrinsic invariant of the joint output color distribution or an optimum over arbitrary tensor networks.

## 4. Examples and limits

* Three four-color sites: independent and shared constructions have identical marginals and selected initial colors, but 64 vs 4 color combinations. For injective maps under uniform states, joint entropy is 6 vs 2 bits.
* Three binary color sites: (u,v,u XOR v) for independent uniform bits u,v has the same three pairwise color distributions as three independent bits, but only 4 rather than 8 joint patterns. This is a higher-order distinction, not a new general tensor theorem.
* For sites a=(0,0), b=(3,0), c=(0,4), share u between a,c and v between b,c, or share a single four-state label (u,v) among a,b,c. Both produce the same color-count distribution with suitable local maps. Their explicit costs are 4+5=9 and (3+4+5)/2×2=12. No minimum is claimed.
* Adding d=(1,1) to the latter support preserves its cost 12.

The optional modular encoding layer applies only to explicitly chosen finite-ring color-state codes. It is not a metric of perceptual color. Arbitrary RGB arithmetic need not be modular.

The proposed formulation does not claim scientific priority, an empirical advantage in color harmony, or a new CIE-style color space. The user of the representation must declare the state-sharing structure rather than assume it can be recovered from a single rendered image. See the original foundational draft and references for further discussion.

Review clarification: joint counts N are nonnegative integer coefficients (or their embedding in characteristic zero); over a positive-characteristic field counts may collapse modulo the characteristic and must not be read as occurrence counts. The site and label sets are nonempty, with W(empty)=0 for removed supports. The factor set is finite; an empty factor product has one state and zero declared cost.

Accounting principle: declare all varying shared inputs affecting the colors, including common clocks, random seeds and correlated local states, or hold them fixed as comparison context. Do not treat general dependence laws or conditional samplers as free shared information.
