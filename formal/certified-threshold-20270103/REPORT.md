# CSG-R3: Certified threshold decisions for quantized color-code distance

**Conclusion: in integer RGB-code squared distance, a guaranteed bin-error interval and exact fallback for ambiguous queries preserve the threshold decision exactly.** This strengthens the existing representative-selection contract, not a new color space or perceptual difference guarantee. The direct distance and exact pair cache are faster in the measured case; this approach is not adopted as an optimization.

## Definition and formal proof

For integer components a,b and positive bin width s, use x=s⌊a/s⌋, y=s⌊b/s⌋, r=s−1, so a∈[x,x+r] and b∈[y,y+r].
For each channel, max(0,|x−y|−r) ≤ |a−b| ≤ |x−y|+r. All quantities are nonnegative, so squaring and summing gives L≤D²≤U.
For squared threshold T=ε², accept if U≤T, reject if L>T, and otherwise compute the exact D²≤T. Equality belongs to acceptance. This decision agrees with the integer squared-distance comparison for all stated inputs. Identical per-site predicates preserve feasibility and minimum representative-set size, not nearest-center ordering or ties.

The Lean 4.19.0 standard-library source CertifiedThreshold.lean actually compiled. It proves component bounds, squaring and RGB aggregation, certified decisions, floor-bin construction, all-site feasibility and a counterexample. Main proof dependencies are standard propext, Classical.choice, Quot.sound or none; no custom axioms, sorry or admit. Float, nonlinear gamma, ΔE and arbitrary metric embeddings are outside scope.

## Evidence and negative results

Fixed seeds, exact integer arithmetic, Python standard library.
- 393,216 one-channel pairs (six bin widths × 256²) satisfied interval bounds.
- 89,999 RGB threshold queries (21,174 accept, 22,017 reject, 46,808 exact fallback) all matched the direct result. Naive bin-representative comparisons made 22,006 errors.
- 400 artificial palette cases (80 tables × five thresholds) gave identical mandatory sites and minimum feasible representative sets. Preserve exact comparison for distance rankings.
- Counterexample: RGB (0,0,0) and (7,7,7), bin width 8, same representative but exact squared distance 147; threshold zero produces false acceptance.
- 35,000 queries, 32 colors, five-run median: direct 11.80 ms, exact pair cache 2.30 ms, certified bucket cache 22.32 ms; 3,370 exact fallbacks. All results identical. Includes cache construction and key computation. Timing is machine dependent; no adoption or speed superiority claimed.

## Attribution and scope

R3 took inspiration from OpenAI/math pinned a2bbc6fd79ca59f967fa6599169d1e688ca75185, results 094 and 089 concerning distorted finite metric embeddings. The additional result here is elementary integer interval arithmetic, not an application or reproof of those embedding theorems. We acknowledge and respect the prior work. [094](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Subpolynomial-dimension-reduction-in-Lp-September-23-2026/paper.pdf) · [089](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/paper.pdf).

## Independent review and reproduction
Separate review: 14 bin widths, 92,091 bin pairs, 243,336 threshold decisions, 2,100 cover cases; zero false accepts/rejects. The final partial bin has a conservative but looser bound. Ranking counterexample (query 7, candidates 1/8 in one channel, width 8, squared threshold 36): exact squared distances 36/1, representative distances 0/64. Certified threshold equality is not ranking equality. Any public API must check s>0, integer three-channel inputs and declared code range. [Independent review](independent-review.md).

```sh
lean CertifiedThreshold.lean  # Lean 4.19.0
python3 audit_threshold.py
python3 independent-oracle.py
```
