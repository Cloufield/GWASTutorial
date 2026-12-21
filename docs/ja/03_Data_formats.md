---
module_id: 03_Data_formats
type: concept
title: データ形式
prerequisites: []
concepts:
  - VCF
  - PLINK
  - BGEN
  - genotype imputation
---

# データ形式 {#data-format}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../03_Data_formats/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


## 概要 {#overview}

この章では、複雑形質のゲノム解析やゲノムワイド関連解析（GWAS）でよく使われる形式を紹介します。解析の段階ごとに目的に適したファイル形式が異なるため、ゲノムデータを扱うには各形式の特徴を理解しておくことが大切です。

シーケンシングの生データから解析用の遺伝子型ファイルまで、次の形式を取り上げます。

- **汎用形式**（txt、tsv、csv）。表形式のデータや結果を保存します。
- **配列形式**（FASTA、FASTQ）。DNA 配列を保存し、FASTQ では品質スコアも記録します。
- **アラインメント形式**（SAM/BAM）。マッピングしたリードを保存します。
- **変異・遺伝子型形式**（VCF、PLINK 形式）。遺伝的変異と判定した遺伝子型を保存します。
- **インピュテーション後の形式**（bgen、pgen）。形式に応じて遺伝子型の確率やドサージを保存します。

シーケンシング、変異検出、品質管理、統計解析の各段階で、それぞれの形式が異なる役割を果たします。例と参考資料を使って構造と用途を見ていきましょう。

---


**このページの目次**

[TOC]

---


## 汎用データ形式 {#data-formats-for-general-purposes}

---


### txt {#txt}
プレーンテキストは、構造を定めないデータを保存する最も基本的な形式です。ゲノム解析ではメモ、説明文、ログなど、特定の構造を必要としない情報の保存に使います。人がそのまま読めるシンプルな形式で、標準的なコマンドラインツールで簡単に処理できます。

!!! example "`.txt`"
    ```
    cat sample_text.txt 
    Lorem ipsum dolor sit amet, consectetur adipiscing elit. In ut sem congue, tristique tortor et, ullamcorper elit. Nulla elementum, erat ac fringilla mattis, nisi tellus euismod dui, interdum laoreet orci velit vel leo. Vestibulum neque mi, pharetra in tempor id, malesuada at ipsum. Duis tellus enim, suscipit sit amet vestibulum in, ultricies vitae erat. Proin consequat id quam sed sodales. Ut a magna non tellus dictum aliquet vitae nec mi. Suspendisse potenti. Vestibulum mauris sem, viverra ac metus sed, scelerisque ornare arcu. Vivamus consequat, libero vitae aliquet tempor, lorem leo mattis arcu, et viverra erat ligula sit amet tortor. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia curae; Class aptent taciti sociosqu ad litora torquent per conubia nostra, per inceptos himenaeos. Praesent ut massa ac tortor lobortis placerat. Pellentesque aliquam tortor augue, at rutrum magna molestie et. Etiam congue nulla in venenatis congue. Nunc ac felis pharetra, cursus leo et, finibus eros.
    ```
    ランダムな文章の生成には次を使いました。 https://www.lipsum.com/

---


### tsv {#tsv}
TSV（Tab-Separated Values）は列をタブで区切る表形式です。ゲノムデータではカンマよりタブが値に含まれにくく、カンマを含むデータも扱いやすいため、バイオインフォマティクスでよく使います。変異のアノテーション、関連検定の結果など構造化されたゲノムデータの保存に適しています。表計算ソフトで開いたり、`awk` や `cut` などで処理したりできます。


!!! example "`.tsv`"
    ```
    head sample_data.tsv
    #CHROM	POS	ID	REF	ALT	A1	FIRTH?	TEST	OBS_CT	OR	LOG(OR)_SE	Z_STAT	P	ERRCODE
    1	13273	1:13273:G:C	G	C	C	N	ADD	503	0.750168	0.280794	-1.02373	0.305961	.
    1	14599	1:14599:T:A	T	A	A	N	ADD	503	1.80972	0.231595	2.56124	0.0104299	.
    1	14604	1:14604:A:G	A	G	G	N	ADD	503	1.80972	0.231595	2.56124	0.0104299	.
    1	14930	1:14930:A:G	A	G	G	N	ADD	503	1.70139	0.240245	2.21209	0.0269602	.
    1	69897	1:69897:T:C	T	C	T	N	ADD	503	1.58002	0.194774	2.34855	0.0188466	.
    1	86331	1:86331:A:G	A	G	G	N	ADD	503	1.47006	0.236102	1.63193	0.102694	.
    1	91581	1:91581:G:A	G	A	A	N	ADD	503	0.924422	0.122991	-0.638963	0.522847	.
    1	122872	1:122872:T:G	T	G	G	N	ADD	503	1.07113	0.180776	0.380121	0.703856	.
    1	135163	1:135163:C:T	C	T	T	N	ADD	503	0.711822	0.23908	-1.42182	0.155079	.
    ```

