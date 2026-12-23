# Color Sharing Geometry

ATG Color — foundational research draft v0.1-F

[日本語](README.ja.md) · [Foundations (English)](docs/FOUNDATIONS.md) · [基礎体系](docs/FOUNDATIONS.ja.md)

A finite representation of **how colors are generated together**. A rendered color does not reveal whether it was selected independently or decoded from a state shared with other locations. The representation preserves that distinction explicitly and associates a geometric cost with sharing.

![Synthetic four-state color-sharing example](results/initial-example.png)

## Definition

Fix a finite set of color sites with planar positions and local allowed display colors. Each factor has a finite state alphabet of size q and a support S of sites sharing its state. A site decodes its incident states through its own color map, so different materials may have different colors even when they share a state.

The explicit shared-label construction has cost

`G = sum_e half_perimeter(convex_hull(S_e)) * log2(q_e)`.

This is inspired by arithmetic tensor geometry (ATG). It measures the declared sharing structure in distance × bits, not color difference, memory, runtime, electricity, or aesthetic preference.

## Finite examples

| Example | Result |
| --- | --- |
| Three materials, four colors | Same per-material color frequencies, but 4 shared-state combinations vs 64 independent combinations |
| Three binary colors with XOR | All pairwise color distributions match the independent model; the three-way color distribution differs |
| Same three-way output, different sharing | Two explicit constructions cost 9 and 12 on a 3–4–5 triangle |
| Additional site inside a shared support's convex hull | Geometric cost does not increase |
| Ordinary shared-state LUT | Identical displayed colors; no claim of rendering superiority |

The examples establish distinctions between individual colors, joint color distributions, and declared generative structure. They are synthetic demonstrations, not empirical evidence of visual quality.

## Reproduce

Requires Python 3 (standard library only) and Lean 4.19.0 (via the pinned `lean-toolchain`).

```sh
python3 experiment.py
python3 optimize_groups.py
python3 reproduce_foundations.py
lean ColorChecks.lean
lean Foundations.lean
```

The Python scripts reproduce finite counts, geometric costs and optional modular encoding examples. Lean verifies specific finite cases, including a counterexample to pairwise sufficiency. It does **not** prove general Euclidean geometry, the ATG theorems, or perceptual claims.

## Scope

This is an experimental formulation of an augmented color-generation representation, not a new standard color space, color appearance model, or universally optimal palette algorithm. The exact novelty and empirical usefulness are unestablished. We retain arbitrary existing display-color coordinates and do not substitute p-adic distances for visual color differences. The optional arithmetic layer is relevant only when integer state codes are explicitly defined.

Related work: [references and limitations](docs/REFERENCES.md).

This release contains only foundational definitions, synthetic examples and verification code. No game assets, source PDFs, or private measurement data are included. A reusable code/content license has not yet been specified.

## Three-dimensional extension

[v0.1-F3D: 3D and arbitrary-dimensional definition](docs/FOUNDATIONS_3D.md) extends the geometric cost using normalized mean width, preserving the original planar definition. Run `python3 verify_3d.py` for synthetic 3D examples. The [original v0.1-F tag](https://github.com/sejiseji/color-sharing-geometry/tree/v0.1-F) remains unchanged.

## Response reduction and color-space dependence

[v0.1-FR: response structure and color-space dependence](docs/FOUNDATIONS_RESPONSE.md) / [日本語の研究稿](docs/FOUNDATIONS_RESPONSE.ja.md) develops exact effective supports and label quotients, proves coordinate-map invariance under injectivity, and proposes a color-distance-dependent response-width profile. The synthetic comparison preserves the exact shared states while changing the distance used to measure response strength.

```sh
lean Response.lean
python3 verify_response.py
python3 verify_color_spaces.py
```

The new Lean file includes universal abstract results; continuous geometry and metric-specific perceptual claims remain outside its scope. Both earlier tags remain unchanged.

## Operations on sharing structure

[v0.1-FO1: independent composition and synchronization](docs/OPERATIONS.md) / [日本語](docs/OPERATIONS.ja.md) distinguishes lossless Cartesian composition from restriction to a common label and derives a width inequality for overlapping supports. It does not assert that synchronization preserves independent color distributions. Reproduce with `lean Operations.lean` and `python3 verify_operations.py`.

## Restrictions and independent splitting

[v0.1-FO2: restrictions, splitting and reconstruction](docs/RESTRICTION.md) / [日本語](docs/RESTRICTION.ja.md) gives conditions for preserving complete regional color responses and their joint law, and a geometric price bound for exact independent splitting. Reproduce with `lean Restriction.lean` and `python3 verify_restriction.py`. All prior tags are retained.

## Roadmap 4: Partial synchronization

[v0.1-FP: common and local state](docs/PARTIAL_SYNC.md) / [日本語](docs/PARTIAL_SYNC.ja.md). Reproduce: `lean PartialSync.lean`, `python3 verify_partial_sync.py`.

## Roadmap 5: Laws

[v0.1-FL: compatibility laws](docs/LAWS.md) / [日本語](docs/LAWS.ja.md). `lean Laws.lean`, `python3 verify_laws.py`.

## Roadmap 6: Approximate sharing

[v0.1-FA: metric-bounded approximation](docs/APPROXIMATION.md) / [日本語](docs/APPROXIMATION.ja.md). `lean Approximation.lean`, `python3 verify_approximation.py`.

## Roadmap 7: Optimization

[v0.1-FOPT: fixed-family exact optimization](docs/OPTIMIZATION.md) / [日本語](docs/OPTIMIZATION.ja.md). `lean Optimization.lean`, `python3 verify_optimization.py`.

## Roadmap 8: Initial measured-data evaluation

[v0.1-FE: ColorChecker response benchmark](docs/EVALUATION.md) / [日本語](docs/EVALUATION.ja.md). Two measured reflectance datasets, prescribed illumination, matched color-error constraints, comparison to a conventional codebook and no-geometry preprocessing. Negative results and transfer limitations are included. `python3 benchmark_colorchecker.py --sources /tmp/csg-sources --download`.
