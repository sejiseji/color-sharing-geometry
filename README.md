# Color Sharing Geometry

A finite-state representation of which sites share information used to generate their colors. It employs the ATG-inspired normalized mean width as a declared geometric cost, without replacing existing color spaces.

Current consolidated review revision: **v0.2-R** / [日本語](README.ja.md)

## Read

- [Foundations, operations and index](docs/TREATISE.md) — the integrated specification, prerequisites, definitions and verification boundaries.
- [Review and corrections](docs/REVIEW.ja.md) — Japanese review log; an internal multi-agent audit, not peer review by an external journal.
- [Measured-reflectance evaluation and limitations](docs/EVALUATION.md)
- [References](docs/REFERENCES.md)

Earlier detailed notes and version tags are preserved.

## Reproduce

Python 3.8+ (standard library, without -O); Lean 4.19.0.

```sh
python3 verify_all.py
python3 verify_all.py --download
```

The second command retrieves hash-pinned public spectral inputs and checks both integration step sizes. Use `--sources <dir>` for a local source copy or `--lean <path>` for the Lean executable. The first command clearly reports a skip of the measured-data benchmark. Checks run in an isolated copy and compare published JSON with specified numeric tolerances.

Neither perceptual superiority nor scientific priority is established. Raw third-party spectra, game assets and private measurements are not distributed. No reusable code/content license has yet been specified.

## Extension
[Complex-valued factors: index and scope](docs/COMPLEX_INDEX.md) / [日本語](docs/COMPLEX_INDEX.ja.md). The consolidated finite real-valued foundation remains unchanged.

## Game implementation example
[Harbor-town weather palette, source and actual game videos](examples/kamito-weather/README.md). An applied illustration of shared states and material responses, not an additional mathematical result.
