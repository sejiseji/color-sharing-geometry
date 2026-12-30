# Visual guides / 図解資料の出典

All six PNGs are authored diagrams produced from the publicly available main revision
[`b334e23ebb13dddb7d6d185c1673a60816d0a026`](https://github.com/sejiseji/color-sharing-geometry/tree/b334e23ebb13dddb7d6d185c1673a60816d0a026).
The consolidated foundation is [v0.2-R](https://github.com/sejiseji/color-sharing-geometry/tree/v0.2-R); the separately indexed complex-factor extension ends at [v0.3-C6](https://github.com/sejiseji/color-sharing-geometry/tree/v0.3-C6). The source frame from the original game prototype is included in the fixed public [example tag](https://github.com/sejiseji/color-sharing-geometry/tree/example-kamito-weather-v1), which resolves to the source revision above. No additional research results, third-party material, or unpublished game assets are introduced. Existing public-license status is unchanged.

| Figure (Japanese and English) | Sources within that revision | Scope |
| --- | --- | --- |
| 01 Shared state | [Foundations](../FOUNDATIONS.ja.md), [original game prototype](../../examples/kamito-weather/README.ja.md), [existing game frame](../../examples/kamito-weather/media/wet-sand-after.png) | Flow and swatches are conceptual. Actual game frame is resized without aspect-ratio change. |
| 02 Definition map | [Treatise](../TREATISE.ja.md), [complex-factor index](../COMPLEX_INDEX.ja.md) and their linked detailed notes | Historical suffixes are version labels, grouped for navigation; arrows are an overview, not a formal dependency proof. |
| 03 Evidence and limits | [Foundations §4 C](../FOUNDATIONS.ja.md), [measured-reflectance evaluation](../EVALUATION.ja.md), [summary JSON](../../results/colorchecker_summary.json), [complex comparison](../COMPLEX_COMPARISON.ja.md), [comparison JSON](../../results/complex_comparison.json) | Geometric cost example, 36 dependent cases from measured reflectance calculations and numerical real-pair comparison. Not performance or physical validation. |

## Recreate

Run with macOS Swift/AppKit from the repository root:

```sh
swift docs/media/generate.swift "$PWD" "$PWD/docs/media"
```

The source game frame is required. PNGs are 1200 pixels wide; system font rendering can vary by OS. The figures themselves contain no external assets and do not change the project's licensing status.
