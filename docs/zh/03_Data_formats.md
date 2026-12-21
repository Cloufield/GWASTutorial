---
module_id: 03_Data_formats
type: concept
title: 数据格式
prerequisites: []
concepts:
  - VCF
  - PLINK
  - BGEN
  - genotype imputation
---

# 数据格式 {#data-format}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../03_Data_formats/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


## 概述 {#overview}

本章简要介绍复杂性状基因组分析和全基因组关联研究（GWAS）中最常用的数据格式。分析各阶段使用的文件格式不同，每种格式都针对特定用途优化，熟悉它们是处理基因组数据的基础。

本章覆盖从原始测序数据到可供分析的基因型文件的完整流程。

- **通用格式**（txt、tsv、csv）存储表格数据和结果。
- **序列格式**（FASTA、FASTQ）存储原始 DNA 序列和质量分数。
- **比对格式**（SAM/BAM）存储已定位到参考序列的测序读段。
- **变异与基因型格式**（VCF、PLINK 格式）存储遗传变异及基因型判定结果。
- **填充剂量格式**（bgen、pgen）存储填充后的基因型概率或相应剂量。

从测序到变异检测、质控和统计分析，各种格式各有用途。本章通过示例和参考资料说明其结构与用法。

---


**本页目录**

[TOC]

---


## 通用数据格式 {#data-formats-for-general-purposes}

---


### txt {#txt}
纯文本文件是存储非结构化数据最基本的格式。基因组分析中常用来保存笔记、文档、日志等无需特定结构的文本信息。这种格式简单易读，也便于用标准命令行工具处理。

!!! example "`.txt`"
    ```
    cat sample_text.txt 
    Lorem ipsum dolor sit amet, consectetur adipiscing elit. In ut sem congue, tristique tortor et, ullamcorper elit. Nulla elementum, erat ac fringilla mattis, nisi tellus euismod dui, interdum laoreet orci velit vel leo. Vestibulum neque mi, pharetra in tempor id, malesuada at ipsum. Duis tellus enim, suscipit sit amet vestibulum in, ultricies vitae erat. Proin consequat id quam sed sodales. Ut a magna non tellus dictum aliquet vitae nec mi. Suspendisse potenti. Vestibulum mauris sem, viverra ac metus sed, scelerisque ornare arcu. Vivamus consequat, libero vitae aliquet tempor, lorem leo mattis arcu, et viverra erat ligula sit amet tortor. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia curae; Class aptent taciti sociosqu ad litora torquent per conubia nostra, per inceptos himenaeos. Praesent ut massa ac tortor lobortis placerat. Pellentesque aliquam tortor augue, at rutrum magna molestie et. Etiam congue nulla in venenatis congue. Nunc ac felis pharetra, cursus leo et, finibus eros.
    ```
    随机文本由以下工具生成 https://www.lipsum.com/

---


### tsv {#tsv}
制表符分隔值（tab-separated values，TSV）以制表符分列。基因组数据中制表符比逗号少见，因此 TSV 在数据可能含逗号时更可靠，在生物信息学中应用广泛。它尤其适合存储变异注释、关联检验结果等结构化数据，电子表格软件可以直接读取，也可用 `awk`、`cut` 等命令行工具处理。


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
逗号分隔值（comma-separated values，CSV）以逗号分列，在许多数据分析流程中是标准格式，易于导入电子表格和统计软件。基因组分析常用 CSV 存储汇总统计量、表型数据和分析结果。若数据本身含逗号，CSV 可能需要特殊处理，因此有时会优先使用 TSV。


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


## 生物信息学数据格式 {#data-formats-in-bioinformatics}

下图展示为全基因组关联分析生成基因型数据的典型流程。

<img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/42c1f84a-ccc4-4fbe-96ab-366127fa5059">

---


## 序列 {#sequence}

---


### fasta {#fasta}
FASTA 用文本表示核苷酸序列（DNA/RNA）或氨基酸序列（蛋白质）。每条记录先有一行以 `>` 开头的标题，后接序列标识符及可选描述，接下来一行或多行为序列本身。FASTA 用于存储参考基因组、基因序列和组装后的重叠群（contig），格式简单易读，得到生物信息学工具广泛支持。
!!! example "`.fa` 或 `.fasta`"
   ```
   >SEQ_ID
   GATTTGGGGTTCAAAGCAGTATCGATCAAATAGTAAATCCATTTGTTCAACTCACAGTTT
   ```

---


