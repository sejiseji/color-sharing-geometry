# 共有幾何：横断研究マップ（2027-01-03 時点の研究補足）

[English](README.md)

**結論：共有するのは対象そのものではなく、明示した状態・観測・分布のうち、同じ契約で処理できる部分。** 共有の成立と計算負荷の低下は別の命題である。今夜の6系列と軟部組織ラボ（揺れ共有幾何の一応用）は、この区別を共通の設計原則として整理できる。全系列に対して一つの一般定理が成立したという意味ではない。

[![研究の共通契約、適格性、費用選択、再検査の流れ](map.ja.svg)](map.ja.svg)

図をクリック／タップすると拡大できます。

## 1. 何の一致を保証するか

| 契約の種類 | 共有できる条件 | 外してはいけない情報 |
|---|---|---|
| 状態・履歴の厳密一致 | 初期状態・入力と更新が指定の縮約と両立する | 位相、境界、材質、係数、履歴、時刻の版 |
| 指定観測の厳密一致 | 要求した観測を共有状態から復元できる | 個体IDや独立操作が必要なら、その情報も保持する |
| 誤差付き観測・判定 | 指定領域・時刻ごとの上界を認証。判定は曖昧なら元の計算に戻す | 正の分母、全残差、閾値境界、誤差の単位 |
| 有限確率法則の一致 | 既知の履歴に条件付けた必要な同時分布・遷移法則を保存する | 独立性、潜在状態、将来の選択に必要な変数 |

厳密一致といっても、各有限モデルの演算・尺度で定義したものに限る。観測一致は全状態一致を意味せず、分布一致は同一の音声波形を意味しない。異なる初期値や変更されたモデルを同一状態として扱うことはできない。

## 2. 各系列の到達点と証左

