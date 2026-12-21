# データセットと参照パネル {#datasets-reference-panels}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../datasets/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


初めて GWAS を行う方は、[サンプルデータ](01_Dataset.md#download)から始めてください。GWAS 後の解析では、下の表から研究を選び、各章の手順に沿ってデータを準備します。

**このページの目次**

[TOC]

## GWAS 要約統計量 {#gwas-summary-statistics}

| 形質 | コホート | N | ゲノムビルド | 研究 | 章 |
| --- | --- | --- | --- | --- | --- |
| HDL-C | BBJ | 74,970 | GRCh37 | [GCST90018736](https://www.ebi.ac.uk/gwas/studies/GCST90018736) | [08](08_LDSC.md) · [09](09_Gene_based_analysis.md) |
| LDL-C | BBJ | 72,866 | GRCh37 | [GCST90018741](https://www.ebi.ac.uk/gwas/studies/GCST90018741) | [08](08_LDSC.md) |
| 2 型糖尿病 | BBJ | 177,415 | GRCh37 | [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706) | [10](10_PRS.md) · [16](16_mendelian_randomization.md) · [45](https://github.com/Cloufield/GWASTutorial/blob/main/45_functional_interpretation/SMR.md) |
| 関節リウマチ | BBJ | 178,616 | GRCh37 | [GCST90018690](https://www.ebi.ac.uk/gwas/studies/GCST90018690) | [13](13_heritability.md) |
| BMI | KoGES | 72,282 | GRCh37 | [PheWeb](https://koges.leelabsg.org/pheno/KoGES_BMI) | [16](16_mendelian_randomization.md) |

2 型糖尿病は症例 **45,383** 人、対照 **132,032** 人 · 関節リウマチは症例 **5,348** 人、対照 **173,268** 人。

N は各研究の総サンプル数です。日本のバイオバンク・ジャパン（BBJ）の結果は [Sakaue, Kanai et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/34594039/)、韓国の BMI 研究は [Nam et al. (2022)](https://pubmed.ncbi.nlm.nih.gov/36777999/) に基づきます。[KoGES ブラウザ](https://koges.leelabsg.org/about)の座標系は GRCh37 です。

リポジトリのルートで Python 3.10 以上を使い、**BBJ の 4 研究すべて**と HapMap3 の対応表をキャッシュします。4 研究のファイルは圧縮状態で合計 1.54 GB です。

```bash
python3 scripts/prepare_data.py catalog
```

オフラインで使う場合は、新しい作業コピーに `.gwas-data/` をコピーするか、`GWAS_CATALOG_DIR` に絶対パスを設定します。上のコマンドの末尾に `--offline` を付けるとキャッシュを検証できます。[メンデルランダム化（MR）](16_mendelian_randomization.md#gwas-summary-statistics)では、別途 KoGES のダウンロードも必要です。

??? info "GWAS のダウンロード先と検証日"
    - **[HDL-C](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018736/GCST90018736_buildGRCh37.tsv.gz)** · MD5 検証済み · 2026-12-21
      <br>`GCST90018736_buildGRCh37.tsv.gz`
      <br>MD5 `96305e218176d5cd3ad2d5db0353a69f`
    - **[LDL-C](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018741/GCST90018741_buildGRCh37.tsv.gz)** · MD5 検証済み · 2026-12-21
      <br>`GCST90018741_buildGRCh37.tsv.gz`
      <br>MD5 `0f944939023957235394711d42e3ccd3`
    - **[2 型糖尿病](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018706/GCST90018706_buildGRCh37.tsv.gz)** · MD5 検証済み · 2026-12-21
      <br>`GCST90018706_buildGRCh37.tsv.gz`
      <br>MD5 `d220e62e31f5c68687112517f87fb858`
    - **[関節リウマチ](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018690/GCST90018690_buildGRCh37.tsv.gz)** · MD5 検証済み · 2026-12-21
      <br>`GCST90018690_buildGRCh37.tsv.gz`
      <br>MD5 `02000d7bf414ee34af3f76640a88f885`
    - **[BMI](https://koges.leelabsg.org/download/KoGES_BMI)** · ヘッダーのみ · 2026-12-21
      <br>`koges_bmi.txt.gz`

??? note "変異 ID と効果アレル"
    BBJ の 4 ファイルにはいずれも `variant_id` の欠損があります。準備スクリプトは GRCh37 の染色体、位置、順序を問わないアレルの組で変異を照合します。A/T と C/G の組や P 値が 0 の行を除き、一意に対応し統計量が有効な常染色体上の一塩基変異（SNV）だけを残します。

    LDSC では `A1`、T2D のファイルでは `Allele2` が効果アレルです。第 10、16、45 章では元の研究データは共通ですが、マーカーを選ぶパネルが異なります。派生ファイルは章ごとに分けて保存してください。

**その他の GWAS の例**

| リソース | 使い方 | 章 |
| --- | --- | --- |
| [統合失調症](https://data.broadinstitute.org/alkesgroup/FUSION/SUM/PGC2.SCZ.sumstats) | PGC2 · FUSION の例 | [21](21_twas.md) |
| [METAL の合成データ](11_meta_analysis.md#metal) | 架空の 3 コホート · TSV ファイルを同梱 | [11](11_meta_analysis.md) |

## 個人単位のデータ {#individual-level-data}

| リソース | 使い方 | 章 |
| --- | --- | --- |
| [1KG 東アジア集団の遺伝子型](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.zip) · [論文](https://pubmed.ncbi.nlm.nih.gov/26432245/) | 東アジア集団 504 人 · 常染色体の変異 1,235,116 個 · GRCh37 | [01](01_Dataset.md) · [04](04_Data_QC.md) · [05](05_PCA.md) · [06](06_Association_tests.md) · [10](10_PRS.md) · [45](https://github.com/Cloufield/GWASTutorial/blob/main/45_functional_interpretation/SMR.md) |
| [シミュレーション形質 B1](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/1kgeas_binary.txt) | QC 前 504 行 · 1kgeas_binary.txt | [01](01_Dataset.md) · [06](06_Association_tests.md) |
| [シミュレーション形質 T2D](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/t2d/1kgeas_t2d.txt) | QC 前 504 行 · t2d/1kgeas_t2d.txt | [10](10_PRS.md) |

同梱されている PLINK ファイルは元の場所で展開します。シミュレーションで作成した形質はそれぞれ別の実習に使います。

```bash
bash 01_Dataset/download_sampledata.sh --offline
```

??? info "同梱ファイルと SHA-256 チェックサム"
    - **[1KG 東アジア集団の遺伝子型](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.zip)** · 同梱 ZIP 検証済み · 2026-12-21
      <br>`1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.zip`
      <br>SHA256 `06a511a4def93248a3a6521726c3ad2453a1a3b4ea80eb68cd0928728f84c895`
    - **[シミュレーション形質 B1](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/1kgeas_binary.txt)** · 同梱ファイル確認済み · 2026-12-21
      <br>`1kgeas_binary.txt`
      <br>SHA256 `28075b9eb821eeea997898064f2d7571428430b4848bc545b549a237faeb4859`
    - **[シミュレーション形質 T2D](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/t2d/1kgeas_t2d.txt)** · 同梱ファイル確認済み · 2026-12-21
      <br>`t2d/1kgeas_t2d.txt`
      <br>SHA256 `9315525289551818e13094b167695c2e8a8dbbb6e413138462d63cd170614899`

## LD 参照パネル {#ld-reference-panels}

| リソース | 使い方 | 章 |
| --- | --- | --- |
| [HapMap3 rsID 対応表](https://raw.githubusercontent.com/Cloufield/gwaslab/ef4508d9a3f22b811f771db7ce4d6ef7ccb49a62/src/gwaslab/data/hapmap3_SNPs/hapmap3_db150_hg19.snplist.gz) | GWASLab · dbSNP 150 · GRCh37 の座標とアレル | [08](08_LDSC.md) · [09](09_Gene_based_analysis.md) · [13](13_heritability.md) · [16](16_mendelian_randomization.md) |
| [HapMap3 アレル一覧](https://zenodo.org/records/7773502) | w_hm3.snplist · LDSC でのアレルの照合 | [08](08_LDSC.md) · [13](13_heritability.md) |
| [東アジア集団（EAS）の回帰の重み](https://zenodo.org/records/10515792) | 1000 ゲノムプロジェクト第 3 期 · MHC 領域を除く HapMap3 | [08](08_LDSC.md) |
| [EAS の PLINK ファイル](https://zenodo.org/records/10515792) | 1000 ゲノムプロジェクト第 3 期 · アレル頻度 | [08](08_LDSC.md) |
| [EAS ベースラインモデル v1.2](https://zenodo.org/records/10515792) | 1000 ゲノムプロジェクト第 3 期 · 層別 LD スコア | [08](08_LDSC.md) |
| [EAS LD スコア](08_LDSC.md#download-reference-files) | 通常の LDSC · Broad · リクエスト元負担 | [08](08_LDSC.md) · [13](13_heritability.md) |
| [Cahoy EAS LD スコア](08_LDSC.md#download-reference-files) | 細胞種特異的 LDSC · Broad · リクエスト元負担 | [08](08_LDSC.md) |
| [MAGMA 東アジア参照パネル](https://zenodo.org/records/24716621) | g1000_eas · NCBI37 の遺伝子位置情報と併用 | [09](09_Gene_based_analysis.md) |
| [FUSION LD 参照パネル](https://data.broadinstitute.org/alkesgroup/FUSION/LDREF.tar.bz2) | LDREF · GWAS 対象集団の遺伝的祖先に合わせます | [21](21_twas.md) |
| [SHAPEIT2 参照データ](https://mathgen.stats.ox.ac.uk/genetics_software/shapeit/shapeit.html) | フェージング · フェージング済みハプロタイプと遺伝地図を GRCh37 にそろえます | [30](Phasing.md) |
| [インピュテーション用パネル](https://imputationserver.sph.umich.edu/) | Michigan Imputation Server · パネルとアセンブリと利用条件を確認します | [31](Imputation.md) |

HapMap3 の対応表は rsID の付与に使います。LDSC の `--merge-alleles` には別のアレル一覧を使います。ディレクトリ構成とコマンドは [LDSC の準備](08_LDSC.md#download-reference-files)をご覧ください。

??? info "公開参照データのダウンロード先とチェックサム"
    - **[HapMap3 rsID 対応表](https://raw.githubusercontent.com/Cloufield/gwaslab/ef4508d9a3f22b811f771db7ce4d6ef7ccb49a62/src/gwaslab/data/hapmap3_SNPs/hapmap3_db150_hg19.snplist.gz)** · SHA-256 検証済み · 2026-12-21
      <br>`hapmap3_db150_hg19.snplist.gz`
      <br>SHA256 `a83f51b02e52da1ea5f8e7695b4f435971c88b691c3de6dcb4c9e1c6df26cdf5`
    - **[HapMap3 アレル一覧](https://zenodo.org/records/7773502/files/w_hm3.snplist.gz?download=1)** · MD5 検証済み · 2026-12-21
      <br>`w_hm3.snplist.gz`
      <br>MD5 `153ecc2bcfa740afafe656e6a384d769`
    - **[東アジア集団（EAS）の回帰の重み](https://zenodo.org/records/10515792/files/1000G_Phase3_EAS_weights_hm3_no_MHC.tgz?download=1)** · MD5 検証済み · 2026-12-21
      <br>`1000G_Phase3_EAS_weights_hm3_no_MHC.tgz`
      <br>MD5 `1afefdf921b918633fd1aab21455e21a`
    - **[EAS の PLINK ファイル](https://zenodo.org/records/10515792/files/1000G_Phase3_EAS_plinkfiles.tgz?download=1)** · 一覧のみ · 2026-12-21
      <br>`1000G_Phase3_EAS_plinkfiles.tgz`
      <br>MD5 `abf52fba6416622ea0757ca9aca51a87`
    - **[EAS ベースラインモデル v1.2](https://zenodo.org/records/10515792/files/1000G_Phase3_EAS_baseline_v1.2_ldscores.tgz?download=1)** · 一覧のみ · 2026-12-21
      <br>`1000G_Phase3_EAS_baseline_v1.2_ldscores.tgz`
      <br>MD5 `f82465c27af47f662ea39e4637dbc10d`

!!! warning "料金をリクエスト元が負担するリソース"
    公開データのダウンロードスクリプトは Broad の EAS と Cahoy の LD スコアをスキップします。手元のコピーを使うか、課金条件を確認したうえでクラウドからのダウンロード手順に従ってください。

## アノテーション用リソース {#annotation-resources}

| リソース | 使い方 | 章 |
| --- | --- | --- |
| [dbSNP](https://www.ncbi.nlm.nih.gov/snp/) | 変異 ID · dbSNP とアセンブリの両方のバージョンを記録します | [07](07_Annotation.md) · [41](https://github.com/Cloufield/GWASTutorial/blob/main/41_variant_databases/README.md) |
| [Ensembl VEP](https://ftp.ensembl.org/pub/release-115/variation/indexed_vep_cache/) | ヒトのキャッシュ · VEP のバージョンと GRCh37 FASTA に合わせます | [07](07_Annotation.md) |
| [GENCODE v19](https://www.gencodegenes.org/human/release_19.html) | 必要に応じて使う転写産物のアノテーション · GRCh37.p13 | [07](07_Annotation.md) |
| [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb/) | ヒト v2022.1 · Entrez GMT · 登録が必要な場合があります | [09](09_Gene_based_analysis.md) |
| [MAGMA 遺伝子位置情報](https://github.com/cadeleeuw/MAGMA/blob/main/auxiliary/NCBI37.3.gene.loc) | GRCh37 · 19,210 行 · 開発元から入手 | [09](09_Gene_based_analysis.md) |

??? info "遺伝子位置情報のチェックサム"
    - **[MAGMA 遺伝子位置情報](https://github.com/cadeleeuw/MAGMA/blob/main/auxiliary/NCBI37.3.gene.loc)** · 検証済み · 2026-12-21
      <br>`NCBI37.3.gene.loc`
      <br>SHA256 `127b4db8f965ab55553c0cb5201633d9f695434076dd85bc1bdf4be5bd127255`

## 分子 QTL データ {#molecular-qtl-data}

| リソース | 使い方 | 章 |
| --- | --- | --- |
| [GTEx cis-eQTL](https://gtexportal.org/home/downloads) | 変異の照合前に組織とリリースとアセンブリを選びます | [45](https://github.com/Cloufield/GWASTutorial/blob/main/45_functional_interpretation/SMR.md) |
| [GTEx 全血](https://data.broadinstitute.org/alkesgroup/FUSION/WGT/GTEx.Whole_Blood.tar.bz2) | TWAS で用いる FUSION の発現予測の重み | [21](21_twas.md) |
| [東アジア集団の血液 mQTL](https://yanglab.westlake.edu.cn/software/smr/) · [論文](https://pubmed.ncbi.nlm.nih.gov/38548728/) | Hatton ら（2024） · アセンブリは提供元に確認してください | [45](https://github.com/Cloufield/GWASTutorial/blob/main/45_functional_interpretation/SMR.md) |

2026-12-21 に [EAS mQTL のアーカイブ](https://yanglab.westlake.edu.cn/data/SMR/EAS.tar.gz)へのアクセスで HTTP 403 が返されました。SMR には `EAS.tar.gz` を手元に用意するか、対応する `.besd`、`.esi`、`.epi` の組を `45_functional_interpretation/EAS_mQTL/` に配置してください。

## 参照ゲノム {#genome-references}

| リソース | 使い方 | 章 |
| --- | --- | --- |
| [1000 ゲノムプロジェクト FASTA](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.gz) · [索引](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.fai) | human_g1k_v37 · GRCh37 | [30](Phasing.md) |
| [UCSC liftOver の chain ファイル](https://hgdownload.soe.ucsc.edu/goldenPath/hg19/liftOver/hg19ToHg38.over.chain.gz) | hg19 → hg38 · この方向にのみ使用できます | [37](LiftOver.md) |

データの結合前にゲノムビルドと染色体名を確認してください。リリースと座標変換の内容も記録します。

## 出典と検証 {#sources-and-verification}

データを共有する前に、[第三者の権利に関する注意事項](THIRD_PARTY_NOTICES.md)で出典の表示方法と再利用条件をご確認ください。

**検証済み**はダウンロードしたファイルのチェックサムが一致したことを示します。**一覧のみ**は提供元がチェックサムを公開しており、ファイル全体の確認がまだ必要です。**ヘッダーのみ**は列名だけを確認したことを示します。確認日のないリンクは手作業で準備する際の参考資料です。第 41 章と第 45 章のリンクはリポジトリ内の該当箇所を開きます。

このページと準備スクリプトは共通の[データセット一覧](https://github.com/Cloufield/GWASTutorial/blob/main/datasets.yml)を参照します。変更後は `python3 scripts/render_datasets.py` で英語版を更新し、多言語版のエクスポートを実行してください。

## 修正履歴 {#correction}

- **2026-12-21** 教材用データセット、参照パネルの要件、検証記録をまとめました。
- **2026-12-21** 権利に関する注意事項、METAL の合成コホート、外部の MAGMA ファイルへのリンクを追加しました。
