---
module_id: 07_Annotation
type: hands_on
title: ANNOVAR と VEP による変異アノテーション
prerequisites: [06_Association_tests]
produces: [annovar_input.txt]
primary_script: 0_format_sumstats.sh
tools: [annovar, vep]
concepts:
  - variant annotation
  - functional consequence
---

# 変異のアノテーション {#variant-annotation}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../07_Annotation/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


変異のアノテーションとは、ゲノムワイド関連解析（GWAS）で見つかった変異に機能や生物学的な情報を付ける作業です。形質と関連する変異について、以下の情報からその影響を考えます。

- **遺伝子との位置関係**　どの遺伝子に影響するか（エクソン、イントロン、遺伝子間など）
- **機能への影響**　タンパク質コード配列（ミスセンス、ナンセンス、同義）、制御領域、非コード RNA への影響
- **集団中の頻度**　各集団でどの程度見られるか（dbSNP、gnomAD、1000 Genomes など）
- **病原性**　臨床的意義や疾患との関連（ClinVar など）
- **保存性スコア**　進化的な保存性や予測される機能への影響（CADD、SIFT、PolyPhen など）

こうした情報は追跡研究で調べる変異の選定、生物学的機序の理解、GWAS の成果を個別化医療や創薬に生かすうえで重要です。

---


**このページの目次**

[TOC]

!!! info "アノテーション"
    <img width="700" alt="変異アノテーションの模式図" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/980697e6-e2ae-40f6-821f-dca190e568d5">

---

## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **ソフトウェア ANNOVAR**　ダウンロードして展開します（[インストール](#install)）。`refGene` の例では **hg19** の `humandb` を使います。
    - **ソフトウェア VEP**（任意）　[VEP](#vep) の節を参照し、Docker またはローカル環境で導入します。
    - **データ GWAS 要約統計量**　例として[第 06 章](06_Association_tests.md)で作成した `1kgeas.B1.glm.firth` を使います（[入力ファイルの整形](#format-input-file)）。

---

## ANNOVAR {#annovar}

[ANNOVAR](https://annovar.openbioinformatics.org/en/latest/) は変異のアノテーションを効率よく行えるシンプルなコマンドラインツールです。

ここでは ANNOVAR で要約統計量（hg19）に含まれる変異に注釈を付けます。

---


### インストール {#install}

[こちら](https://annovar.openbioinformatics.org/en/latest/user-guide/download/)から ANNOVAR をダウンロードします。登録が必要で、無償利用は個人・学術・非営利目的に限られます。

登録後、メールで届くリンクからダウンロードして展開します。

!!! example "ANNOVAR のアーカイブを展開"

    ```bash
    tar -xvzf annovar.latest.tar.gz
    ```

hg19 の refGene による注釈には追加のダウンロードは不要です。

---


### 入力ファイルの整形 {#format-input-file}

ANNOVAR の標準入力形式は 1 始まりの座標ファイルです。

検定の成否にかかわらず、2 アレルの SNV を最大 100,000 行取り出し、座標に基づいて注釈します。先に REF が参照ゲノムと一致するか確認してください。挿入・欠失は別途正規化して変換します。

!!! example "annovar_input"
    ```bash
    awk 'NR>1 && $4~/^[ACGT]$/ && $5~/^[ACGT]$/ {print $1,$2,$2,$4,$5; if(++n==100000) exit}' ../06_Association_tests/1kgeas.B1.glm.firth > annovar_input.txt
    wc -l annovar_input.txt
    ```

    ```
    head annovar_input.txt 
    1 15774 15774 G A
    1 15777 15777 A G
    1 57292 57292 C T
    1 77874 77874 G A
    1 87360 87360 C T
    1 125271 125271 C T
    1 232449 232449 G A
    1 533113 533113 A G
    1 565697 565697 A G
    1 566933 566933 A G
    ```

!!! info "`-vcfinput` オプションで VCF 形式のファイルも入力できます。"

---



### アノテーション {#annotation}
変異に遺伝子情報を付加します。

!!! example "refGene を使った最小構成の例"

    ```bash
    input=annovar_input.txt
    humandb=/home/he/tools/annovar/annovar/humandb
    table_annovar.pl ${input} ${humandb} -buildver hg19 -out myannotation -remove -protocol refGene -operation g -nastring . -polish
    ```

    以前の別の SNV 集合での refGene 出力例です。更新後の関連解析データでは座標が異なります。
    ```
    Chr	Start	End	Ref	Alt	Func.refGene	Gene.refGene	GeneDetail.refGene	ExonicFunc.refGene	AAChange.refGene
    1	13273	13273	G	C	ncRNA_exonic	DDX11L1;LOC102725121	.	.	.
    1	14599	14599	T	A	ncRNA_exonic	WASH7P	.	.	.
    1	14604	14604	A	G	ncRNA_exonic	WASH7P	.	.	.
    1	14930	14930	A	G	ncRNA_intronic	WASH7P	.	.	.
    1	69897	69897	T	C	exonic	OR4F5	.	synonymous SNV	OR4F5:NM_001005484:exon1:c.T807C:p.S269S
    1	86331	86331	A	G	intergenic	OR4F5;LOC729737	dist=16323;dist=48442	.	.
    1	91581	91581	G	A	intergenic	OR4F5;LOC729737	dist=21573;dist=43192	.	.
    1	122872	122872	T	G	intergenic	OR4F5;LOC729737	dist=52864;dist=11901	.	.
    1	135163	135163	C	T	ncRNA_exonic	LOC729737	.	.	.
    ```

---


### 追加データベース {#additional-databases}

ANNOVAR は `dbsnp`、`dbnsfp`、`clinvar`、`gnomad`、`1000g`、`cadd` など多くのデータベースに対応しています。詳細は [ANNOVAR の公式資料](https://annovar.openbioinformatics.org/en/latest/user-guide/download/)を参照してください。

[上記リンク](https://annovar.openbioinformatics.org/en/latest/user-guide/download/)の Table Name を確認し、次のコマンドで必要なデータベースをダウンロードします。

!!! example "ANNOVAR から hg19 用 avsnp150 を取得する例"
    ```
    annotate_variation.pl -buildver hg19 -downdb -webfrom annovar avsnp150 humandb/
    ```

!!! example "複数のデータベースを利用する例"
    ```
    # input file is in vcf format
    table_annovar.pl \
      ${in_vcf} \
      ${humandb} \
      -buildver hg19 \
      -protocol refGene,avsnp150,clinvar_20200316,gnomad211_exome \
      -operation g,f,f,f \
      -remove \
      -out ${out_prefix} \
      -vcfinput
    ```

---


## VEP {#vep}

[Ensembl VEP](https://www.ensembl.org/vep)（Variant Effect Predictor）は転写産物ごとの影響や制御領域との重なりを注釈し、必要に応じて頻度や病原性も付加します。最近の環境では、Perl、BioPerl、HTSlib、Ensembl API を個別に導入せずに済むよう、Ensembl は [Docker または Singularity を推奨しています](https://useast.ensembl.org/info/docs/tools/vep/script/vep_download.html)。

同梱の GRCh37 用 `vep_sample.vcf` を `2_vep.sh` で処理し、`vep_output.vcf` を作成します。

!!! note "必要なデータとツール"

    - **Docker**　[Docker Engine](https://www.docker.com/) とイメージ [`ensemblorg/ensembl-vep`](https://hub.docker.com/r/ensemblorg/ensembl-vep/) を使います。
    - **VEP キャッシュと FASTA（初回のみ）**　ヒト GRCh37 のデータは**大容量**で、ダウンロードして展開すると**数十 GB** を占めます。ホストの **`$HOME/vep_data`** に置き、コンテナの **`/data`** にマウントします。[ダウンロードとインストール](https://useast.ensembl.org/info/docs/tools/vep/script/vep_download.html)を参照してください。
    - **入力例**　リポジトリの `07_Annotation/vep_sample.vcf` を使います。

!!! tip "ダウンロードには時間がかかります"

    回線によっては **`docker pull ensemblorg/ensembl-vep`** に数分かかります。**`INSTALL.pl -a cf …`** はインデックス付きキャッシュと FASTA を取得・展開し、必要に応じてキャッシュも変換します。ヒト GRCh37 全体の導入には回線、ディスク、CPU によって**数十分から 1 時間以上**かかります。「downloading」や「unpacking」の表示が長く続いても正常です。初回以降、**`./2_vep.sh`** はローカルキャッシュを読むだけで、`vep_sample.vcf` など小さな入力ならすぐに終わります。

リリースのディレクトリを開きます（**`115`** は必要に応じて利用する Ensembl のリリース番号に替えてください）。

[https://ftp.ensembl.org/pub/release-115/variation/indexed_vep_cache/](https://ftp.ensembl.org/pub/release-115/variation/indexed_vep_cache/)

---


### 簡易セットアップ（Docker イメージとキャッシュ） {#quick-setup-docker-image-cache}

1. イメージを取得します（Ensembl ガイドの [Docker の節](https://useast.ensembl.org/info/docs/tools/vep/script/vep_download.html#docker)）。

!!! example "Ensembl VEP の Docker イメージの取得"

    ```bash
    docker pull ensemblorg/ensembl-vep
    ```

2. **GRCh37** のキャッシュと FASTA を導入します（**hg19**。上の ANNOVAR の例と同じアセンブリです）。

!!! example "GRCh37 のキャッシュと FASTA の導入（初回のみ、大容量）"

    ```bash
    mkdir -p "$HOME/vep_data/tmp"
    docker run --rm -it \
      --user "$(id -u):$(id -g)" \
      -v "$HOME/vep_data:/data" \
      ensemblorg/ensembl-vep \
      INSTALL.pl -a cf -s homo_sapiens -y GRCh37 -c /data
    ```

- **`-a cf`** はキャッシュと FASTA を指定します。**`-c /data`** で保存先をイメージ既定の `$HOME/.vep` からマウントしたボリュームに変更します。
- **`--user "$(id -u):$(id -g)"`**　イメージの `vep` ユーザーはホスト側のバインドマウント先に書き込めないことがよくあります。UID/GID が一致しないと `INSTALL.pl` が「downloading」と表示した後、**`/data/tmp/…`** で失敗する場合があります。[`2_vep.sh`](https://github.com/cloufield/GWASTutorial/blob/main/07_Annotation/2_vep.sh) でも同じ `--user` を指定し、キャッシュの読み取りと結果の書き込みを可能にしています。

**任意**　共有マシンでは導入時に `--user "$(id -u):$(id -g)"` の代わりに **`-u 0`** を使うこともできます。後で `--user` を指定せずイメージの `vep` ユーザーとして `vep` を実行する場合、キャッシュは**全ユーザーが読み取れる設定**にします（通常は既定の `umask` で十分です）。

**導入が途中で失敗した場合**　`$HOME/vep_data` の中身を確認してインストール途中のファイルを取り除き、手順 2 を繰り返します。

---

### 実習スクリプトの実行 {#run-the-tutorial-script}

セットアップ後、`07_Annotation` で実行します。

!!! example "実習スクリプトの実行（既定の入出力）"

    ```bash
    ./2_vep.sh
    ```

このスクリプトには Docker と中身のある **`$VEP_DATA`**（既定は **`$HOME/vep_data`**）が必要です。**`vep_sample.vcf`** に `vep` を実行し、**`vep_output.vcf`** に出力します。**`sudo`** を使うと、**`SUDO_USER`** を通じて既定のパスが **`~<invoking-user>/vep_data`** となり、自分で導入したキャッシュを参照できます。Docker の利用権限があれば **sudo を付けずに `./2_vep.sh`** を実行してください。

!!! example "キャッシュの場所、入力 VCF、出力 VCF の指定"

    ```bash
    VEP_DATA=/path/to/vep_cache ./2_vep.sh
    INPUT_VCF="$PWD/my.vcf" OUT_VCF="$PWD/my_vep.vcf" ./2_vep.sh
    ```

`INPUT_VCF` と `OUT_VCF` はこのディレクトリ（`/work` にマウント）以下に置きます。`subdir/file.vcf` などのサブパスも使えます。

!!! example "`vep_output.vcf`（ヘッダーと最初の変異）"

    Ensembl 115 GRCh37 による過去の出力から、入力の最初の変異を抜粋しています。メタデータや注釈はキャッシュとリリースに依存します。

    ```vcf
    ##fileformat=VCFv4.2
    ##reference=GRCh37
    ##VEP="v115.2" API="v115" time="2026-04-06 06:52:15" cache="/data/homo_sapiens/115_GRCh37" ensembl=115.266b84d ensembl-compara=115.ae48a7a ensembl-funcgen=115.57f7061 ensembl-io=115.25061d3 ensembl-variation=115.b7c2637 1000genomes="phase3" COSMIC="98" ClinVar="202306" HGMD-PUBLIC="20204" assembly="GRCh37.p13" dbSNP="156" gencode="GENCODE 19" genebuild="2011-04" gnomADe="v4.1" gnomADg="v4.1" polyphen="2.2.2" regbuild="1.0" sift="sift5.2.2"
    ##INFO=<ID=CSQ,Number=.,Type=String,Description="Consequence annotations from Ensembl VEP. Format: Allele|Consequence|IMPACT|SYMBOL|Gene|Feature_type|Feature|BIOTYPE|EXON|INTRON|HGVSc|HGVSp|cDNA_position|CDS_position|Protein_position|Amino_acids|Codons|Existing_variation|DISTANCE|STRAND|FLAGS|SYMBOL_SOURCE|HGNC_ID">
    ##VEP-command-line='vep --assembly GRCh37 --cache --database 0 --dir_cache /data --dir_plugins /plugins --force_overwrite --format vcf --input_file vep_sample.vcf --offline --output_file vep_output.vcf --vcf'
    #CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO
    1	15774	1:15774:G:A	G	A	.	PASS	CSQ=A|intron_variant&non_coding_transcript_variant|MODIFIER|WASH7P|ENSG00000227232|Transcript|ENST00000423562|unprocessed_pseudogene||8/9||||||||||-1||HGNC|38034,A|intron_variant&non_coding_transcript_variant|MODIFIER|WASH7P|ENSG00000227232|Transcript|ENST00000438504|unprocessed_pseudogene||10/11||||||||||-1||HGNC|38034,A|downstream_gene_variant|MODIFIER|DDX11L1|ENSG00000223972|Transcript|ENST00000450305|transcribed_unprocessed_pseudogene|||||||||||2104|1||HGNC|37102,A|downstream_gene_variant|MODIFIER|DDX11L1|ENSG00000223972|Transcript|ENST00000456328|processed_transcript|||||||||||1365|1||HGNC|37102,A|intron_variant&non_coding_transcript_variant|MODIFIER|WASH7P|ENSG00000227232|Transcript|ENST00000488147|unprocessed_pseudogene||9/10||||||||||-1||HGNC|38034,A|downstream_gene_variant|MODIFIER|DDX11L1|ENSG00000223972|Transcript|ENST00000515242|transcribed_unprocessed_pseudogene|||||||||||1362|1||HGNC|37102,A|downstream_gene_variant|MODIFIER|DDX11L1|ENSG00000223972|Transcript|ENST00000518655|transcribed_unprocessed_pseudogene|||||||||||1365|1||HGNC|37102,A|intron_variant&non_coding_transcript_variant|MODIFIER|WASH7P|ENSG00000227232|Transcript|ENST00000538476|unprocessed_pseudogene||11/12||||||||||-1||HGNC|38034,A|intron_variant&non_coding_transcript_variant|MODIFIER|WASH7P|ENSG00000227232|Transcript|ENST00000541675|unprocessed_pseudogene||7/8||||||||||-1||HGNC|38034
    ```

---


### 自分のデータから大きな VCF を作る {#larger-vcfs-from-your-data}

ANNOVAR の節と同じ PLINK2 形式のファイル（[`../06_Association_tests/1kgeas.B1.glm.firth`](06_Association_tests.md)）を使う場合です。

!!! example "関連解析結果から VCF を作成し、`2_vep.sh` を実行"

    ```bash
    awk 'BEGIN{OFS="\t"; print "##fileformat=VCFv4.2"; print "##reference=GRCh37"; print "#CHROM","POS","ID","REF","ALT","QUAL","FILTER","INFO"} \
      NR>1 && NR<=1001 {print $1,$2,$3,$4,$5,".","PASS","."}' \
      ../06_Association_tests/1kgeas.B1.glm.firth > vep_input.vcf
    INPUT_VCF="$PWD/vep_input.vcf" OUT_VCF="$PWD/vep_large_output.vcf" ./2_vep.sh
    ```

**`annovar_input.txt`**（スペース区切りの `Chr Start End Ref Alt`）から最初の約 1000 変異を抽出する場合です。

!!! example "`annovar_input.txt` から VCF を作成し、`2_vep.sh` を実行"

    ```bash
    awk 'BEGIN{OFS="\t"; print "##fileformat=VCFv4.2"; print "##reference=GRCh37"; print "#CHROM","POS","ID","REF","ALT","QUAL","FILTER","INFO"} \
      NF>=5 && !/^#/ {id=$1":"$2":"$4":"$5; print $1,$2,id,$4,$5,".","PASS","."}' \
      annovar_input.txt | head -n 1003 > vep_from_annovar.vcf
    ```

（`head` でヘッダーと変異 1000 行に制限しています。全体を処理する場合は `head` を省きます。）

注釈付き VCF では **`INFO`** 内（**`CSQ`** など）に影響が記載されます。他のオプションは [VEP の実行方法](https://useast.ensembl.org/info/docs/tools/vep/script/vep_options.html)と[使用例](https://useast.ensembl.org/info/docs/tools/vep/script/vep_example.html)を参照してください。

**Docker を使わない場合**　[ensembl-vep](https://github.com/Ensembl/ensembl-vep) をクローンし、[ダウンロードとインストール](https://useast.ensembl.org/info/docs/tools/vep/script/vep_download.html)に従って `perl INSTALL.pl` を実行します。初回のキャッシュ取得にはやはり容量と時間が必要です。

---

## サンプルスクリプト {#sample-script}

各ツールを設定後、リポジトリのルートで実行します。VEP は既定で専用の小さなサンプルを使います。

!!! example "アノテーションのコマンド"
    ```bash
    cd 07_Annotation
    bash 0_format_sumstats.sh
    bash 1_annovar.sh
    bash 2_vep.sh
    ```

補助スクリプトは `0_format_sumstats.sh`、`1_annovar.sh`、`2_vep.sh` です。

---

## 重要用語 {#key-terms}

変異のアノテーション、ANNOVAR、VEP、refGene、機能への影響、GWAS 要約統計量

---

## 参考文献 {#references}

### ANNOVAR {#annovar_1}

- **ANNOVAR**: Wang, K., Li, M., & Hakonarson, H. (2010). ANNOVAR: functional annotation of genetic variants from high-throughput sequencing data. *Nucleic Acids Research*, 38(16), e164. https://doi.org/10.1093/nar/gkq603

- **ANNOVAR 公式サイト**　https://annovar.openbioinformatics.org/en/latest/

---


### VEP (Variant Effect Predictor) {#vep-variant-effect-predictor}

- **VEP**: McLaren, W., Gil, L., Hunt, S. E., Riat, H. S., Ritchie, G. R., Thormann, A., ... & Cunningham, F. (2016). The Ensembl Variant Effect Predictor. *Genome Biology*, 17(1), 1-14. https://doi.org/10.1186/s13059-016-0974-4

- **VEP 公式資料**　https://www.ensembl.org/info/docs/tools/vep/index.html

- **VEP のダウンロードとインストール（Docker、キャッシュ、Singularity）**　https://useast.ensembl.org/info/docs/tools/vep/script/vep_download.html

---


### アノテーション全般に関する資料 {#general-annotation-resources}

- **dbSNP**: Sherry, S. T., Ward, M. H., Kholodov, M., Baker, J., Phan, L., Smigielski, E. M., & Sirotkin, K. (2001). dbSNP: the NCBI database of genetic variation. *Nucleic Acids Research*, 29(1), 308-311. https://doi.org/10.1093/nar/29.1.308

- **ClinVar**: Landrum, M. J., Lee, J. M., Benson, M., Brown, G. R., Chao, C., Chitipiralla, S., ... & Maglott, D. R. (2018). ClinVar: improving access to variant interpretations and supporting evidence. *Nucleic Acids Research*, 46(D1), D1062-D1067. https://doi.org/10.1093/nar/gkx1153

- **gnomAD**: Karczewski, K. J., Francioli, L. C., Tiao, G., Cummings, B. B., Alföldi, J., Wang, Q., ... & MacArthur, D. G. (2020). The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature*, 581(7809), 434-443. https://doi.org/10.1038/s41586-020-2308-7

## 訂正履歴 {#correction}

- **2026-12-21 · A10** GRCh37 用の既定の VEP 入力を用意し、以前の出力例と明記しました。
- **2026-12-21 · A66** 条件を満たす SNV の上限を 100,000 行に統一しました。
- **2026-12-21 · B02** ソースファイルとサイトで章間のリンクを修正しました。
- **2026-12-21 · B02** リポジトリでは各章のディレクトリにリンクし、サイトへの出力時にページへのリンクに変換します。
- **2026-12-21** サイト出力時に補助スクリプトのリンク先をリポジトリ内のファイルにしました。
