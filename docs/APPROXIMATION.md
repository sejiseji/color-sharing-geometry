# 6. Metric-bounded approximate sharing (v0.1-FA)
[Japanese manuscript](APPROXIMATION.ja.md). On retained sites S, define the response pseudometric D_S as the maximum metric distance over every site and other-factor assignment. Use explicitly chosen representative labels Q and mapping h with D_S(a,h(a)) <= epsilon. Tolerance is not transitive; do not quotient by approximate equality. Each omitted site's fixed representative must have worst-case response error <= tau over every original state and context.

The declared cost is W(S) log2 |Q|. The one-factor pointwise error is at most max(tau,epsilon); uniform axis bounds accumulate by the triangle inequality under sequential replacements. Sampling the same original label and using its mapped representative defines an explicit coupling, preserving representative weights rather than promising exact output law.

In a four-site neutral grayscale-code example, two retained sites and two representatives reduce cost 26 to 2 with maximum error four code values. Approximation.lean proves integer-valued abstract bounds and the nontransitivity example. verify_approximation.py checks the synthetic example and 1,296 two-axis tables/replacement combinations. These are metric guarantees under the declared model, not evidence of perceptual preference.

Review clarification: tolerances tau and epsilon are nonnegative; finite original alphabets are nonempty. The maximum response distance on an empty support is zero. The numerical optimizer only supports nonempty planar site sets, not arbitrary-dimensional numerical mean width.
