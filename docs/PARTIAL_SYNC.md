# 4. Partial synchronization (v0.1-FP)
[Japanese manuscript](PARTIAL_SYNC.ja.md). Given two regional response labels (k,u) and (k,v), share k across their union and retain independent local axes u and v. The compatible pairs are precisely those agreeing on k; a one-state k gives independence, while singleton private alphabets give full synchronization.

For independent uniform product labels, the declared cost is W(A union B) log2 |K| + W(A) log2 |U| + W(B) log2 |V|. Packing all labels into one global factor has weakly greater cost by width monotonicity. In the example with widths 2, 2, and 10 m, one common and two private bits reduce 30 to 14 while preserving eight response patterns and their probabilities. Independent 4-state regional factors would generate sixteen patterns and fail exactness.

For arbitrary finite response laws, the connected components of the bipartite positive-probability support graph give the finest deterministic common label, a known Gács–Körner construction. Every label determined from either region is constant along edges and paths. If responses are conditionally independent within each component, a shared component label and independent conditional sampling reproduce the law; connected dependent examples are obstructions. This does not rule out other stochastic latent-variable models. Costs of conditional random samplers with nonuniform or variable-sized alphabets need separate accounting.

PartialSync.lean proves compatibility and path invariance abstractly. verify_partial_sync.py checks 1,364 binary response tables and illustrative examples. The continuous width bound is an analytic derivation; novelty of the color/geometric combination is not established. See [Assisted Common Information](https://arxiv.org/abs/1002.1916).

Erratum (v0.1-FE1): the initial FP result JSON mistakenly recorded the independent 4-by-4 cost as 4. The correct value is 2 log2 4 + 2 log2 4 = 8, now computed rather than hardcoded. The partial synchronization cost 30 to 14 is unchanged. The original tag is retained for historical traceability.

Review clarification: use only positive-marginal-mass vertices in the bipartite support graph. The finest common label is determined almost surely on positive support; zero-probability labels do not have unique assigned values.

Independent review additionally reconstructs the conditional product laws using exact rational arithmetic and a separate union-find implementation on 1,364 binary and 2,000 seeded ternary tables; all decisions agree (verify_partial_sync_independent.py).

Accounting principle: declare all varying shared inputs affecting the colors, including common clocks, random seeds and correlated local states, or hold them fixed as comparison context. Do not treat general dependence laws or conditional samplers as free shared information.
