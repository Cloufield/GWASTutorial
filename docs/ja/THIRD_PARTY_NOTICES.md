# 第三者の権利に関する注意事項 {#third-party-notices}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../THIRD_PARTY_NOTICES/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


GWASTutorial 独自のコードと文章には、貢献者が権利を持つ範囲で [MIT ライセンス](../LICENSE.txt) が適用されます。第三者のデータ、ソフトウェア、図版、ロゴ、引用部分にはそれぞれの利用条件が適用されます。リンクの掲載、一般公開、チェックサムの一致だけで、ファイルの再配布が許可されるわけではありません。

## リポジトリに含まれるデータ {#data-in-this-repository}

| 資料 | 出典と再利用 |
| --- | --- |
| 1KG の東アジア集団のサンプル、サンプル一覧、遺伝子型に基づく実習 | The 1000 Genomes Project Consortium, [A global reference for human genetic variation](https://doi.org/10.1038/nature15393), Nature (2015)。教材用にデータの一部を抽出し、PLINK 形式に変換しました。[IGSR の免責事項](https://www.internationalgenome.org/IGSR_disclaimer/)と該当するデータ再利用条件に従ってください。元のデータセットを引用し、追加で行った処理を明記してください。 |
| シミュレーション形質 | 第 01 章の二値形質は 1KG の遺伝子型を使ってシミュレーションしたもので、参加者の病歴を表すものではありません。以前の 2 型糖尿病（T2D）のシミュレーションに用いた重みの再配布条件は未確認です。教材にはシミュレーションで得た表現型を残し、パラメータ表は除いています。 |
| 第 11 章の METAL 実習 | 同梱の 3 コホートの表は GWASTutorial 用に作成した架空の教材データです。実際の研究結果は含みません。[METAL 開発者による血糖値の例](https://github.com/statgen/METAL/tree/ab5d19155aa72cef5ca5d2876aea0dd6b9fcba0d/examples/GlucoseExample)は開発元から別途入手できます。 |

## 要約統計量と参照データ {#summary-statistics-and-reference-data}

準備用スクリプトは外部のファイルを利用者のコンピュータにダウンロードします。入手したファイルや派生データを共有する前に、該当するリリースと利用目的に対する提供元の条件を確認してください。

| リソース | 出典と利用条件 |
| --- | --- |
| バイオバンク・ジャパンの要約統計量 | [Sakaue, Kanai et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/34594039/)。GWAS Catalog では [HDL-C](https://www.ebi.ac.uk/gwas/studies/GCST90018736)、[LDL-C](https://www.ebi.ac.uk/gwas/studies/GCST90018741)、[T2D](https://www.ebi.ac.uk/gwas/studies/GCST90018706)、[RA](https://www.ebi.ac.uk/gwas/studies/GCST90018690) の各レコードに [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) と記載されています。[引用ガイド](https://www.ebi.ac.uk/gwas/docs/citation/)もご覧ください。実習では GRCh37 の位置とアレルを照合し、解析パネルに合わせて変異を絞り込みます。ここで示した条件はこの 4 件のリリースに限ります。 |
| KoGES の BMI | [Nam et al.](https://pubmed.ncbi.nlm.nih.gov/36777999/) および [KoGES PheWeb](https://koges.leelabsg.org/pheno/KoGES_BMI)。再利用については提供元の規約を確認してください。 |
| LDSC と HapMap3 | Steven Gazal の [S-LDSC 参照ファイル](https://doi.org/10.5281/zenodo.10515792)と Oliver Pain の [HapMap3 SNP リスト](https://doi.org/10.5281/zenodo.7773502)には [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) と記載されています。該当資料を共有する際は、登録された作成者の氏名、出典とライセンスへのリンク、変更点を明記してください。rsID の付与には別の [GWASLab の位置対応表](https://github.com/Cloufield/gwaslab/tree/ef4508d9a3f22b811f771db7ce4d6ef7ccb49a62/src/gwaslab/data/hapmap3_SNPs)を使います。Broad のリクエスト元負担ファイルには別途アクセス条件と課金条件があります。 |
| MAGMA、MSigDB などのアノテーション | [MAGMA の遺伝子位置情報と LD パネル](https://github.com/cadeleeuw/MAGMA)は開発元から直接入手してください。以前の第 19 章に含まれていたコピーは除外しました。[MSigDB](https://www.gsea-msigdb.org/gsea/msigdb/)、[NCBI](https://www.ncbi.nlm.nih.gov/home/about/policies/)、[Ensembl](https://www.ensembl.org/info/about/legal/disclaimer.html)、[GENCODE](https://www.gencodegenes.org/) については各リリースの規約を確認してください。 |
| 分子 QTL などの参照ファイル | ファイルやツールごとに [GTEx](https://gtexportal.org/home/downloads)、[FUSION](https://gusevlab.org/projects/fusion/)、[SMR](https://yanglab.westlake.edu.cn/software/smr/)、[IGSR](https://www.internationalgenome.org/data/)、[UCSC](https://genome.ucsc.edu/license/) の記載をご確認ください。リリースによってアクセス制限が異なる場合があります。 |

## ソフトウェアと図版 {#software-and-illustrations}

- 各章で紹介するツールには、それぞれのライセンスが適用されます。各提供元からインストールしてください。特に、[MAGMA 開発元のバージョン別配布条件](https://github.com/cadeleeuw/MAGMA)と [METAL プロジェクト](https://github.com/statgen/METAL)をご覧ください。
- この教材サイトは [Zensical](https://github.com/zensical/zensical)、[MathJax](https://github.com/mathjax/MathJax)、[Tablesort](https://github.com/tristen/tablesort)、[Plotly.js](https://github.com/plotly/plotly.js) を使用しています。これらのコードやビルド済みサイトを再配布するときは、必要な権利表示を残してください。
- 第 08 章のマイアミプロットは、上記 BBJ の脂質に関する 2 研究を基に GWASLab で作成しました。第 57 章の PAR の図はアセンブリによる座標の違いを示しています。他の資料に由来する図、スクリーンショット、抜粋を再利用するときは、元の出典と条件をご確認ください。出典の表示がない場合や不明な点がある場合は管理者にご連絡ください。

## 修正履歴 {#correction}

- **2026-12-21** データの出典、教材のライセンスが適用される範囲、従来の例示ファイルの差し替えについて記載しました。
