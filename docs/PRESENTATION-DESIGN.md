# Presentation design / 資料の視覚設計

Design reference (not scientific evidence): [Nagoya University Center for the Studies of Higher Education, 研究を視覚に伝える 学術情報デザインの基礎［増補改訂版］](https://web.cshe.nagoya-u.ac.jp/publication/handbook/img/design_fundation.pdf), especially the chapters on layout, visuals, figures and slides (printed pp. 10–52).

- Arrange a principal result next to the corresponding claim, test conditions and scope. Leave the detailed definitions, source links, and counterexamples intact.
- Use aligned columns and spacing rather than repeated decorative borders. The heading hierarchy and figure captions are consistent; mobile reading order is claim, evidence, then the corresponding result.
- Use a restrained topic accent, light background and a distinct warning cue. Meaning is explicit in text, not color alone. Figures and videos retain their original aspect ratio and bytes; no data have been recolored or changed.
- The additional three-step illustration is a conceptual explanation and not a new experiment. All quantitative claims refer to the existing evidence. No endorsement by Nagoya University is implied.

資料の構成・視覚表現のみの改訂です。上記手引きの原則をWeb閲覧向けに翻案し、主要な結果のそばに結論・条件・限界を置きます。既存の図表・動画・測定値・原典へのリンクは保存し、概念図と実測を区別します。

`python3 docs/presentation.py` applies the presentation layer to generated pages; where present, `build-site.py` invokes it at the end. The source of the compact overview is `docs/presentation-data.json`.

Representative motion is displayed as a short looping GIF derived from the original published video; the original MP4 stays available on click and in the embedded player. Reduced-motion preferences show the original still poster instead.
代表動画は原版から作った抜粋GIFで自動ループし、クリック・展開で元MP4を再生できます。
