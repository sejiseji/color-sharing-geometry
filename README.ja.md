# 色共有幾何（Color Sharing Geometry）

海・砂・泡などの表示色は異なっていても、それらを変化させる情報を共有できます。色共有幾何は、**どの地点が何の生成情報を共有しているか**を記述する有限状態の研究体系です。ATGに由来する正規化平均幅を用いて、宣言した共有構造の幾何費用を定義します。

統合基礎体系：**v0.2-R** ／ 複素因子拡張：**v0.3-C6** ／ [English](README.md)

**[動画・図解をブラウザで見る](https://sejiseji.github.io/color-sharing-geometry/)**

[![自作ゲームの海岸：Godot実動画から作ったループGIF](docs/media/watch/coast-normal-loop.gif)](https://sejiseji.github.io/color-sharing-geometry/#watch)

*自作ゲームの実動画より。夕暮れに向けて砂・海・泡の色調が変化する約4秒のループGIFです。画像をクリックすると動画視聴ページを開きます。*

**[通常画角・水平線の動画を視聴（各24秒・無音）](https://sejiseji.github.io/color-sharing-geometry/#watch)**

[考え方と図解](#考え方と図解) ｜ [定義体系](#定義体系) ｜ [検証と限界](#検証と限界) ｜ [ゲーム実装例](#ゲーム実装例) ｜ [再現方法](#再現方法)

<!-- research-presentation-summary -->

## 研究の要点

**色は共有しなくても、色を生む入力は共有できる。**

| 確認したこと・限界 | 内容 |
|---|---|
| 証左・条件 | 照明計算36条件中10条件で宣言費用が低下。ただし10条件すべてで平均色差は悪化した。 [固定版の証左](https://github.com/sejiseji/color-sharing-geometry/blob/196b60d4f0dde722f52e904b6134f17831f16417/docs/EVALUATION.ja.md) |
| 適用限界 | 幾何費用は実行時間・メモリではない。新表色系、一般高速化、物理的優位は未確立。 |

[![共有計算の概念図](docs/presentation/overview-ja.svg)](https://sejiseji.github.io/color-sharing-geometry/index.html#research-model)

*概念図：異なる材質の表示色は個別に復号する。支持と状態数から宣言幾何費用を定める。*

[図と動画を読む](https://sejiseji.github.io/color-sharing-geometry/index.html#watch) · [検証と限界](https://sejiseji.github.io/color-sharing-geometry/index.html#evidence) · [定義と構成](https://sejiseji.github.io/color-sharing-geometry/index.html#definitions)

[資料設計の方針・参考資料](docs/PRESENTATION-DESIGN.md)


<!-- /research-presentation-summary -->

## 2027-01-03 形式・有限検証の研究補足

[共有幾何6系列の横断研究マップ（同値・観測・近似・費用・変更）](research-cross-series-20270103/README.ja.md)。

[選択済みLean資料の一括再現・ソースハッシュ・公理監査](formal/verification-20270103/README.ja.md)。

**アフィン色セルの形式補足：** [Lean 26定理宣言・混合とクリップ条件・非線形変換の反例](formal/affine-cell-20270103/REPORT.ja.md)。

**共有費用の横断補足：** [有限方向の間隔・重なりの厳密分解、Lean 15定理、標本化の反例](formal/finite-direction-cost-20270103/README.ja.md)。

**形式検証の補強（2027-01-03）：** [整数色コードの距離閾値認証（Lean10定理・独立検査・速度の反例）](formal/certified-threshold-20270103/REPORT.ja.md)。既存代表選択の正しさを補強し、今回の方式は高速化には不採用。

## 考え方と図解

共通状態を各地点・材質の局所色写像で表示色に変換します。共有するのは色そのものではなく、色を決める入力です。

![図1：共通状態と材質別の色写像。色見本は概念図、下の海岸はGodot実画面。](docs/media/01-shared-state-ja.png)

基礎モデルでは、地点集合、有限ラベルを持つ因子、因子が届く地点（支持）、色写像を明示します。共有因子の費用は支持の正規化平均幅とラベルの識別容量（bit）から定めます。幾何費用は実行時間や記憶容量とは別の量です。

[統合基礎体系（定義・証明・前提）](docs/TREATISE.ja.md)

## 定義体系

![図2：統合基礎体系 v0.2-R と複素因子拡張 v0.3-C1〜C6 の見取り図。](docs/media/02-definition-map-ja.png)

以下から各詳細稿へ直接進めます。略号は既存の版名の末尾であり、新設の定理番号ではありません。詳細稿・旧版タグ・従来の索引も保持しています。

### 基礎体系

| 版名 | 内容 |
| --- | --- |
| F | [基礎定義](docs/FOUNDATIONS.ja.md)：共有因子・支持・色写像・費用 |
| F3D | [任意次元の幾何](docs/FOUNDATIONS_3D.ja.md)：正規化平均幅 |
| FR | [色応答による縮約](docs/FOUNDATIONS_RESPONSE.ja.md)：実効支持・応答同値 |
| FO1 | [独立合成と同期](docs/OPERATIONS.ja.md)：合成・対角制限 |
| FO2 | [制限・分割・復元](docs/RESTRICTION.ja.md)：地点・状態を制限する条件 |
| FP | [部分同期](docs/PARTIAL_SYNC.ja.md)：共通状態と局所状態 |
| FL | [演算法則](docs/LAWS.ja.md)：互換性関係の合成 |
| FA | [色距離と近似](docs/APPROXIMATION.ja.md)：許容誤差と上界 |
| FOPT | [共有費用の最適化](docs/OPTIMIZATION.ja.md)：固定因子・代表ラベルの探索 |
| FE | [実測反射率の限定実証](docs/EVALUATION.ja.md)：色票と照明条件の比較 |
| FE1 | [実証の査読補記・感度検査](docs/EVALUATION.ja.md#査読補記交換条件と感度)：費用と色差の交換条件 |

### 複素因子拡張

有限状態・局所色復号・宣言支持費用を維持しながら、複素数を潜在座標に用いる拡張です。標準表色系・物理波動・確率振幅とは区別します。

| 版名 | 内容 |
| --- | --- |
| C1 | [有限複素状態と旧体系の回収](docs/COMPLEX_BASE.ja.md) |
| C2 | [位相・強度復号・内点追加](docs/COMPLEX_PHASE.ja.md) |
| C3 | [合成演算と三参照復元](docs/COMPLEX_OPERATIONS.ja.md) |
| C4 | [有限位相と誤差上界](docs/COMPLEX_BOUNDS.ja.md) |
| C5 | [複数位相因子の有限最適化](docs/COMPLEX_OPTIMIZATION.ja.md) |
| C6 | [複素数と実数ペアの比較](docs/COMPLEX_COMPARISON.ja.md) |

[複素因子の従来索引](docs/COMPLEX_INDEX.ja.md)

## 検証と限界

![図3：幾何費用の反例、反射率に基づく36条件、複素形式と実数ペアの比較。](docs/media/03-evidence-limits-ja.png)

- **幾何費用**：同じ結合色出力でも、宣言した因子分解が異なると費用が異なる例があります。ただし一般の最小費用ではありません。
- **実測反射率からの照明計算**：36条件のうち10条件で宣言費用が減りましたが、10条件すべてで平均色差が悪化しました。
- **複素形式**：同じモデルを実数2成分で表現した場合と、6,144色チャンネル計算で丸めの範囲内で一致。複素化だけによる優位は確立していません。

新しい標準表色系、色調和、新規性、一般的な高速化を主張しません。検査は内部AIによる独立査読・有限例の形式検査・指定条件での数値計算で、公式の専門家査読や一般ATGの形式証明ではありません。

[検証と適用限界の詳細](docs/TREATISE.ja.md#6-検証と適用限界) ｜ [色票実証の詳細](docs/EVALUATION.ja.md) ｜ [内部査読と変更記録](docs/REVIEW.ja.md) ｜ [参考文献](docs/REFERENCES.md) ｜ [図の出典・再生成方法](docs/media/SOURCES.md)

## ゲーム実装例

自作ゲームの港町で、昼・夕暮れの色調を、太陽高度・雲量という共通入力と海・砂・泡などの材質別応答から変える実装例です。追加の数学的成果や幾何費用の最適化ではありません。

[![自作ゲームの水平線：Godot実動画の静止画](docs/media/watch/coast-horizon-preview.jpg)](https://sejiseji.github.io/color-sharing-geometry/#watch)

*水平線の画角でも、共通状態に沿った空と遠景の海の変化を確認できます。*

[2本の動画を視聴ページで再生](https://sejiseji.github.io/color-sharing-geometry/#watch) ｜ [実装の説明とGodotコード](examples/kamito-weather/README.ja.md) ｜ [通常画角の実動画（24秒）](examples/kamito-weather/media/coast-normal.mp4) ｜ [水平線の実動画（24秒）](examples/kamito-weather/media/coast-horizon.mp4)

## 再現方法

Python 3.8以上（標準ライブラリ、最適化オプション `-O` 不可）、Lean 4.19.0。

```sh
python3 verify_all.py
python3 verify_all.py --download
```

後者は公開分光データの固定版を取得し、SHA-256照合の上で実証・積分刻み感度まで検査します。取得済みの場合は `--sources <dir>`、Leanの実行場所を指定する場合は `--lean <path>` を使えます。前者で実測データ検査を省いた場合はSKIPと明示されます。元のファイルを変更せず一時コピーで再現します。

[検査スクリプト](verify_all.py) ｜ [公開済み数値結果](results/) ｜ [図の再生成コード](docs/media/generate.swift)

再利用ライセンス未指定。第三者の分光生データ、ゲーム素材、私的な計測データは収録していません。
