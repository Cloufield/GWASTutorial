# 更新履歴 {#update-log}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../98_updatelog/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


## 2026 年 12 月 21 日 {#21-december-2026}

[第三者の権利に関する注意事項](THIRD_PARTY_NOTICES.md)を追加しました。[METAL の実習](11_meta_analysis.md#metal)には合成コホートを使い、[MAGMA の章](09_Gene_based_analysis.md#download-reference-files)には開発元の参照ファイルへのリンクを掲載しました。PRS の実習では引き続きシミュレーションで得た 2 型糖尿病の表現型を使い、元の重みは配布しません。

ホームの「全体像」の後に[データセットと参照パネル](datasets.md)を追加しました。研究のアクセッション番号、サンプルサイズ、参照ファイル、ダウンロードの検証結果を章ごとに確認できます。データ準備スクリプトと共通の `datasets.yml` を使っています。

[BBJ の例](08_LDSC.md#download-sample-summary-statistics)で HDL-C、LDL-C、関節リウマチ、2 型糖尿病の要約統計量を GWAS Catalog から取得するようにしました。第 08、09、10、13、16、45 章で検証済みの GRCh37 ファイルを共有し、各解析の参照データに合わせて変異を照合します。

**このページの目次**を必要に応じて開閉できるようにしました。展開すると番号付きの節と小節を一覧できます。サイドバーは引き続き読んでいる位置に追従します。

[GWAS における非線形モデル](43_nonlinear_gwas.md)と [chrX、chrY、chrMT](57_chrX.md) をナビゲーションに追加し、教材全体のリストの書式を修正しました。リポジトリをクローンすれば[サンプルデータ](01_Dataset.md#download)をオフラインで使えます。LDSC、MAGMA、PRS、遺伝率推定、MR、SMR の入力チェックを更新し、LDSC の公開データと有料リソースを区別しました。

ホームに [AI 時代になぜ GWAS を学ぶのでしょうか？](index.md#why-learn-gwas-in-the-era-of-ai)を追加しました。既存手法の限界を理解することが、AI が出した結果の評価や遺伝統計解析のエンドツーエンドモデルの開発にどう役立つかを説明します。

2 回の見直しで、教材全体の 70 件の指摘事項を確認しました。主な変更点は、データの準備、モデルの解析結果の確認、実例の解釈に関するものです。

- **遺伝子型と品質管理**　[データ形式](03_Data_formats.md)と[データの品質管理](04_Data_QC.md)で PLINK BED の遺伝子型コードとハーディ・ワインベルグ平衡検定の例を修正し、LD プルーニング後にも相関する SNP が残る理由を説明しました。
- **PCA と関連検定**　[PCA の例](05_PCA.md)で乱数シードを固定し、血縁のないサンプルの一覧を[関連検定](06_Association_tests.md)でも使うようにしました。フィルターで除外された変異と、推定が収束しなかった検定を区別しました。
- **ファインマッピング**　効果量の推定値、アレル頻度、符号付き LD のアレルと変異の順序をそろえました。[SuSiE-RSS の例](12_fine_mapping.md)では、保存済みの GWAS 結果と再解析で候補集合が異なる理由を説明しました。
- **ポリジェニックスコアとメンデルランダム化**　[PRS の例](10_PRS.md)では疾患の有無を二値として扱っていることを確認し、結合のたびにサンプル数を示します。[MR の例](16_mendelian_randomization.md)では変異 ID を確認し、集団の有病率の推定値を変えて Steiger 検定の結果を比較します。
- **変異の照合**　参照パネルを使うフェージングと SMR に、向きが曖昧な変異の確認を追加しました。[liftOver のレポート](37_liftover.md)でギャップと逆鎖の座標の扱いを修正しました。
- **ナビゲーションと書式**　章間のリンクと[勝者の呪い](15_winners_curse.md)の 3 か所のリストを修正しました。[PR #26](https://github.com/Cloufield/GWASTutorial/pull/26) を提出してくださった [@enriquemondragon](https://github.com/enriquemondragon) さんに感謝します。

## 2026 年 8 月 {#august-2026}

[GWAS における非線形モデル](43_nonlinear_gwas.md)を追加し、遺伝的相互作用、ゲノム全体での相互作用の探索に伴う課題、変異集合の検定を取り上げました。[PR #24](https://github.com/Cloufield/GWASTutorial/pull/24) を提出してくださった [@FBoyang](https://github.com/FBoyang) さんに感謝します。

## 2026 年 6 月 {#june-2026}

教材サイトから外部の Polyfill.io スクリプトを削除しました。

## 2026 年 5 月 {#may-2026}

解析を順に進められるよう、実習の各章に前提知識、必要なツール、最初に実行するスクリプト、出力予定のファイルを記載しました。

## 2026 年 4 月 {#april-2026}

[データの品質管理](04_Data_QC.md)にサンプル別・変異別の欠測率の対話型グラフを追加しました。拡大したり、分布にカーソルを合わせたりして度数を確認できます。

## 2026 年 3 月 {#march-2026}

遺伝学、統計学、ジェノタイピング技術の予備知識をまとめたガイドを追加し、[推薦図書・文献](90_Recommended_Reading.md)を拡充しました。

## 2026 年 2 月 {#february-2026}

[X 染色体の章](https://github.com/Cloufield/GWASTutorial/blob/main/57_chrX/README.md)に偽常染色体領域の図を加え、文献リストにハプロタイプのフェージングと遺伝子型インピュテーションに関する総説を追加しました。

<a id="202601"></a>

## 2026 年 1 月 {#january-2026}

書式、表現、文法を改善するため、教材全体の編集に大規模言語モデル（LLM）を導入し、複数の章の内容を更新しました。

<!-- Correction 2026-12-21: Added the review summary and previously unlisted changes from February through December 2026. -->
<!-- Correction 2026-12-21 Recorded navigation, list and data preparation updates. -->
<!-- Correction 2026-12-21 Documented the new chapter outline. -->
<!-- Correction 2026-12-21 Recorded the BBJ migration to the GWAS Catalog. -->
<!-- Correction 2026-12-21 Recorded the shared dataset registry and its location under Home. -->
<!-- Correction 2026-12-21 Recorded licensing and example data changes. -->