| 系列 | 共有するもの・代表的結果 | 適用限界・反例 |
|---|---|---|
| 色（CSG） | 共通生成入力、局所色写像。[整数色距離の閾値認証](https://github.com/sejiseji/color-sharing-geometry/blob/cea5e5563e41d6ef305711d09d725bc59fb206d3/formal/certified-threshold-20270103/REPORT.ja.md)：独立243,336判定一致。[アフィン変換とクリップ](https://github.com/sejiseji/color-sharing-geometry/blob/be91c81ce7e3704f6de8d116aa4b9b30f2ae8164/formal/affine-cell-20270103/REPORT.ja.md)：独立26,754スカラー例。 | 閾値一致は最近傍順位一致ではない。固定座標系のアフィン・同一クリップ域の条件が必要。γ変換等の非線形処理と混合は一般には交換できない。 |
| 波（WSG） | [符号付き同一クラスへの係数和](https://github.com/sejiseji/wave-sharing-geometry/blob/19cb4402034e3ac030bdfd7f2c883ba78306d5aa/formal/quotient-closure-20270103/README.ja.md)が等しいと全クラス定数状態に対する更新が一致（独立19,514座標）。[観測の逆伝播](https://github.com/sejiseji/wave-sharing-geometry/blob/0a2acbc8c496064626d331a827d2abfa64117f3d/formal/correlated-observation-20270103/README.ja.md)：符号付き逆伝播と同一出所の残差係数の集約を併用し、640例中263例で従来の包絡より厳しい上界。 | 初期・入力・各時刻の更新契約が必要。別の誤差源を同一IDにすると誤差を隠す。未知の更新・非線形接触・計算時間は保証外。 |
| 揺れ（SwSG） | [共有応答・視線・髪の有限契約](https://github.com/sejiseji/sway-sharing-geometry/blob/28bf664ffe9c8a6d4a5579f5ac27f2c020aaeed2/formal/core-20270103/README.ja.md)：更新との可換性、個別形状、保護長、残留偏差の区間を分離。独立24,000投影更新・10,000残留系列で検査。 | 位置が一致しただけでは将来の再統合は不適格。局所ウインク等が共有状態へ帰還する場合も別検査。実SDK・任意物理の証明ではない。 |
| 軟部組織（SwSG応用） | [E18–E26有限形式化](https://github.com/sejiseji/sway-sharing-geometry/blob/1471ff69099d4c1313317b017dbc9356ce5d4a56/formal/soft-tissue-20270103/REPORT.ja.md)：1,568,640頂点の尾部上界（非線形補正前）。[同期アフィン分離](https://github.com/sejiseji/sway-sharing-geometry/blob/14cccdb3e5dc04c030daad6952ac99a897a5de6d/formal/affine-separation-20270103/README.ja.md)：標本14,046面対中14,041を分離認証。[移行均衡](https://github.com/sejiseji/sway-sharing-geometry/blob/1c11680900f518798ef1b373ce99fecd04e7ae3a/formal/transfer-balance-20270103/REPORT.ja.md)：共通重なり測度で集計保存を認証。 | 5面対は未判定、衝突確定ではない。[端点だけの判定](https://github.com/sejiseji/sway-sharing-geometry/blob/af390d4b1ba3821b098cf18abdab44cb38161f79/formal/preview-chord-20270103/REPORT.ja.md)は途中の潰れを見逃し得る。値域保存と重み付き総量保存は別。未校正、全表面・連続運動・人体物性の保証なし。 |
| 樹形（TSG） | [G09依存再利用](https://github.com/sejiseji/tree-sharing-geometry/blob/a6439b1d8dd7ef1be4b4de69a23dd5d7c6f3a251/research-g09-dependency-reuse/README.ja.md)：所有者ごとの占有多重度と親アンカーの厳密キー。12履歴の比較一致、各ケース中央値の合計1,158.76→385.10ms。[局所更新](https://github.com/sejiseji/tree-sharing-geometry/blob/c979b2db166e8aa55a555110353554fc0bede464/research-g09-localized-owner-update/README.ja.md)：実保存中心の変更を含む4,480出力比較。 | 重複所有セルは一方の削除で消せない。親アンカーや量子化尺度変更で再検証が必要。高頻度・広域変更では負の速度結果。生物学的妥当性には別の検証が必要。 |
| 雪結晶（SCSG） | [部分回転群](https://github.com/sejiseji/snow-crystal-sharing-geometry/blob/97a55e1306456c095778ffa70d6e26df6d061876/research-v2.1-subgroups/README.ja.md)から[方向別等分割](https://github.com/sejiseji/snow-crystal-sharing-geometry/blob/7b0699a1dbe8a7e1e1cd34d047c9f2ec91450054/research-v2.2-equitable/README.ja.md)へ。50,263,992整数状態値と総供給・総排出の比較一致。さらに[安定最粗細分](https://github.com/sejiseji/snow-crystal-sharing-geometry/blob/326fe5b7b1637c74861c450003fc905811ee457c/formal/refinement-20270103/README.ja.md)を規定した有限署名に対して条件付き形式化。 | 横・縦、近傍の多重度、境界を落とすと不成立。非一様環境や頻繁な編集は再認証を要す。最粗は当該署名の意味であり、最小実行時間とは異なる。自然雪の予測ではない。 |
| 音（SoSG） | [発音時基底と各耳の残差](https://github.com/sejiseji/sound-sharing-geometry/blob/be0905fc59033b230d7c123729db394ea9a6ffc4/formal/finite-sharing-20270103/README.ja.md)、[物体別モード](https://github.com/sejiseji/sound-sharing-geometry/blob/398036761167afb45976aa47da7dc78bfa31f3e8/formal/modal-state-20270103/README.ja.md)、[遭遇・連続標本履歴](https://github.com/sejiseji/sound-sharing-geometry/blob/baeb3db0715067d68b110e6294c43eedb70f92d5/formal/encounter-prefix-20270103/README.ja.md)。[有限確率履歴](https://github.com/sejiseji/sound-sharing-geometry/blob/62203718839f38aac93fbdfeb52acbe1ca68c92e/formal/stochastic-finite-20270103/README.ja.md)：独立178,629重み付き履歴セル。 | 合算だけでは個別発音取消を復元できない。左右相殺で誤差を隠さない。遅延・周期・確率の一致は可聴品質やデバイス出音の保証ではない。2タップ遅延は半標本で交互符号の内部を消す。 |

## 3. 誤差、判定、変更に強い共有

- **厳密共有**：WSGの符号付きクラス和、SCSGの方向別近傍多重集合、SwSGの可換更新はそれぞれ違う契約である。初期状態も次の入力も適格であることを検査する。TSGでは完全な依存キーと所有者単位の差分で検査範囲を局所化できる。
- **誤差認証**：[音の有限窓・履歴付き発音判定](https://github.com/sejiseji/sound-sharing-geometry/blob/795d2f41b0bbb51a6aa32c387f42e234fcaffd33/formal/residual-events-20270103/README.ja.md)では正の窓被覆と残差上界の下、閾値が曖昧なら原判定に戻す。全体RMSが小さくても一つの小さい発音が消える反例がある。[到達時刻](https://github.com/sejiseji/sound-sharing-geometry/blob/6e74116bd53d38c101674fbbfbfe79331ee9689f/formal/causal-bounds-20270103/README.ja.md)は指定の距離Lipschitz条件と亜音速を仮定した既存離散根の一意性・誤差であり、根の存在は保証しない。
- **状態移行**：保持すべき状態・ID・時計・版を宣言し、変化時は再認証、分割、再構築または参照計算へ。例えば軟部組織の非負・行和1の移行は値域を保つが、測度付き和の保存には別に列方向の均衡が必要。音の通信では受理件数だけで標本ラベルの連続性や再送の一意性は証明できない。
- **確率共有**：条件付きの次状態と観測の同時分布を保つことが対象。平均・分散あるいは左右それぞれの周辺分布が一致しても同時分布は一致しない。未来の選択に使う潜在変数まで含めた契約で履歴を比較する。

## 4. 「費用」は三つを分ける

| 指標 | 意味 |
|---|---|
| 宣言幾何費用 | 例：同一と確定した q 種ラベルの支持に対する正規化平均幅 W × log₂q。固定非負重みの有限方向近似は方向ごとの区間幅の和を比較する。 |
| モデル固有費用・論理仕事量 | 張力・支持等の重み付き代理費用、状態・クラス数、発音タップ回数、キャッシュキー処理回数。互いに単位は異なる。 |
| 実行費用 | 構築、認証、更新、復号、転送、退避・戻し、メモリを分け、同じ観測・契約で直接法と実測する。 |

[色の有限方向費用](https://github.com/sejiseji/color-sharing-geometry/blob/9f44ba81459d647a077eee55ca456593f1af0d5f/formal/finite-direction-cost-20270103/README.ja.md)は区間の結合幅 = 各幅の和 − 重なり + 間隔。離れた単点は共有すると幅が増え、有限方向だけの増分0は真の凸包内を保証しない。共有するラベルの正当性はこの式とは別に必要である。[音の占有費用](https://github.com/sejiseji/sound-sharing-geometry/blob/989d89227a900ab13b1889f141005d467d346994/formal/cost-delay-20270103/README.ja.md)も論理タップ数の比較であり、分類・集計を含む実時間とは異なる。

**実測は採否を逆転させる。** 色の認証付きバケットは35,000判定で直接11.80msに対し22.32ms。雪の両反射例は45.511→12.212ms（hot）だが準備3.484ms・トポロジー約1.83msが別途かかり、疎編集例は逆転。樹形の広葉形1時刻では直接6.257msに対し冷間6.952ms、24時刻は129.873→37.489ms、毎時全面再構築では152.041ms。[G09費用分解](https://github.com/sejiseji/tree-sharing-geometry/blob/a09fecddb373ae04d0c81fd878b5b4332ae74a67/research-g09-cost-decomposition/README.ja.md)

[有限切替費用](https://github.com/sejiseji/tree-sharing-geometry/blob/2387300969c626abe24fba1832898b977eac2ad0/formal/switching-cost-20270103/README.ja.md)は、適格性・将来の費用・入退出・終端費用が既知で、経路依存性を状態に含む場合のオフライン最適計画。隠れた温間キャッシュや未知の将来ではそのまま使えない。実測中央値は厳密な費用上界ではない。

## 5. 先行研究との関係・証明の単位

- OpenAI [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026)（2026-11-24、固定原典）の共通ラベル平均幅定理は、スペクトル空間への等長埋め込み等の仮定の下でのテンソル価格。色共有幾何の宣言費用はこれに着想を得ており、任意のゲームの最小実行費用を主張しない。[従来CSGの重複支持不等式](https://github.com/sejiseji/color-sharing-geometry/blob/cea5e5563e41d6ef305711d09d725bc59fb206d3/docs/OPERATIONS.md)を新発見として数え直さない。
- [従来WSGの外部等分割](https://github.com/sejiseji/wave-sharing-geometry/blob/d76c1a3d2d80ead1d705f8df81592ab9be6f580b/overnight-v1.1/orbit-state/README.ja.md)と[観測商](https://github.com/sejiseji/wave-sharing-geometry/blob/d76c1a3d2d80ead1d705f8df81592ab9be6f580b/research-v2.0/theory/historical/ObservationQuotient.lean)は既存。今回の完全符号付き署名や有限個別観測の条件を明確にする補足と区別する。
- OpenAI [complete Crouzeix inequality の原典・形式化範囲](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/325.md)は数値域に対する行列値関数の評価ノルムの定理。固定作用素と認証の発想の参考に留め、今回の時変・非線形・任意合成についてこの定理を適用・再証明したとはしない。

当該スナップショットは新たな26ファイルのLean 4.19.0形式補足に含まれる **487件の名前付き定理宣言**（色51・波32・揺れ115［軟部関連93を含む］・樹45・雪38・音206）を横断集計する。依存する公理はLean標準のもののみ。補助命題・仮定付き命題・反例を含む件数であって、新しい数学的発見の件数ではない。各固定版の証明ログ、独立再計算、負例と実測の範囲を個別資料で確認できる。これはAI支援による独立検査であり、外部専門家の査読、実装全体の形式検証、一般物理の証明ではない。

このマップは既存の定義・結果への索引であり、新しい定理やランタイムの変更を加えない。

[クリーンGit取得物による一括再検証結果](clean-final-results.json)・[独立査読](independent-review.md)。

**487宣言のスナップショット後の補足：** [閉厳密整数バッチの途中幅認証・並べ替え不採用結果](https://github.com/sejiseji/sound-sharing-geometry/tree/c045e4bede79196733376f2205380a0e648275c6/formal/closed-batch-prefix-20270103)と[追加8定理の音共有監査](https://github.com/sejiseji/sound-sharing-geometry/tree/7f5109850a87ba00d0331a8d65f311d75d2f0cbc/formal/verification-20270103)。元のスナップショット件数・source-checkは変更しない。

**追加の長期実行証左：** [L26・L30・L31の有限長期履歴と退役・再送・packet境界](https://github.com/sejiseji/sound-sharing-geometry/tree/7ac8c4c393d065cffb459367e34f23418c07d8c3/evidence/sustained-20270103)、[保持IDと連続watermarkの条件](https://github.com/sejiseji/sound-sharing-geometry/tree/48aed9e444475ad663909e13beafc05fbb8eb22e/formal/retained-identity-20270103)。[更新版音共有監査](https://github.com/sejiseji/sound-sharing-geometry/tree/d9354e0418f2922244748677c4461cc7d8982c63/formal/verification-20270103)は227明示宣言、6系列合計28ファイル・508明示定理宣言（補助・反例含む）。原487宣言のスナップショットはそのまま保持。
