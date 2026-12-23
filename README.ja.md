# 色共有幾何

ATG Color — 基礎体系案 v0.1-F

[English](README.md) / [基礎体系の定義](docs/FOUNDATIONS.ja.md)

色の生成に使われる状態と、それが共有される範囲を記述する有限の色表現体系です。見た目が同じ色でも、独立に選択された色と、周囲と共通の状態から生成された色を区別します。

![初稿の有限色共有実験](results/initial-example.png)

共有状態を各地点固有の色へ写し、共有範囲の凸包の半周長と状態情報容量の積を、明示的な構成の費用とします。既存のRGBやOKLabを置き換えるものではありません。

## 検証例

- 3材質4色：各材質の色頻度が完全に同じでも、共有型4組・独立型64組。
- 3地点2色：すべての2地点の色分布が一致しても、3地点の結合色分布が異なる反例。
- 同じ結合色分布を実現する二つの共有構成：辺長3・4・5の三角形で費用9対12。
- 凸包内部に同じ共有状態を受ける地点を追加しても幾何費用は不変。
- 通常の共有状態とLUTでも同じ表示色を生成できる。

再現手順は[英語README](README.md#reproduce)。Leanは有限例を検査しており、原論文の一般定理や美しさを証明するものではありません。

本稿の範囲は色の生成構造です。色調和、知覚的優位、処理速度、新規性は未証明。実験的な定義と再現例を提示します。[参照文献](docs/REFERENCES.md)。

ゲーム素材、原典PDF、私的計測データは公開対象外。再利用を許諾するライセンスは未指定です。

## 三次元・任意次元への拡張

[v0.1-F3D 基礎体系案](docs/FOUNDATIONS_3D.ja.md)では、半周長を正規化平均幅へ一般化します。二次元版を包含し、三次元の合成立体の数値検査を `python3 verify_3d.py` で再現できます。[初稿のタグ](https://github.com/sejiseji/color-sharing-geometry/tree/v0.1-F)はそのままです。

## 色応答による縮約と色空間別の応答幅

[v0.1-FR 研究稿](docs/FOUNDATIONS_RESPONSE.ja.md)では、色が実際に変化する支持と応答の同値類を定義します。単射な色座標変換に対する不変性を一般命題としてLeanで証明し、色距離別の応答幅の曲線を提案します。新しい表色系や知覚的優位を主張するものではありません。

```sh
lean Response.lean
python3 verify_response.py
python3 verify_color_spaces.py
```

## 共有構造の演算
[v0.1-FO1: 独立合成と同期結合](docs/OPERATIONS.ja.md)では、直積と対角制限を区別し、重なる支持の幅の不等式を導出します。`lean Operations.lean` と `python3 verify_operations.py` で検証を再現できます。

[v0.1-FO2: 制限・分割・復元条件](docs/RESTRICTION.ja.md)では、局所応答とその結合分布を厳密に保存できる独立分割の条件を定義し、正確な分割の費用上界を導出します。`lean Restriction.lean` と `python3 verify_restriction.py` で再現できます。

[v0.1-FP: 部分同期](docs/PARTIAL_SYNC.ja.md) は、共通色調と局所色状態を分離する演算です。

[v0.1-FL: 演算法則](docs/LAWS.ja.md) は、互換性の関係合成・射影と成立しない法則を整理します。

[v0.1-FA: 距離・近似](docs/APPROXIMATION.ja.md) は、共有範囲と状態の近似に対する最大誤差契約を定めます。

[v0.1-FOPT: 最適化](docs/OPTIMIZATION.ja.md) は、固定一因子・代表ラベル型で最大誤差制約下の最小宣言費用を導出します。

[v0.1-FE: 限定実証](docs/EVALUATION.ja.md) は、公開実測色票2系統で従来方式と同じ色差制約の比較を行い、改善がない条件や新規性の限界も記録します。