---


### csv {#csv}
CSV（Comma-Separated Values）は列をカンマで区切る一般的な表形式です。多くの解析で標準的に使われ、表計算ソフトや統計ソフトに簡単に取り込めます。ゲノム解析では要約統計量、表現型データ、解析結果などの保存に使います。値自体にカンマがあると特別な処理が必要になるため、TSV が好まれることもあります。


!!! example "`.csv`"
    ```
    head sample_data.csv 
    #CHROM,POS,ID,REF,ALT,A1,FIRTH?,TEST,OBS_CT,OR,LOG(OR)_SE,Z_STAT,P,ERRCODE
    1,13273,1:13273:G:C,G,C,C,N,ADD,503,0.750168,0.280794,-1.02373,0.305961,.
    1,14599,1:14599:T:A,T,A,A,N,ADD,503,1.80972,0.231595,2.56124,0.0104299,.
    1,14604,1:14604:A:G,A,G,G,N,ADD,503,1.80972,0.231595,2.56124,0.0104299,.
    1,14930,1:14930:A:G,A,G,G,N,ADD,503,1.70139,0.240245,2.21209,0.0269602,.
    1,69897,1:69897:T:C,T,C,T,N,ADD,503,1.58002,0.194774,2.34855,0.0188466,.
    1,86331,1:86331:A:G,A,G,G,N,ADD,503,1.47006,0.236102,1.63193,0.102694,.
    1,91581,1:91581:G:A,G,A,A,N,ADD,503,0.924422,0.122991,-0.638963,0.522847,.
    1,122872,1:122872:T:G,T,G,G,N,ADD,503,1.07113,0.180776,0.380121,0.703856,.
    1,135163,1:135163:C:T,C,T,T,N,ADD,503,0.711822,0.23908,-1.42182,0.155079,.
    ```

---

    
## バイオインフォマティクスのデータ形式 {#data-formats-in-bioinformatics}

GWAS 用の遺伝子型データを作成する典型的な流れを示します。

<img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/42c1f84a-ccc4-4fbe-96ab-366127fa5059">

---


## 配列 {#sequence}

---


### fasta {#fasta}
FASTA は核酸配列（DNA、RNA）やアミノ酸配列（タンパク質）などを表すテキスト形式です。各配列の先頭には `>` で始まるヘッダー行があり、識別子と任意の説明が続きます。その後の 1 行以上に配列本体を記録します。参照ゲノム、遺伝子配列、アセンブルしたコンティグの保存に使われる基本的な形式で、読みやすく、多くのツールが対応しています。
!!! example "`.fa` または `.fasta`"
   ```
   >SEQ_ID
   GATTTGGGGTTCAAAGCAGTATCGATCAAATAGTAAATCCATTTGTTCAACTCACAGTTT
   ```

---

   
### fastq {#fastq}
FASTQ は塩基配列と塩基ごとの品質スコアを保存するテキスト形式です。各レコードは 4 行で、順に（1）`@` で始まる配列識別子、（2）塩基配列、（3）`+` で始まる区切り行（識別子の再掲は任意）、（4）ASCII 文字で符号化した品質スコアを記録します。シーケンサーの標準的な出力形式で、品質管理、リードの選別、その後のアラインメントに使います。品質スコアから各塩基の判定の信頼性を評価できます。

!!! example "`.fastq`"
    ```
    @SEQ_ID
    GATTTGGGGTTCAAAGCAGTATCGATCAAATAGTAAATCCATTTGTTCAACTCACAGTTT
    +
    !''*((((***+))%%%++)(%%%%).1***-+*''))**55CCF>>>>>>CCCCCCC65
    ```    
    参考資料　https://en.wikipedia.org/wiki/FASTQ_format

---


## アラインメント {#alignment}

