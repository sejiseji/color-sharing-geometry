# 2027-01-03 形式検証補足の一括再現

**結果：対象3ファイル、明示定理宣言51件をLean 4.19.0で隔離コンパイルし、全件の公理依存を監査。** 依存は標準のpropext、Quot.sound、Classical.choiceまたはなし。補助補題・反例も数えており、新しい数学定理が同数あるという主張ではない。

| 対象ソース | 明示定理 |
|---|---:|
| [formal/affine-cell-20270103/AffineCell.lean](../../formal/affine-cell-20270103/AffineCell.lean) | 26 |
| [formal/certified-threshold-20270103/CertifiedThreshold.lean](../../formal/certified-threshold-20270103/CertifiedThreshold.lean) | 10 |
| [formal/finite-direction-cost-20270103/CrossCost.lean](../../formal/finite-direction-cost-20270103/CrossCost.lean) | 15 |

## 再現手順

Python 3標準ライブラリとLean 4.19.0（PATH上、または絶対パス指定）。リポジトリのルートで実行：

```sh
python3 formal/verification-20270103/audit_formal.py . formal/verification-20270103/proofs.json lean formal/verification-20270103/audit-results.json
```

指定ファイルを一時ディレクトリで依存順にコンパイルし、対応する行頭の明示的theorem宣言を別モジュールから全件監査する。保存済みソースハッシュ・宣言件数・公理一覧との照合も行う。ソースを変更しない。任意のLeanコードの完全な解析器・セキュリティスキャナではなく、今回の明示対象・対応構文に限定。未対応の宣言形式、警告、未解決依存、未証明、独自公理を検出した場合は拒否するよう保守的に設計した。信頼できる対象だけを実行すること。コンパイラ生成宣言や例、全既存証明・全実装・浮動小数・実機性能・物理モデルを網羅的に検証した意味ではない。

[対象一覧](proofs.json) ／ [全結果・SHA256・公理一覧](audit-results.json) ／ [検証コード](audit_formal.py)。個別の有限試験・独立反証・実測条件は各研究資料を参照。

検証器の独立反例試験は正常4件を合格、不正・不一致・未対応29件を拒否。[再現コード](independent-review/review_audit.py)・[結果](independent-review/review-results.json)。

[共有幾何6系列の横断研究マップ・証左と適用限界](https://github.com/sejiseji/color-sharing-geometry/blob/d8f07028a3574200e894e5760b9d1fa417727a78/research-cross-series-20270103/README.ja.md)。
