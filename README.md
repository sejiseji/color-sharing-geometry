# Color Sharing Geometry

The sea, sand, and foam may have different displayed colors while sharing the information that makes them change. Color Sharing Geometry is a finite-state representation of **which sites share which color-generating inputs**. It uses an ATG-inspired normalized mean width to define a geometric cost of declared sharing structures.

Consolidated foundation: **v0.2-R** / Complex-factor extension: **v0.3-C6** / [日本語](README.ja.md)

**[Watch videos and view diagrams in your browser](https://sejiseji.github.io/color-sharing-geometry/index.en.html)**

[![Original game prototype: looping GIF from actual Godot footage](docs/media/watch/coast-normal-loop.gif)](https://sejiseji.github.io/color-sharing-geometry/index.en.html#watch)

*A four-second looping GIF from actual footage of the original game prototype: sand, sea and foam change color as dusk approaches. Select the image to open the video page.*

**[Watch the normal and horizon camera videos (24 s each, silent)](https://sejiseji.github.io/color-sharing-geometry/index.en.html#watch)**

[Overview](#overview) | [Definitions](#definitions) | [Evidence and limits](#evidence-and-limits) | [Game example](#game-example) | [Reproduction](#reproduction)

<!-- research-presentation-summary -->

## Research at a glance

**Share the inputs that produce colors, not the colors themselves.**

| Evidence and scope | Details |
|---|---|
| Evidence and conditions | Declared cost decreased in 10 of 36 illumination conditions; mean color error worsened in all 10. [Fixed evidence](https://github.com/sejiseji/color-sharing-geometry/blob/196b60d4f0dde722f52e904b6134f17831f16417/docs/EVALUATION.md) |
| Scope | Geometric cost is not runtime or memory. A new color standard, universal speedup and physical superiority are not established. |

[![Shared computation concept diagram](docs/presentation/overview-en.svg)](https://sejiseji.github.io/color-sharing-geometry/index.en.html#research-model)

*Concept diagram: decode different materials separately; define declared geometric cost from supports and state counts.*

[Explore the figures and results](https://sejiseji.github.io/color-sharing-geometry/index.en.html#watch) · [Evidence and limitations](https://sejiseji.github.io/color-sharing-geometry/index.en.html#evidence) · [Definitions and structure](https://sejiseji.github.io/color-sharing-geometry/index.en.html#definitions)

[Presentation design reference](docs/PRESENTATION-DESIGN.md)


<!-- /research-presentation-summary -->

## January 3, 2027 formal and finite research supplements

[Cross-series research map: exact sharing, observations, error certificates, dynamic change and costs](research-cross-series-20270103/README.md).

[Reproduce the entire selected Lean proof set, hashes and axiom checks](formal/verification-20270103/README.md).

**Affine color-cell supplement:** [26 Lean theorem declarations for exact mixing, clamp certificates and nonlinear gamma/quantization counterexamples](formal/affine-cell-20270103/REPORT.en.md).

**Common finite-direction cost supplement:** [Exact gap–overlap decomposition, 15 Lean theorems, sampled-strip counterexample](formal/finite-direction-cost-20270103/README.md).

**Formal reinforcement (2027-01-03):** [certified integer color-code thresholds (10 Lean theorems, independent checks and negative performance result)](formal/certified-threshold-20270103/REPORT.md). No optimizer replacement.

## Overview

A local color map at each site or material converts shared states into displayed colors. The shared inputs, not necessarily the displayed colors, are common.

![Figure 1: Shared state and material-specific color maps. Illustrative swatches above an actual Godot coastal frame.](docs/media/01-shared-state-en.png)

The model explicitly declares sites, finite-label factors, their supports (receiving sites), and local color maps. The cost of shared factors uses normalized mean width and label-distinguishing capacity (bits). This geometric cost is not elapsed time or storage size.

[Consolidated foundation: definitions, proofs and prerequisites](docs/TREATISE.md)

## Definitions

![Figure 2: Map of consolidated foundation v0.2-R and complex-factor extension v0.3-C1–C6.](docs/media/02-definition-map-en.png)

All detailed notes are linked directly below. The short labels are suffixes of historical versions, not new theorem numbers. Earlier notes, tags and indexes are preserved.

### Foundations

| Version | Topic |
| --- | --- |
| F | [Foundations](docs/FOUNDATIONS.md): factors, supports, local color maps and cost |
| F3D | [Geometry in arbitrary dimension](docs/FOUNDATIONS_3D.md): normalized mean width |
| FR | [Color-response reduction](docs/FOUNDATIONS_RESPONSE.md): effective support and response equivalence |
| FO1 | [Independent composition and synchronization](docs/OPERATIONS.md): product and diagonal restriction |
| FO2 | [Restriction, splitting and recovery](docs/RESTRICTION.md): conditions for restricting sites and states |
| FP | [Partial synchronization](docs/PARTIAL_SYNC.md): shared and local states |
| FL | [Operation laws](docs/LAWS.md): compatibility relation composition |
| FA | [Color distance and approximation](docs/APPROXIMATION.md): tolerances and bounds |
| FOPT | [Shared-cost optimization](docs/OPTIMIZATION.md): fixed-factor representative-label search |
| FE | [Limited measured-reflectance evaluation](docs/EVALUATION.md): color patches and illuminants |
| FE1 | [Review additions and sensitivity checks](docs/EVALUATION.md#review-trade-offs-and-spectral-sensitivity): cost–error trade-offs |

### Complex-factor extension

This extension uses complex numbers as latent coordinates while retaining finite states, local color decoding and declared geometric cost. They are not a standard color space, physical waves, or probability amplitudes. The English summaries and the full Japanese chapters are available directly below.

| Version | Topic |
| --- | --- |
| C1 | Finite complex states and recovery of the original model — [summary](docs/COMPLEX_INDEX.md#1-base) / [full Japanese note](docs/COMPLEX_BASE.ja.md) |
| C2 | Phase, intensity decoding and interior sites — [summary](docs/COMPLEX_INDEX.md#2-phase) / [full Japanese note](docs/COMPLEX_PHASE.ja.md) |
| C3 | Composition and three-reference reconstruction — [summary](docs/COMPLEX_INDEX.md#3-operations) / [full Japanese note](docs/COMPLEX_OPERATIONS.ja.md) |
| C4 | Finite phase and error bounds — [summary](docs/COMPLEX_INDEX.md#4-bounds) / [full Japanese note](docs/COMPLEX_BOUNDS.ja.md) |
| C5 | Multiple-phase-factor finite optimization — [summary](docs/COMPLEX_INDEX.md#5-optimization) / [full Japanese note](docs/COMPLEX_OPTIMIZATION.ja.md) |
| C6 | Comparison with equivalent real pairs — [summary](docs/COMPLEX_INDEX.md#6-matched-representation-comparison) / [full Japanese note](docs/COMPLEX_COMPARISON.ja.md) |

[Original English extension index](docs/COMPLEX_INDEX.md)

## Evidence and limits

![Figure 3: Geometric cost counterexample, 36 reflectance-based conditions and real-pair comparison.](docs/media/03-evidence-limits-en.png)

- **Geometric cost:** equivalent joint color outputs can have different declared factorization costs. Neither example claims global minimality.
- **Illuminant calculations from measured reflectances:** 10 of 36 conditions reduced declared cost; all ten worsened mean color difference.
- **Complex notation:** 6,144 color-channel calculations from matched real-pair and complex models agree within floating-point rounding. No advantage from complex notation alone is established.

A new standard color space, perceptual superiority, scientific priority and general speedups are not established. Verification consists of internal multi-agent audits, finite formal checks and specified numerical experiments; it is not external expert peer review or a formal proof of general ATG.

[Detailed verification and limits](docs/TREATISE.md#6-verification-and-limits) | [Measured-reflectance evaluation](docs/EVALUATION.md) | [Review and corrections (Japanese)](docs/REVIEW.ja.md) | [References](docs/REFERENCES.md) | [Figure sources and regeneration](docs/media/SOURCES.md)

## Game example

An original game prototype changes the color palette of a harbor town from day to dusk. Sun elevation and cloud cover are common inputs; sea, sand and foam respond separately. This is an application example, not an additional mathematical result or geometric-cost optimization.

[![Original game prototype: horizon camera still from actual Godot footage](docs/media/watch/coast-horizon-preview.jpg)](https://sejiseji.github.io/color-sharing-geometry/index.en.html#watch)

*The horizon camera shows how sky and distant sea respond along the same timeline.*

[Watch both videos on the viewing page](https://sejiseji.github.io/color-sharing-geometry/index.en.html#watch) | [Implementation notes and Godot source](examples/kamito-weather/README.md) | [Actual coast video (24s)](examples/kamito-weather/media/coast-normal.mp4) | [Actual horizon video (24s)](examples/kamito-weather/media/coast-horizon.mp4)

## Reproduction

Python 3.8+ (standard library, without -O); Lean 4.19.0.

```sh
python3 verify_all.py
python3 verify_all.py --download
```

The second command retrieves hash-pinned public spectral inputs and checks both integration step sizes. Use `--sources <dir>` for a local source copy or `--lean <path>` for the Lean executable. The first command clearly reports a skip of the measured-data benchmark. Checks run in an isolated copy and compare published JSON with specified numeric tolerances.

[Verification script](verify_all.py) | [Published numerical results](results/) | [Figure generation code](docs/media/generate.swift)

No reusable code/content license has yet been specified. Raw third-party spectra, game assets and private measurements are not distributed.