---


### SAM/BAM {#sambam}
SAM（Sequence Alignment/Map）は参照ゲノムへのアラインメントを保存するタブ区切りのテキスト形式です。ヘッダー部には参照配列、リードグループ、プログラムなどの情報があり、アラインメント部にはリードのアラインメントごとに 1 行で、位置、CIGAR 文字列、品質スコア、任意のタグなどが記録されます。BAM は SAM を圧縮したバイナリ形式で、保存効率が高く処理も高速です。SAM/BAM は BWA や Bowtie2 などの標準的な出力形式で、変異検出、カバレッジ解析、可視化に使います。大規模解析ではファイルが小さく入出力の速い BAM が好まれます。

!!! example "`.sam`"
    ```
    @HD VN:1.6 SO:coordinate
    @SQ SN:ref LN:45
    r001 99 ref 7 30 8M2I4M1D3M = 37 39 TTAGATAAAGGATACTG *
    r002 0 ref 9 30 3S6M1P1I4M * 0 0 AAAAGATAAGGATA *
    r003 0 ref 9 30 5S6M * 0 0 GCCTAAGCTAA * SA:Z:ref,29,-,6H5M,17,0;
    r004 0 ref 16 30 6M14N5M * 0 0 ATAGCTTCAGC *
    r003 2064 ref 29 17 6H5M * 0 0 TAGGC * SA:Z:ref,9,+,5S6M,30,1;
    r001 147 ref 37 30 9M = 7 -39 CAGCGGCAT * NM:i:1
    ```
    参考資料　https://samtools.github.io/hts-specs/SAMv1.pdf

---


## 変異と遺伝子型 {#variant-and-genotype}

---


### vcf / vcf.gz / vcf.gz.tbi {#vcf-vcfgz-vcfgztbi}
VCF（Variant Call Format）は遺伝的変異と遺伝子型情報を保存するテキスト形式です。（1）`##` で始まり、形式、参照ゲノム、フィールド定義を記すメタ情報行、（2）`#CHROM` で始まる列名のヘッダー行、（3）染色体、位置、参照アレル、代替アレル、品質指標、各サンプルの遺伝子型などを含むデータ行からなります。変異検出の標準形式で、多くの後続ツールが対応しています。容量を抑えるため `.vcf.gz` として gzip 互換形式で圧縮することが多く、`.tbi`（tabix インデックス）があればファイル全体を読まずに特定のゲノム領域に高速にアクセスできます。

!!! example "`.vcf`"
    ```
    ##fileformat=VCFv4.2
    ##fileDate=20090805
    ##source=myImputationProgramV3.1
    ##reference=file:///seq/references/1000GenomesPilot-NCBI36.fasta
    ##contig=<ID=20,length=62435964,assembly=B36,md5=f126cdf8a6e0c7f379d618ff66beb2da,species="Homo sapiens",taxonomy=x>
    ##phasing=partial
    ##INFO=<ID=NS,Number=1,Type=Integer,Description="Number of Samples With Data">
    ##INFO=<ID=DP,Number=1,Type=Integer,Description="Total Depth">
    ##INFO=<ID=AF,Number=A,Type=Float,Description="Allele Frequency">
    ##INFO=<ID=AA,Number=1,Type=String,Description="Ancestral Allele">
    ##INFO=<ID=DB,Number=0,Type=Flag,Description="dbSNP membership, build 129">
    ##INFO=<ID=H2,Number=0,Type=Flag,Description="HapMap2 membership">
    ##FILTER=<ID=q10,Description="Quality below 10">
    ##FILTER=<ID=s50,Description="Less than 50% of samples have data">
    ##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">
    ##FORMAT=<ID=GQ,Number=1,Type=Integer,Description="Genotype Quality">
    ##FORMAT=<ID=DP,Number=1,Type=Integer,Description="Read Depth">
    ##FORMAT=<ID=HQ,Number=2,Type=Integer,Description="Haplotype Quality">
    #CHROM POS ID REF ALT QUAL FILTER INFO FORMAT NA00001 NA00002 NA00003
    20 14370 rs6054257 G A 29 PASS NS=3;DP=14;AF=0.5;DB;H2 GT:GQ:DP:HQ 0|0:48:1:51,51 1|0:48:8:51,51 1/1:43:5:.,.
    20 17330 . T A 3 q10 NS=3;DP=11;AF=0.017 GT:GQ:DP:HQ 0|0:49:3:58,50 0|1:3:5:65,3 0/0:41:3
    20 1110696 rs6040355 A G,T 67 PASS NS=2;DP=10;AF=0.333,0.667;AA=T;DB GT:GQ:DP:HQ 1|2:21:6:23,27 2|1:2:0:18,2 2/2:35:4
    20 1230237 . T . 47 PASS NS=3;DP=13;AA=T GT:GQ:DP:HQ 0|0:54:7:56,60 0|0:48:4:51,51 0/0:61:2
    20 1234567 microsat1 GTC G,GTCT 50 PASS NS=3;DP=9;AA=G GT:GQ:DP 0/1:35:4 0/2:17:2 1/1:40:3
    ```
    参考資料　https://samtools.github.io/hts-specs/VCFv4.2.pdf