### fastq {#fastq}
FASTQ 用文本存储核苷酸序列及每个碱基的质量分数。每条记录占四行，依次为（1）以 `@` 开头的序列标识符，（2）核苷酸序列，（3）以 `+` 开头的分隔行（可附标识符），（4）用 ASCII 字符编码的质量分数。FASTQ 是测序仪的标准输出格式，用于质控、读段过滤和下游比对。质量分数用于评估每个碱基判读的可靠性。

!!! example "`.fastq`"
    ```
    @SEQ_ID
    GATTTGGGGTTCAAAGCAGTATCGATCAAATAGTAAATCCATTTGTTCAACTCACAGTTT
    +
    !''*((((***+))%%%++)(%%%%).1***-+*''))**55CCF>>>>>>CCCCCCC65
    ```    
    参考资料 https://en.wikipedia.org/wiki/FASTQ_format

---


## 比对 {#alignment}

---


### SAM/BAM {#sambam}
SAM（Sequence Alignment/Map）是用制表符分隔的文本格式，存储序列与参考基因组的比对结果。头部记录参考序列、读段组和程序等元数据，比对部分每行记录一次读段比对，包含定位位置、CIGAR 字符串、质量分数和可选标签。BAM 是 SAM 的压缩二进制版本，更省空间，处理更快。SAM/BAM 是 BWA、Bowtie2 等比对工具的标准输出，可用于变异检测、覆盖度分析和可视化。BAM 文件较小、读写较快，大规模分析通常优先使用。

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
    参考资料 https://samtools.github.io/hts-specs/SAMv1.pdf

---


## 变异和基因型 {#variant-and-genotype}

---


### vcf / vcf.gz / vcf.gz.tbi {#vcf-vcfgz-vcfgztbi}
变异检出格式（Variant Call Format，VCF）用文本存储遗传变异及基因型信息。文件包括（1）以 `##` 开头的元信息行，描述文件格式、参考基因组和字段定义，（2）以 `#CHROM` 开头、列出列名的表头行，（3）数据行，记录染色体、位置、参考与替代等位基因、质量指标和各样本的基因型判定。VCF 是变异检测流程的标准格式，大多数下游工具都能使用。为节省空间，常以 gzip 压缩为 `.vcf.gz`。借助 `.tbi`（tabix 索引）文件，可快速随机访问特定基因组区域，无需读取整个文件。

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
    参考资料 https://samtools.github.io/hts-specs/VCFv4.2.pdf

---


### PLINK 格式 {#plink-format}

PLINK 广泛用于全基因组关联研究和群体遗传学分析。PLINK 基因型数据包含三个基本部分。

1. **个体信息**包括样本标识符、家系关系、性别和表型。
2. **变异信息**包括染色体、位置、变异 ID 和等位基因。
3. **基因型矩阵**记录每个样本在每个变异处的基因型。

PLINK 支持多套文件格式，针对不同场景优化。

1. **ped / map** 为原始文本格式，便于阅读但文件较大。
2. **fam / bim / bed** 为 PLINK 1.9 二进制文件组，存储高效、处理快速。
3. **psam / pvar / pgen** 为 PLINK 2.0 原生格式，扩展了元数据支持，效率更高。

下图说明 PLINK 文件如何组织这三部分信息。


<img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/70dc5c9c-5096-41af-95ee-4f925483a93c">

---




### ped / map {#ped-map}

**`.ped`（PLINK/MERLIN/Haploview 文本家系及基因型表）**

PED 是 PLINK 存储样本家系和基因型的原始标准文本格式。无表头，每个样本占一行。设变异数为 V，每行有 2V+6 个字段。前六个与 `.fam` 文件相同，依次为家系 ID、个体 ID、父亲 ID、母亲 ID、性别、表型。后面记录基因型，第 7–8 列为第一个变异的两个等位基因，第 9–10 列为第二个变异，以此类推。值 '0' 表示缺失。PED 易读，但变异多时体积很大，因此大规模分析优先采用二进制 BED 格式。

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

**`.map`（PLINK 文本文件组中的变异信息文件）**

MAP 是与 PED 配套的变异信息文本文件。无表头，每个变异占一行，每行有 3–4 个字段。

- **染色体代码**为染色体编号或重叠群名称（PLINK 1.9 支持重叠群名，旧版程序未必支持）。
- **变异标识符**为 SNP ID 或变异名，如 rs 编号或 chromosome:position:ref:alt。
- **遗传距离**以摩尔根或厘摩尔根表示位置，可选。未知时可用 '0' 占位。
- **碱基对坐标**为染色体上的物理位置。

MAP 提供每个变异的基因组坐标和标识符，PED 存储实际基因型。两者合起来构成完整的 PLINK 文本基因型数据。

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

