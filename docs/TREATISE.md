# Color Sharing Geometry: consolidated foundations

v0.2-R / 2026-12-23. [Full Japanese integrated specification](TREATISE.ja.md).

## Contents
1. [Prerequisites and scope](#1-prerequisites-and-scope)
2. [Definitions](#2-definitions)
3. [Operations](#3-operations)
4. [Distances and approximation](#4-distances-and-approximation)
5. [Optimization](#5-optimization)
6. [Verification and limits](#6-verification-and-limits)
7. [Detailed chapters](#7-detailed-chapters)

## 1. Prerequisites and scope

The reader needs finite sets, functions, equivalence relations, Cartesian products, elementary probability, inner products, convex hulls and metrics; the count-tensor and width formulations also use tensor products and expectation. The theory describes declared information-sharing structure underlying colors rather than a new color appearance model.

Use a finite nonempty set of sites and nonempty finite factor alphabets. The factor set is finite; the empty product is a single state. All varying inputs shared by several sites must be declared or treated as fixed comparison context, including common clocks and random seeds. Correlated local state laws and conditional random samplers require explicit dependence and independent cost accounting; they must not smuggle in cost-free shared information. Separate exact response preservation, preservation of the joint probability law, and preservation of the declared construction.

## 2. Definitions

A site x has position p(x) in finite-dimensional Euclidean space, and a local color map C_x(z)=f_x(z_x) on its incident factor labels. Each factor e declares support S_e, alphabet L_e, and q_e=|L_e|. The foundational state space is their independent product. N(c) is the nonnegative integer count of full inputs producing joint color c; over positive-characteristic fields coefficients can collapse, so do not read them as counts. For uniform product sampling, normalize by the number of inputs; for other laws keep explicit probabilities.

W(S) is normalized mean width of the convex hull of the positions, namely expected projection width divided by E|U_1| for a uniform unit direction U. Empty and singleton supports have width zero, a segment has its length, a planar convex hull has its half-perimeter. It is monotone under inclusion and invariant under isometric embedding and rigid motion. Declare G=sum W(S_e) log2 q_e. This is length times state capacity, not physical communication, memory or entropy.

Effective support E_e contains sites whose color changes on altering e while all other inputs are fixed. The response signature over every site and other-axis assignment identifies exact label classes, of count r_e. Reducing to these representatives and using original class weights preserves outputs and their distribution. For fixed original factor axes the reduced declaration has cost at most G. Injective coordinate conversion preserves effective supports and response classes.

## 3. Operations

Independent composition forms Cartesian products; synchronized composition restricts the two axes to a common label. Diagonal color evaluations are exact on that restricted domain but do not generally preserve a formerly independent output law. For overlapping supports, W(S union T)+W(S intersection T)<=W(S)+W(T). Aspect of the probability law must be separately specified: conditioning independent nonuniform p and q on the diagonal requires positive mass and gives weights proportional to p(z)q(z).

Site and state restrictions commute for fixed choices. Independent splitting preserves the set of regional signatures iff their joint image is their Cartesian product; it preserves the joint signature law iff the regional signatures are mutually independent. A deterministic common label is constant on the positive-support bipartite components, with independent conditional residuals only if the conditional law factors. A partial synchronization can have common and local independent axes. Retain explicit sampling structure.

Compatibility relation composition is associative, has a diagonal identity and distributes over union. It is not generally commutative or distributive over intersection. Projection does not preserve intersection. A joint compatibility relation is not a probability law or an actual generating network; do not infer causality or free elimination of shared state.

## 4. Distances and approximation

Choose a metric d_x and define D_S(a,b) as the maximum distance between outputs on retained sites over all other-axis assignments. Define the response diameter Delta_e(x) similarly. Fixed positive threshold response widths depend on the chosen metric; they need not be invariant under a change of metric. Tolerances are nonnegative. The normalized threshold integral is an instance of a finite Choquet integral, not a new operation; maximum normalization is not monotone in absolute responses. An unnormalized layer integral records absolute scale separately.

Approximate label equality is not transitive. Choose actual representatives Q and a mapping into them, with maximum error epsilon at retained sites. Omitted sites have fixed representatives of worst error tau. The one-factor bound is max(tau,epsilon); uniform bounds across axes accumulate by the triangle inequality. Weighted representative sampling gives a coupling, not exact preservation of color distributions.

## 5. Optimization

For the single-factor family with fixed original representative candidates and an error limit epsilon, the mandatory set M consists of sites whose best constant-label worst error exceeds epsilon. All feasible supports contain M; choosing M relaxes the cover and cannot increase the width. The minimum declared cost in that family is W(M) log2 k*, where k* is the minimum representative cover number on M. If W(M)=0, minimum center count is a tie-break. The selection is a standard set-cover problem, not a novel universal optimizer.

A two-factor synthetic witness shows why the higher-level geometric problem can differ: at positions 0,1,11, the outer sites require their respective bits and the center reads (a,b). With L1 error <=1, retaining only a or only b at the center has the same color error, but costs 1 or 10. Moving the center to 10 reverses the choice. This is a finite construction, not empirical visual superiority. A local singleton's storage is not zero just because its sharing width is zero.

## 6. Verification and limits

Universal abstract Lean proofs are distinct from finite Lean/Python checks and analytic arguments about real geometry, distances and integrals. Independent exhaustive optimization checks cover 480 cases and 23,777 center sets; independent conditional-law reconstruction covers 3,364 finite tables. All run with the documented verifier. The measured-reflectance benchmark's 36 cases are repeated conditions, not independent observations. Every cost reduction in the ten improved cases sacrifices mean deltaE76; the conventional matched prepass gives the same choices. The 5-nm numerical sensitivity and cross-measurement evaluation are documented. Neither scientific priority, a new standard color space, computation benefit, nor perceptual preference is established.

## 7. Detailed chapters

- [Foundations](FOUNDATIONS.md), [finite-dimensional extension](FOUNDATIONS_3D.md)
- [Response structure](FOUNDATIONS_RESPONSE.md)
- [Composition](OPERATIONS.md), [restriction and splitting](RESTRICTION.md), [partial synchronization](PARTIAL_SYNC.md), [laws](LAWS.md)
- [Approximation](APPROXIMATION.md), [optimization](OPTIMIZATION.md)
- [Evaluation](EVALUATION.md), [references](REFERENCES.md), [review record (Japanese)](REVIEW.ja.md)