---


### PLINK 形式 {#plink-format}

PLINK は GWAS や集団遺伝学の解析で広く使われるソフトウェアです。遺伝子型データは次の 3 要素からなります。

1. **個人情報**。サンプル識別子、家系関係、性別、表現型
2. **変異情報**。染色体、位置、変異 ID、アレル情報
3. **遺伝子型行列**。サンプルごと、変異ごとに判定された遺伝子型

PLINK は目的に応じて複数のファイル形式の組み合わせに対応しています。

1. **ped / map**。従来のテキスト形式で、読みやすい反面、容量が大きくなります。
2. **fam / bim / bed**。保存効率と処理速度に優れた PLINK 1.9 のバイナリ形式です。
3. **psam / pvar / pgen**。PLINK 2.0 の標準形式で、メタデータを拡張し効率を高めています。

下図は 3 つの要素が PLINK ファイルにどのように格納されるかを示します。


<img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/70dc5c9c-5096-41af-95ee-4f925483a93c">

---




### ped / map {#ped-map}

**`.ped`（PLINK/MERLIN/Haploview のテキスト形式の家系・遺伝子型表）**

PED は PLINK で家系情報と遺伝子型を保存する従来の標準テキスト形式です。ヘッダーはなく、1 サンプルにつき 1 行です。変異数を V とすると各行に 2V+6 個のフィールドがあります。先頭 6 列は `.fam` ファイルと同じで、家系 ID、個人 ID、父親 ID、母親 ID、性別、表現型です。残りは遺伝子型で、7～8 列目が最初の変異の 2 アレル、9～10 列目が次の変異の 2 アレルという順です。0 は欠測を表します。読みやすい一方、変異が多いと非常に大きくなるため、大規模解析にはバイナリの BED が好まれます。

!!! example "`.ped`"
    ```
    # check the first 16 rows and 16 columns of the ped file
    cut -d " " -f 1-16 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.ped | head
    0 HG00403 0 0 0 -9 G G T T A A G A C C
    0 HG00404 0 0 0 -9 G G T T A A G A T C
    0 HG00406 0 0 0 -9 G G T T A A G A T C
    0 HG00407 0 0 0 -9 G G T T A A A A C C
    0 HG00409 0 0 0 -9 G G T T A A G A C C
    0 HG00410 0 0 0 -9 G G T T A A G A C C
    0 HG00419 0 0 0 -9 G G T T A A A A T C
    0 HG00421 0 0 0 -9 G G T T A A G A C C
    0 HG00422 0 0 0 -9 G G T T A A G A C C
    0 HG00428 0 0 0 -9 G G T T A A G A C C
    0 HG00436 0 0 0 -9 G G A T G A A A C C
    0 HG00437 0 0 0 -9 C G T T A A G A C C
    0 HG00442 0 0 0 -9 G G T T A A G A C C
    0 HG00443 0 0 0 -9 G G T T A A G A C C
    0 HG00445 0 0 0 -9 G G T T A A G A C C
    0 HG00446 0 0 0 -9 C G T T A A G A T C
    ```

**`.map`（PLINK テキスト形式の変異情報ファイル）**

MAP は PED と対になる変異情報ファイルです。ヘッダーのないテキスト形式で、1 変異 1 行、各行に 3～4 個のフィールドがあります。

- **染色体コード**。染色体番号またはコンティグ名です。PLINK 1.9 はコンティグ名に対応しますが、古いプログラムでは使えないことがあります。
- **変異識別子**。SNP ID または変異名です（rs 番号、染色体:位置:REF:ALT など）。
- **遺伝距離**。モルガンまたはセンチモルガン単位の位置です。任意項目で、不明なら 0 で代用できます。
- **塩基対座標**。染色体上の物理的位置です。