参考资料 [https://www.cog-genomics.org/plink/1.9/formats](https://www.cog-genomics.org/plink/1.9/formats)

---

### bed / fam / bim {#bed-fam-bim}

BED/FAM/BIM 文件组是 PED/MAP 的二进制实现，包含相同信息，存储更高效、处理更快。三个文件分工如下。

- **`.fam`（家系文件）**每个样本一行，包含家系 ID、个体 ID、父亲 ID、母亲 ID、性别和表型，与 PED 前六列相同。

- **`.bim`（变异文件）**每个变异一行，记录染色体、变异 ID、遗传距离、碱基对位置、等位基因 1 和等位基因 2。与 MAP 相似，但多了两个等位基因字段。

- **`.bed`（二进制文件）**以二进制存储基因型，每个基因型只占 2 位，比文本 PED 小得多。文件以 3 字节的魔数（0x6c, 0x1b, 0x01）开头，之后为基因型数据块。

BED 是 PLINK 1.9 的标准分析格式，文件通常仅为 PED 的 1/10 到 1/100，读写更快，这对大规模基因组数据处理尤为重要。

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
    BED 以二进制表示双等位变异的基因型。前三个字节是识别格式的魔数（0x6c, 0x1b, 0x01）。其余部分是 V 个数据块（每个变异一块），每块占 N/4 字节（向上取整），其中 V 为变异数，N 为样本数。每块存储该变异在所有样本中的基因型，每个基因型占两位（00 为等位基因 1 纯合，01 缺失，10 杂合，11 为等位基因 2 纯合）。先读最低有效位对。等位基因 1 和 2 分别对应 BIM 第 5、6 列。位点 1:14930:A:G 的 504 个基因型解码为 4 个 GG、407 个 GA、91 个 AA 和 2 个缺失。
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

参考资料 [https://www.cog-genomics.org/plink/1.9/formats](https://www.cog-genomics.org/plink/1.9/formats)

---

## 填充后的基因型剂量 {#imputation-dosage}

---


### bgen / bgi {#bgen-bgi}

BGEN（Binary GENotype）是可保留完整概率信息的填充基因型二进制格式。它可记录基因型概率（参考纯合、杂合、替代纯合三种基因型各自的概率）或等位基因剂量（替代等位基因数的期望值，范围 0 至 2）。BGEN 常用于存储填充结果，如千人基因组计划参考面板的填充结果和 UK Biobank 填充数据。它支持已定相和未定相数据，适合高效存储大规模填充数据。`.bgi` 索引可快速随机访问 BGEN 文件中的特定基因组区域。

参考资料 [https://www.well.ox.ac.uk/~gav/bgen_format/](https://www.well.ox.ac.uk/~gav/bgen_format/)

---


### pgen / psam / pvar {#pgen-psam-pvar}

PGEN/PSAM/PVAR 是 PLINK 2.0 的原生基因型格式，用于取代旧的 BED/FAM/BIM 文件组。三个文件分工如下。

- **`.psam`（样本文件）**存储样本信息，类似 `.fam`，但支持更多元数据。
- **`.pvar`（变异文件）**存储变异信息，类似 `.bim`，但支持更多元数据。
- **`.pgen`（基因型文件）**存储二进制基因型，可保存确定的基因型或填充剂量。

**重要提示**：保存填充数据时，`pgen` 对每个个体仅存储剂量（0 到 2 的标量）。它不能像 BGEN 那样保留完整的基因型概率分布（长度为 3 的向量）或等位基因概率矩阵（2 × 2）。因此，无法从 `pgen` 文件还原 `bgen` 文件中的完整概率信息。如需保留完整概率，请优先使用 BGEN。

参考资料 [https://www.cog-genomics.org/plink/2.0/formats#pgen](https://www.cog-genomics.org/plink/2.0/formats#pgen)

---


## 关键术语 {#key-terms}

VCF、PLINK、FASTA、FASTQ、BAM、BGEN、基因型填充、基因型剂量、GWAS 汇总统计量

---


## 小结 {#summary}

<img width="746" alt="Screen Shot 2022-03-28 at 16 45 56" src="https://user-images.githubusercontent.com/40289485/160350838-63da9633-2c74-49dd-889e-03392735463f.png">

---

## 参考文献 {#references}

- Danecek, P., et al. (2021). Twelve years of SAMtools and BCFtools. *GigaScience*, 10(2), giab008.
- Purcell, S., et al. (2007). PLINK: a tool set for whole-genome association and population-based linkage analyses. *AJHG*, 81(3), 559-575.
- Chang, C. C., et al. (2015). Second-generation PLINK. *GigaScience*, 4(1), s13742-015-0047-8.

## 更正 {#correction}

- **2026-12-21 · A01** 更正 BED 位对和首个 SNP 的基因型计数。
