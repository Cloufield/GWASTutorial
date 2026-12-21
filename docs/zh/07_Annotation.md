---
module_id: 07_Annotation
type: hands_on
title: ANNOVAR 与 VEP 变异注释
prerequisites: [06_Association_tests]
produces: [annovar_input.txt]
primary_script: 0_format_sumstats.sh
tools: [annovar, vep]
concepts:
  - variant annotation
  - functional consequence
---

# 变异注释 {#variant-annotation}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../07_Annotation/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


变异注释（variant annotation）是为全基因组关联研究（GWAS）发现的遗传变异添加功能和生物学信息的过程。找到与性状相关的变异后，研究者可利用以下注释信息了解它们潜在的生物学后果。

- **基因位置**：变异可能影响哪些基因，位于外显子、内含子还是基因间区等。
- **功能后果**：变异是否影响蛋白质编码序列（错义、无义、同义）、调控区或非编码 RNA。
- **群体频率**：变异在不同群体中有多常见（可查 dbSNP、gnomAD、千人基因组计划等）。
- **致病性**：临床意义及疾病关联（如 ClinVar 的记录）。
- **保守性评分**：进化保守性和预测的功能影响（如 CADD、SIFT、PolyPhen）。

这些信息对确定后续研究优先关注的变异、理解生物学机制，以及将 GWAS 发现转化为个体化医疗和药物研发的具体依据至关重要。

---


**本页目录**

[TOC]

!!! info "注释"
    <img width="700" alt="变异注释示意图" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/980697e6-e2ae-40f6-821f-dca190e568d5">

---

## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **软件 ANNOVAR** —— 下载并解压（见[安装](#install)）。`refGene` 示例需要 **hg19** 的 `humandb`。
    - **软件 VEP**（可选）—— 见 [VEP](#vep) 一节。可使用 Docker 或本地安装。
    - **数据** —— GWAS 汇总统计量，例如[第 06 章](06_Association_tests.md) 生成的 `1kgeas.B1.glm.firth`（见[整理输入文件格式](#format-input-file)）。

---

## ANNOVAR {#annovar}

[ANNOVAR](https://annovar.openbioinformatics.org/en/latest/) 是一种简单高效的变异注释命令行工具。

本教程用 ANNOVAR 注释汇总统计量中的变异（hg19）。

---


### 安装 {#install}

从[这里](https://annovar.openbioinformatics.org/en/latest/user-guide/download/) 下载 ANNOVAR。需先注册，仅供个人、学术和非营利用途免费使用。

注册后你会收到包含下载链接的邮件。下载后按下列方式解压。

!!! example "解压 ANNOVAR 压缩包"

    ```bash
    tar -xvzf annovar.latest.tar.gz
    ```

为 hg19 添加 refGene 注释无需下载额外文件。

---


### 整理输入文件格式 {#format-input-file}

ANNOVAR 默认使用从 1 开始计数的坐标文件。

无论检验是否成功，最多选取 100,000 行双等位单核苷酸变异（SNV）做坐标注释。先对照参考基因组核实 REF。插入缺失变异需单独规范化并转换格式。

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

!!! info "加上 `-vcfinput` 选项后，ANNOVAR 也可读取 VCF 格式的输入文件。"

---



### 注释 {#annotation}
为变异添加基因信息。

!!! example "用 refGene 注释的最简示例"

    ```bash
    input=annovar_input.txt
    humandb=/home/he/tools/annovar/annovar/humandb
    table_annovar.pl ${input} ${humandb} -buildver hg19 -out myannotation -remove -protocol refGene -operation g -nastring . -polish
    ```

    这段历史 refGene 输出来自另一组 SNV。用更新后的关联分析结果作为输入时，坐标会有所不同。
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


### 其他数据库 {#additional-databases}

ANNOVAR 支持许多常用数据库，包括 `dbsnp`、`dbnsfp`、`clinvar`、`gnomad`、`1000g`、`cadd` 等。详见 [ANNOVAR 官方文档](https://annovar.openbioinformatics.org/en/latest/user-guide/download/)。

可在[上述链接](https://annovar.openbioinformatics.org/en/latest/user-guide/download/) 中查看表名（Table Name），用以下命令下载所需数据库。

!!! example "示例：从 ANNOVAR 下载 hg19 对应的 avsnp150"
    ```
    annotate_variation.pl -buildver hg19 -downdb -webfrom annovar avsnp150 humandb/
    ```

!!! example "使用多个数据库进行注释的示例"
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

[Ensembl VEP](https://www.ensembl.org/vep)（Variant Effect Predictor，变异效应预测工具）可注释转录本层面的后果、与调控区的重叠情况，还可选择添加频率或致病性信息。Ensembl [推荐在现代系统中使用 Docker 或 Singularity](https://useast.ensembl.org/info/docs/tools/vep/script/vep_download.html)，这样就不必自行安装 Perl、BioPerl、HTSlib 和 Ensembl API。

对提供的 GRCh37 文件 `vep_sample.vcf` 运行 `2_vep.sh`，生成 `vep_output.vcf`。

!!! note "所需数据和工具"

    - **Docker** —— [Docker Engine](https://www.docker.com/) 和镜像 [`ensemblorg/ensembl-vep`](https://hub.docker.com/r/ensemblorg/ensembl-vep/)。
    - **VEP 缓存和 FASTA（仅需一次）** —— 人类 GRCh37 数据量**很大**，下载并解压后占用约**几十 GB** 磁盘空间。保存在宿主机的 **`$HOME/vep_data`** 目录下，在容器中挂载为 **`/data`**。详见[下载和安装](https://useast.ensembl.org/info/docs/tools/vep/script/vep_download.html)。
    - **示例输入** —— 仓库中的 `07_Annotation/vep_sample.vcf`。

!!! tip "下载需要时间"

    视带宽而定，**`docker pull ensemblorg/ensembl-vep`** 可能需要几分钟。**`INSTALL.pl -a cf …`** 步骤会通过网络下载带索引的缓存和 FASTA，然后解压，可能还会转换缓存格式。完整安装人类 GRCh37 数据**预计耗时几十分钟到一个多小时甚至更久**，具体取决于网速、磁盘和 CPU。终端长时间停留在“downloading”或“unpacking”是正常现象。首次安装完成后，**`./2_vep.sh`** 仅读取本地缓存，处理 `vep_sample.vcf` 这样的小文件很快。

打开发行版目录（如有需要，将 **`115`** 换成你使用的 Ensembl 版本）。

[https://ftp.ensembl.org/pub/release-115/variation/indexed_vep_cache/](https://ftp.ensembl.org/pub/release-115/variation/indexed_vep_cache/)

---


### 快速配置（Docker 镜像与缓存） {#quick-setup-docker-image-cache}

1. 拉取镜像（见 Ensembl 指南的 [Docker 一节](https://useast.ensembl.org/info/docs/tools/vep/script/vep_download.html#docker)）。

!!! example "拉取 Ensembl VEP 的 Docker 镜像"

    ```bash
    docker pull ensemblorg/ensembl-vep
    ```

2. 安装 **GRCh37** 的缓存和 FASTA（**hg19**，与前面 ANNOVAR 示例使用同一参考基因组版本）。

!!! example "安装 GRCh37 缓存和 FASTA（仅需一次，下载量较大）"

    ```bash
    mkdir -p "$HOME/vep_data/tmp"
    docker run --rm -it \
      --user "$(id -u):$(id -g)" \
      -v "$HOME/vep_data:/data" \
      ensemblorg/ensembl-vep \
      INSTALL.pl -a cf -s homo_sapiens -y GRCh37 -c /data
    ```

- **`-a cf`** 选择缓存和 FASTA。**`-c /data`** 将所有文件存储在挂载卷中，替代镜像默认目录 `$HOME/.vep`。
- **`--user "$(id -u):$(id -g)"`** 指定运行用户。镜像中的 `vep` 用户通常无法写入绑定挂载的宿主机目录。UID/GID 不匹配时，`INSTALL.pl` 可能先显示“downloading”，随后在 **`/data/tmp/…`** 处报错。[`2_vep.sh`](https://github.com/cloufield/GWASTutorial/blob/main/07_Annotation/2_vep.sh) 使用相同的 `--user`，以便读取缓存并在此写入输出。

**可选做法**：在共享机器上安装时可用 **`-u 0`** 替代 `--user "$(id -u):$(id -g)"`。如果以后以镜像内的 `vep` 用户运行 `vep` 且不指定 `--user`，请确保**所有用户均可读缓存**（通常默认 `umask` 即可）。

**若安装中途失败**，请清空 `$HOME/vep_data` 后重复第 2 步。

---

### 运行教程脚本 {#run-the-tutorial-script}

配置完成后，在 `07_Annotation` 目录下运行以下命令。

!!! example "运行教程脚本（默认输入和输出）"

    ```bash
    ./2_vep.sh
    ```

脚本需要 Docker 和非空的 **`$VEP_DATA`** 目录（默认 **`$HOME/vep_data`**）。它用 `vep` 处理 **`vep_sample.vcf`**，写出 **`vep_output.vcf`**。用 **`sudo`** 运行时，默认缓存路径为 **`~<invoking-user>/vep_data`**（通过 **`SUDO_USER`** 获取），仍能匹配自己安装的缓存。若当前用户可以使用 Docker，建议**直接运行 `./2_vep.sh`，省去 sudo**。

!!! example "自定义缓存路径、输入 VCF 和输出 VCF"

    ```bash
    VEP_DATA=/path/to/vep_cache ./2_vep.sh
    INPUT_VCF="$PWD/my.vcf" OUT_VCF="$PWD/my_vep.vcf" ./2_vep.sh
    ```

`INPUT_VCF` 和 `OUT_VCF` 必须位于此目录下（挂载为 `/work`，可使用 `subdir/file.vcf` 等子路径）。

!!! example "`vep_output.vcf`（文件头和首个变异）"

    这是 Ensembl 115 GRCh37 对输入中首个变异的历史输出片段。元数据和注释随缓存和发行版本而变。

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


### 使用自己的数据生成较大的 VCF 文件 {#larger-vcfs-from-your-data}

采用与 ANNOVAR 部分相同的 PLINK2 风格文件（[`../06_Association_tests/1kgeas.B1.glm.firth`](06_Association_tests.md)）。

!!! example "从关联分析结果生成 VCF，再运行 `2_vep.sh`"

    ```bash
    awk 'BEGIN{OFS="\t"; print "##fileformat=VCFv4.2"; print "##reference=GRCh37"; print "#CHROM","POS","ID","REF","ALT","QUAL","FILTER","INFO"} \
      NR>1 && NR<=1001 {print $1,$2,$3,$4,$5,".","PASS","."}' \
      ../06_Association_tests/1kgeas.B1.glm.firth > vep_input.vcf
    INPUT_VCF="$PWD/vep_input.vcf" OUT_VCF="$PWD/vep_large_output.vcf" ./2_vep.sh
    ```

从 **`annovar_input.txt`**（空格分隔的 `Chr Start End Ref Alt`）中选取前约 1000 个变异。

!!! example "从 `annovar_input.txt` 生成 VCF，再运行 `2_vep.sh`"

    ```bash
    awk 'BEGIN{OFS="\t"; print "##fileformat=VCFv4.2"; print "##reference=GRCh37"; print "#CHROM","POS","ID","REF","ALT","QUAL","FILTER","INFO"} \
      NF>=5 && !/^#/ {id=$1":"$2":"$4":"$5; print $1,$2,id,$4,$5,".","PASS","."}' \
      annovar_input.txt | head -n 1003 > vep_from_annovar.vcf
    ```

（`head` 将输出限制为文件头和 1000 行变异。如需完整文件，请去掉 `head`。）

注释后的 VCF 在 **`INFO`** 中记录变异后果（如 **`CSQ`**）。更多选项见[运行 VEP](https://useast.ensembl.org/info/docs/tools/vep/script/vep_options.html) 和[示例](https://useast.ensembl.org/info/docs/tools/vep/script/vep_example.html)。

**不使用 Docker 时**，克隆 [ensembl-vep](https://github.com/Ensembl/ensembl-vep)，按[下载和安装](https://useast.ensembl.org/info/docs/tools/vep/script/vep_download.html) 指南运行 `perl INSTALL.pl`（首次下载缓存仍然量大且耗时）。

---

## 示例脚本 {#sample-script}

配置好相应注释工具后，在仓库根目录运行。VEP 默认使用自带的小型示例。

!!! example "注释命令"
    ```bash
    cd 07_Annotation
    bash 0_format_sumstats.sh
    bash 1_annovar.sh
    bash 2_vep.sh
    ```

辅助脚本包括 `0_format_sumstats.sh`、`1_annovar.sh` 和 `2_vep.sh`。

---

## 关键术语 {#key-terms}

变异注释、ANNOVAR、VEP、refGene、功能后果、GWAS 汇总统计量

---

## 参考文献 {#references}

### ANNOVAR {#annovar_1}

- **ANNOVAR**: Wang, K., Li, M., & Hakonarson, H. (2010). ANNOVAR: functional annotation of genetic variants from high-throughput sequencing data. *Nucleic Acids Research*, 38(16), e164. https://doi.org/10.1093/nar/gkq603

- **ANNOVAR 网站**：https://annovar.openbioinformatics.org/en/latest/

---


### VEP（变异效应预测工具） {#vep-variant-effect-predictor}

- **VEP**: McLaren, W., Gil, L., Hunt, S. E., Riat, H. S., Ritchie, G. R., Thormann, A., ... & Cunningham, F. (2016). The Ensembl Variant Effect Predictor. *Genome Biology*, 17(1), 1-14. https://doi.org/10.1186/s13059-016-0974-4

- **VEP 文档**：https://www.ensembl.org/info/docs/tools/vep/index.html

- **VEP 下载和安装（Docker、缓存、Singularity）**：https://useast.ensembl.org/info/docs/tools/vep/script/vep_download.html

---


### 通用注释资源 {#general-annotation-resources}

- **dbSNP**: Sherry, S. T., Ward, M. H., Kholodov, M., Baker, J., Phan, L., Smigielski, E. M., & Sirotkin, K. (2001). dbSNP: the NCBI database of genetic variation. *Nucleic Acids Research*, 29(1), 308-311. https://doi.org/10.1093/nar/29.1.308

- **ClinVar**: Landrum, M. J., Lee, J. M., Benson, M., Brown, G. R., Chao, C., Chitipiralla, S., ... & Maglott, D. R. (2018). ClinVar: improving access to variant interpretations and supporting evidence. *Nucleic Acids Research*, 46(D1), D1062-D1067. https://doi.org/10.1093/nar/gkx1153

- **gnomAD**: Karczewski, K. J., Francioli, L. C., Tiao, G., Cummings, B. B., Alföldi, J., Wang, Q., ... & MacArthur, D. G. (2020). The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature*, 581(7809), 434-443. https://doi.org/10.1038/s41586-020-2308-7

## 更正记录 {#correction}

- **2026-12-21 · A10** 提供默认的 GRCh37 VEP 输入并标明历史输出。
- **2026-12-21 · A66** 统一限定为最多 100,000 行符合条件的 SNV。
- **2026-12-21 · B02** 修复源文件和网站的跨章链接。
- **2026-12-21 · B02** 仓库中链接到章节目录，站点导出时替换为页面链接。
- **2026-12-21** 站点导出时将辅助脚本链接到仓库中的对应文件。