MAP に各変異のゲノム座標と識別子、PED に実際の遺伝子型が入ります。両者を合わせて PLINK のテキスト形式の遺伝子型データとなります。

!!! example "`.map`"
    ```
    head 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.map
    1       1:13273:G:C     0       13273
    1       1:14599:T:A     0       14599
    1       1:14604:A:G     0       14604
    1       1:14930:A:G     0       14930
    1       1:69897:T:C     0       69897
    1       1:86331:A:G     0       86331
    1       1:91581:G:A     0       91581
    1       1:122872:T:G    0       122872
    1       1:135163:C:T    0       135163
    1       1:233473:C:G    0       233473
    ```

参考資料 [https://www.cog-genomics.org/plink/1.9/formats](https://www.cog-genomics.org/plink/1.9/formats)

---

### bed / fam / bim {#bed-fam-bim}

BED/FAM/BIM は PED/MAP と同じ情報を、より小さな容量で高速に扱えるようにしたバイナリ形式のファイルセットです。次の 3 ファイルを一緒に使います。

- **`.fam`（家系ファイル）**。サンプルごとに家系 ID、個人 ID、父親 ID、母親 ID、性別、表現型を 1 行に記録します。PED の先頭 6 列と同じです。

- **`.bim`（変異ファイル）**。変異ごとに染色体、変異 ID、遺伝距離、塩基対位置、アレル 1、アレル 2 を 1 行に記録します。MAP に 2 つのアレルを追加した形です。

- **`.bed`（バイナリファイル）**。判定された遺伝子型を 1 つにつき 2 ビットで記録し、テキスト形式の PED よりも大幅に容量を抑えます。先頭の 3 バイト（0x6c、0x1b、0x01）に遺伝子型データのブロックが続きます。

BED はファイルサイズが小さく（多くの場合 PED の 1/10～1/100）、入出力も速いので、大規模データに適した PLINK 1.9 の標準形式です。

```
-rw-r----- 1 yunye yunye 135M Dec 23 11:45 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bed
-rw-r----- 1 yunye yunye  36M Dec 23 11:46 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
-rw-r----- 1 yunye yunye 9.4K Dec 23 11:46 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.fam
-rw-r--r-- 1 yunye yunye  32M Dec 27 17:51 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.map
-rw-r--r-- 1 yunye yunye 2.2G Dec 27 17:51 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.ped
```

!!! example "`.fam`"
    ```
    head 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.fam
    0 HG00403 0 0 0 -9
    0 HG00404 0 0 0 -9
    0 HG00406 0 0 0 -9
    0 HG00407 0 0 0 -9
    0 HG00409 0 0 0 -9
    0 HG00410 0 0 0 -9
    0 HG00419 0 0 0 -9
    0 HG00421 0 0 0 -9
    0 HG00422 0 0 0 -9
    0 HG00428 0 0 0 -9
    ```

!!! example "`.bim`"
    ```
    head 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
    1       1:13273:G:C     0       13273   C       G
    1       1:14599:T:A     0       14599   A       T
    1       1:14604:A:G     0       14604   G       A
    1       1:14930:A:G     0       14930   G       A
    1       1:69897:T:C     0       69897   C       T
    1       1:86331:A:G     0       86331   G       A
    1       1:91581:G:A     0       91581   A       G
    1       1:122872:T:G    0       122872  G       T
    1       1:135163:C:T    0       135163  T       C
    1       1:233473:C:G    0       233473  G       C
    ```

!!! example "`.bed`"
    BED は二アレル変異の遺伝子型をバイナリで表します。先頭 3 バイト（0x6c、0x1b、0x01）でファイル形式を識別します。変異数を V、サンプル数を N とすると、その後には変異ごとに N/4 バイト（端数切り上げ）のブロックが V 個並びます。各ブロックはその変異の全員分の遺伝子型を 2 ビットずつで表します。00 はアレル 1 のホモ接合、01 は欠測、10 はヘテロ接合、11 はアレル 2 のホモ接合です。最下位のビット対から読みます。アレル 1 と 2 は BIM の第 5 列と第 6 列に対応します。1:14930:A:G の 504 人分を復号すると GG が 4 人、GA が 407 人、AA が 91 人、欠測が 2 人です。
    ```
    hexdump -C 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bed | head
    00000000  6c 1b 01 ff ff bf bf ff  ff ff ef fb ff ff ff fe  |l...............|
    00000010  ff ff ff ff fb ff bb ff  ff fb af ff ff fe fb ff  |................|
    00000020  ff ff ff fe ff ff ff ff  ff bf ff ff ef ff ff ef  |................|
    00000030  bb ff ff ff ff ff ff ff  fa ff ff ff ff ff ff ff  |................|
    00000040  ff ff ff fb ff ff ff ff  ff ff ff ff ff ff ff ef  |................|
    00000050  ff ff ff fb fe ef fe ff  ff ff ff eb ff ff fe fe  |................|
    00000060  ff ff fe ff bf ff fa fb  fb eb be ff ff 3b ff be  |.............;..|
    00000070  fe be bf ef fe ff ef ee  ff ff bf ea fe bf fe ff  |................|
    00000080  bf ff ff ef ff ff ff ff  ff fa ff ff eb ff ff ff  |................|
    00000090  ff ff fb fe af ff bf ff  ff ff ff ff ff ff ff ff  |................|
    ```

参考資料 [https://www.cog-genomics.org/plink/1.9/formats](https://www.cog-genomics.org/plink/1.9/formats)

---

## インピュテーション後のドサージ {#imputation-dosage}

---


### bgen / bgi {#bgen-bgi}

BGEN（Binary GENotype）はインピュテーション後の確率情報を保存できるバイナリ形式です。二倍体の二アレル変異なら、遺伝子型確率（参照ホモ接合、ヘテロ接合、代替ホモ接合の各確率）からアレルドサージ（代替アレル数の期待値、0～2）を求められます。1000 ゲノムプロジェクトなどの参照パネルを使った結果や UK Biobank のインピュテーション結果などに使われます。位相情報の有無にかかわらず大規模データを効率よく保存できます。`.bgi` は BGEN の特定のゲノム領域に高速にアクセスするためのインデックスです。

参考資料 [https://www.well.ox.ac.uk/~gav/bgen_format/](https://www.well.ox.ac.uk/~gav/bgen_format/)

---


### pgen / psam / pvar {#pgen-psam-pvar}

PGEN/PSAM/PVAR は旧来の BED/FAM/BIM に代わる PLINK 2.0 の標準形式です。次の 3 ファイルを組み合わせて使います。

- **`.psam`（サンプルファイル）**。`.fam` に似たサンプル情報に加え、拡張メタデータに対応します。
- **`.pvar`（変異ファイル）**。`.bim` に似た変異情報に加え、拡張メタデータに対応します。
- **`.pgen`（遺伝子型ファイル）**。判定済みの遺伝子型やインピュテーション後のドサージをバイナリで保存します。

**注意**。ここで扱う `pgen` のドサージは個人ごとに 0～2 のスカラー値です。BGEN のように遺伝子型確率の分布全体（長さ 3 のベクトル）やアレル確率行列（2×2）をそのまま保存できません。このため `pgen` のドサージから `bgen` にあった確率情報全体を復元することはできません。確率情報を残すには BGEN が適しています。

参考資料 [https://www.cog-genomics.org/plink/2.0/formats#pgen](https://www.cog-genomics.org/plink/2.0/formats#pgen)

---


## 重要用語 {#key-terms}

VCF、PLINK、FASTA、FASTQ、BAM、BGEN、遺伝子型インピュテーション、遺伝子型ドサージ、GWAS 要約統計量

---


## まとめ {#summary}

<img width="746" alt="Screen Shot 2022-03-28 at 16 45 56" src="https://user-images.githubusercontent.com/40289485/160350838-63da9633-2c74-49dd-889e-03392735463f.png">

---

## 参考文献 {#references}

- Danecek, P., et al. (2021). Twelve years of SAMtools and BCFtools. *GigaScience*, 10(2), giab008.
- Purcell, S., et al. (2007). PLINK: a tool set for whole-genome association and population-based linkage analyses. *AJHG*, 81(3), 559-575.
- Chang, C. C., et al. (2015). Second-generation PLINK. *GigaScience*, 4(1), s13742-015-0047-8.

## 訂正 {#correction}

- **2026-12-21 · A01** BED のビット対と最初の SNP の遺伝子型別の人数を修正しました。
