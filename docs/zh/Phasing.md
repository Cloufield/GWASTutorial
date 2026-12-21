# 单倍型定相 {#phasing}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../Phasing/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


人类是二倍体，通常每条染色体有两份拷贝，分别来自父母。**单倍型**（haplotype）是同一条染色体拷贝上共同遗传的等位基因组合。**单倍型定相**（phasing，简称定相）就是确定不同变异位点上的哪些等位基因位于同一条染色体拷贝上，即属于同一单倍型。

常规基因分型一般产生未定相数据。我们知道个体在各位置的基因型，却不知道哪些等位基因在物理上位于同一条染色体上。变异在两条同源染色体上的分布可显著影响基因型解读，以下问题尤其依赖定相。

- **等位基因特异性表达**。判断表达的是父源还是母源等位基因。
- **结合上下文的注释**。确定变异组合的功能影响。
- **功能缺失型复合杂合事件**。判断不同染色体上的不同突变何时会使基因功能完全丧失。

!!! example "定相的简单示例"
    假设一个基因有两个变异。

    - 变异 A 位于 1000，等位基因为 C/T。
    - 变异 B 位于 2000，等位基因为 G/A。

    某个体未定相的基因型如下。

    - 变异 A 为 `0/1`（杂合，C/T）。
    - 变异 B 为 `0/1`（杂合，G/A）。

    未定相时，不清楚哪些等位基因位于同一条染色体上。存在两种可能。

    - **可能一**：第一条染色体携带 C 和 G，第二条携带 T 和 A，即 `C|G` 和 `T|A`。
    - **可能二**：第一条染色体携带 C 和 A，第二条携带 T 和 G，即 `C|A` 和 `T|G`。

    定相通过确定同一条染色体（同一单倍型）上的等位基因组合来消除歧义。这对理解复合杂合尤其重要，因为两条同源染色体上的不同突变可能共同致病。

!!! example "示例：功能缺失变异（LoF）与基因敲除"
    假设某基因有两个功能缺失（loss of function，LoF）变异。

    - 变异 X 位于 5000，为 LoF 突变（如移码）。
    - 变异 Y 位于 8000，为 LoF 突变（如产生提前终止密码子）。

    某个体未定相的基因型如下。

    - 变异 X 为 `0/1`（杂合，一个 LoF 等位基因）。
    - 变异 Y 为 `0/1`（杂合，一个 LoF 等位基因）。

    未定相时，无法确定两个 LoF 变异是在同一条还是不同的染色体上。

    - **情形一**：两个 LoF 变异位于同一条染色体上，即 `LoF_X|LoF_Y` 和 `WT|WT`。
      - 仍有一个功能正常的拷贝，基因**未被敲除**
    - **情形二**：两个 LoF 变异分别位于不同的同源染色体上，即 `LoF_X|WT` 和 `WT|LoF_Y`。
      - 两个拷贝各携带一个 LoF 变异，基因**被敲除**

    定相可确定单倍型结构。在本例中，若两条同源染色体上的基因拷贝均有 LoF 变异，则认为该基因被敲除。

    （参考资料：[SHAPEIT5](https://www.biorxiv.org/content/10.1101/2022.10.19.512867v2.full)）

父母子三联体数据和长读长测序可直接帮助确定单倍型，但并非总能获得。无法直接定相时，可采用**统计定相方法**。

---


**本页目录**

[TOC]

---


## Li 与 Stephens 的 2003 年模型 {#the-li-stephens-2003-model}

统计定相的基础是 [Li 与 Stephens 于 2003 年提出的](https://academic.oup.com/genetics/article/165/4/2213/6050566) 马尔可夫模型。该模型为从未定相的基因型重建单倍型提供了概率框架，核心假设是个体的每个单倍型都可表示为参考面板（或同队列其他个体）中多个单倍型片段的拼接。

---


### 核心概念 {#key-concepts}

Li 与 Stephens 用隐马尔可夫模型（hidden Markov model，HMM）描述单倍型重建。

1. **参考面板**由一组已知单倍型组成，通常来自参考人群，用作模板。
2. **镶嵌结构**表示每个目标单倍型由从不同参考单倍型复制的一系列片段构成。
3. **重组事件**由复制片段间的切换表示，反映历史重组。
4. **突变与错误模型**允许目标单倍型和所复制的参考片段存在差异。

---


### 数学框架 {#mathematical-framework}

对二倍体个体，模型将父源与母源单倍型视为相互独立。每个位置未定相的基因型由两个单倍型上的等位基因组合而成。用于填充的单倍体版本只需重建一个单倍型，因此概念上更简单。

模型使用两类概率。

- **转移概率**控制在不同参考单倍型间切换复制模板的频率，与重组率有关。
- **发射概率**描述观测基因型与参考单倍型之间的差异，与突变率和分型错误率有关。

---


### 现代扩展 {#modern-extensions}

近期方法利用长片段同祖同源（identity by descent，IBD）共享、局部单倍型聚类等计算技术，使大规模数据定相成为可能。常见的统计定相方法如下。

- [PHASE](https://linkinghub.elsevier.com/retrieve/pii/S0002929707633412)
- [MaCH](https://onlinelibrary.wiley.com/doi/full/10.1002/gepi.20533)
- [EAGLE2](https://www.nature.com/articles/ng.3679)
- [SHAPEIT5](https://www.biorxiv.org/content/10.1101/2022.10.19.512867v2.full)
- [BEAGLE3](http://www.cell.com/article/S0002929709000123/fulltext)

---



## 如何定相 {#how-to-do-phasing}

大多数 GWAS 将定相作为**基因型填充的预备步骤**，这种策略称为预定相（pre-phasing，见 [Howie 等，2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3696580/)）。先用统计方法估计每位参与者的单倍型，再在这些单倍型中填充缺失的基因型。两步法有以下计算优势。

1. **效率**。GWAS 样本只需定相一次。传统填充方法每次更新参考面板时都隐含重新定相的过程。
2. **速度**。将已定相的 GWAS 单倍型与单个参考单倍型匹配，比用未定相基因型匹配一对参考单倍型快得多。
3. **灵活性**。不同或更新后的参考面板可以复用已定相的单倍型，无需重新定相，这对不断更新扩大的参考面板尤为有用。

具体的定相方法未必是下游填充准确度的决定因素。选择时仍需考虑是否使用参考面板、队列样本量大小及罕见变异的筛选阈值等，没有一种方法适合所有情况。

下面介绍两个示例。

- 使用 SHAPEIT2 基于参考面板定相
- 使用 Eagle2 基于队列定相

!!! note "所需数据和工具"

    - **基因型数据（PLINK 二进制）**。使用质控后的 `.bed`/`.bim`/`.fam` 文件。本教程从 [04_Data_QC](04_Data_QC.md) 产生的 `sample_data.clean` 开始。定相前先按**参考基因组 FASTA** 核对等位基因，见[定相准备](#prepare-for-phasing)。
    - **参考基因组 FASTA（GRCh37）**。与教程数据和 SHAPEIT2 参考面板采用相同的组装版本，如 [1000 Genomes FTP](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/) 的 **human_g1k_v37**。序列名称需与 `.bim` 一致（这里为 `1`、`2` 等）。必要时用 `samtools faidx your.fasta` 建立索引。
    - **样本列表（可选）**。用 `--keep` 读取纯文本文件选取个体。示例使用 [01_Dataset](01_Dataset.md) 中的 `JPT.sample`。
    - **PLINK 2**（`plink2`）。用 `--ref-from-fa` 对齐等位基因（见下文），并在定相前按染色体、次要等位基因频率（MAF）和样本筛选数据。
    - **SHAPEIT2** 用于基于参考面板的定相，从 [SHAPEIT2 下载页](https://mathgen.stats.ox.ac.uk/genetics_software/shapeit/shapeit.html#download) 安装。按 SHAPEIT2 文档说明，还需从 [IMPUTE2 参考数据](https://mathgen.stats.ox.ac.uk/impute/impute_v2.html#reference) 获得**千人基因组计划第一期整合单倍型**（SHAPEIT2 格式，**b37**）和**各染色体的遗传图谱**。
    - **Eagle2** 用于基于队列的定相，从 [Eagle 官网](https://alkesgroup.broadinstitute.org/Eagle/) 安装。下载匹配基因组版本的**遗传图谱**。示例采用 **hg19/GRCh37** 图谱，如 `genetic_map_hg19_withX.txt.gz`。
    - **`bgzip` 和 `tabix`** 用于压缩定相后的 VCF 并建立索引，通常来自 [HTSlib](https://www.htslib.org/) 或 [BCFtools](https://samtools.github.io/bcftools/)。Eagle2 示例先用 **SHAPEIT2** 的 `-convert` 写入 VCF，再用 `bgzip`/`tabix` 处理。

    示例命令假设采用 **GRCh37/b37**。研究基因型、参考面板和遗传图谱必须使用**相同的基因组版本**。

---


## 定相准备 {#prepare-for-phasing}

定相前应使参考等位基因与参考面板所用**基因组组装版本上的参考碱基**一致（此处为 **GRCh37 / b37**）。在 **PLINK 2** 中用 `--fa` 指定该版本的 FASTA，用 `--ref-from-fa` 从 `.bim` 所列位置提取各变异的参考等位基因，另见[等位基因：从 FASTA 获取参考序列](36_alleles.md)。

若尚无 **human_g1k_v37**（千人基因组计划 GRCh37 参考序列），请下载并解压，也可下载供随机访问的 `.fai` 索引。

```
mkdir -p "${HOME}/refs"
cd "${HOME}/refs"
wget https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.gz
wget https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.fai
gunzip human_g1k_v37.fasta.gz
cd -
```

!!! tip
    若跳过下载 `.fai`，解压后运行 `samtools faidx "${HOME}/refs/human_g1k_v37.fasta"` 建立索引。

```
before_alignment_bfile="../04_Data_QC/sample_data.clean"
after_alignment_bfile="./sample_data.clean.alignment"
ref_fasta="${HOME}/refs/human_g1k_v37.fasta"   # same build as 1KG tutorial data / SHAPEIT2 refs

plink2 \
    --bfile ${before_alignment_bfile} \
    --fa ${ref_fasta} \
    --ref-from-fa \
    --make-bed \
    --out ${after_alignment_bfile}
```

!!! tip
    若某些变异已有“已知”的参考等位基因却与 FASTA 不符，导致 PLINK 2 退出，请先确认 FASTA 和坐标正确，再用 **`--ref-from-fa force`** 重试。插入缺失和部分复杂等位基因可能无法仅凭 FASTA 确定。

---


## 提取用于定相的 PLINK 子集（共用输入） {#subset-plink-data-for-phasing-shared-input}

以下 SHAPEIT2 和 Eagle2 示例特意使用**相同**的 PLINK 二进制文件前缀（`sample_data.chr22.clean`），限定初始队列及标记（仅 JPT、22 号染色体、MAF ≥ 0.05）。完成[定相准备](#prepare-for-phasing) 后只需运行**一次**，不用为每个工具分别提取。

```
inputbed=./sample_data.clean.alignment
jptsample=../01_Dataset/JPT.sample
inputbedchr22=./sample_data.chr22.clean

plink2 \
    --bfile ${inputbed} \
    --make-bed \
    --keep ${jptsample} \
    --maf 0.05 \
    --chr 22 \
    --out ${inputbedchr22}
```

**Eagle2** 用此前缀作为 `--bfile=${inputbedchr22}` 进行队列定相。**SHAPEIT2** 需按[将研究 SNP 限定到 SHAPEIT2 参考面板](#restrict-study-snps-to-the-shapeit2-reference-panel) 的步骤进一步筛选，仅对与第一期 legend 匹配的 `sample_data.chr22.shapeit_ref` 子集定相（样本相同，SNP 更少）。

!!! tip
    通常还会在定相前移除 G/C 或 A/T SNP。

!!! note "可运行的脚本"
    `30_phasing/` 目录中提供同一流程的脚本。先运行 `prepare.phasing.sh`，再按需运行 `phasing_shapeit2.sh` 和／或 `phasing_eagle2.sh`，详见该目录中的 `README.md`。

---


## 使用 SHAPEIT2 定相 {#phasing-using-shapeit2}

这里以另一种常用单倍型定相工具 SHAPEIT2 为例，它常用于小型队列。

!!! note
    本例以 1KG 为参考，对 1KG 东亚样本定相。这种做法没有实际分析意义，仅用于演示 SHAPEIT2 如何基于参考面板定相。

!!! quote
    Delaneau, O., Zagury, J. F., & Marchini, J. (2013). Improved whole-chromosome phasing for disease and population genetic studies. Nature methods, 10(1), 5-6.

我们将用 SHAPEIT2 基于参考面板对 22 号染色体进行定相。

先从 [SHAPEIT2 官网](https://mathgen.stats.ox.ac.uk/genetics_software/shapeit/shapeit.html#download) 下载软件，解压后加入运行环境。还需参考文件（2014 年 6 月发布的千人基因组计划第一期整合单倍型，使用 SHAPEIT2 生成，b37）及遗传图谱，也可在 [SHAPEIT2 官网](https://mathgen.stats.ox.ac.uk/impute/impute_v2.html#reference) 获取。

使用[共用输入子集](#subset-plink-data-for-phasing-shared-input) 中的 **`inputbedchr22`**（`sample_data.chr22.clean`）。

---


### 将研究 SNP 限定到 SHAPEIT2 参考面板 {#restrict-study-snps-to-the-shapeit2-reference-panel}

IMPUTE2 / SHAPEIT2 **第一期整合**参考单倍型仅覆盖固定的 SNP 列表。教程提取的 22 号染色体通常含有**额外**的 SNP（例如来自后续 1KG 版本），导致 `shapeit -check` 报错 *Reference and Main panels are not well aligned*。

每次运行时按 GRCh37 第一期 `legend.gz` 表头（id、position、a0、a1）求交集。`phasing_shapeit2.sh` 检查文件，要求位置在研究 BIM 和参考 legend 中各出现且仅出现一次，研究 ID 非空且唯一，只保留无序等位基因对匹配的单核苷酸变异（SNV）。在 `shapeit_chr22.refpanel_snps.excluded.tsv` 中可查看各行被排除的首个原因。交集为空时脚本停止。定相前检查链方向相关的排除记录。

```bash
bash phasing_shapeit2.sh
inputbedshapeit=./sample_data.chr22.shapeit_ref
```

下面的命令演示脚本执行的步骤。

后续 SHAPEIT2 命令均使用 **`inputbedshapeit`**，请勿误用 `inputbedchr22`。**Eagle2** 继续使用 **`inputbedchr22`**（相同样本，全部 SNP）。

!!! note "其他队列或组装版本"
    先匹配基因组组装版本、染色体和等位基因方向。在共同样本及变异上比较定相工具。

接着检查缩减后的研究面板与参考单倍型是否对齐。

```
out=./1KG.JPT.chr22.phased.shapeit2.reference_based
outputhaps=${out}.haps
outputsample=${out}.sample
outputlog=${out}
outputlogcheck=${out}.check

geneticmap=~/tools/shapeit2/shapeit.v2.904.3.10.0-693.11.6.el7.x86_64/reference/ALL.integrated_phase1_SHAPEIT_16-06-14.nomono/genetic_map_chr22_combined_b37.txt
inputrefhap=~/tools/shapeit2/shapeit.v2.904.3.10.0-693.11.6.el7.x86_64/reference/ALL.integrated_phase1_SHAPEIT_16-06-14.nomono/ALL.chr22.integrated_phase1_v3.20101123.snps_indels_svs.genotypes.nomono.haplotypes.gz
inputreflegend=~/tools/shapeit2/shapeit.v2.904.3.10.0-693.11.6.el7.x86_64/reference/ALL.integrated_phase1_SHAPEIT_16-06-14.nomono/ALL.chr22.integrated_phase1_v3.20101123.snps_indels_svs.genotypes.nomono.legend.gz
inputrefsample=~/tools/shapeit2/shapeit.v2.904.3.10.0-693.11.6.el7.x86_64/reference/ALL.integrated_phase1_SHAPEIT_16-06-14.nomono/ALL.integrated_phase1_v3.20101123.snps_indels_svs.genotypes.sample

shapeit -check \
        -B ${inputbedshapeit} \
        -M ${geneticmap} \
        --input-ref ${inputrefhap} ${inputreflegend} ${inputrefsample} \
        --output-log ${outputlogcheck}
```
命令将生成待排除的变异列表，见[基于参考面板定相的第 2 步](https://mathgen.stats.ox.ac.uk/genetics_software/shapeit/shapeit.html#reference)。

最后，排除不匹配的变异，用 1KG 第一期东亚样本作参考进行定相。

```
excludesnp=${outputlogcheck}.snp.strand.exclude
echo "EAS" > group.list
includegrp=group.list

shapeit --input-bed ${inputbedshapeit} \
        --input-map ${geneticmap} \
        --input-ref ${inputrefhap} ${inputreflegend} ${inputrefsample} \
        --output-max ${outputhaps} ${outputsample} \
        --output-log ${outputlog} \
        --exclude-snp  ${excludesnp} \
        --thread 1 \
        --include-grp ${includegrp} \
        --seed 123 \
        --states 200 \
        --window 2
```

命令生成单倍型文件 `.hap` 和样本文件 `.sample`。为了后续分析，需要将两者转换为 VCF，再压缩并建立索引。

```
outputvcf=${out}.vcf

shapeit \
    -convert \
    --input-haps ${outputhaps} ${outputsample} \
    --output-vcf ${outputvcf}

bgzip ${outputvcf} && \
tabix -p vcf ${outputvcf}.gz
```

查看定相后的 VCF。

`|` 表示基因型已经定相。

!!! note "VCF 的基因型记法"
    VCF 中 GT（基因型）字段的等位基因分隔符含义如下。

    - `/`（斜杠）表示**未定相**，如 `0/1` 表示杂合，但相位未知。
    - `|`（竖线）表示**已定相**，如 `0|1` 表示第一个等位基因位于一条染色体上，第二个在其同源染色体上。

    本教程演示定相流程。定相后的基因型应使用 `|` 表示已定相。

运行 `bgzip` 和 `tabix` 后得到标准 VCF，其 `GT` 字段使用 `|` 表示定相后的等位基因。[使用 Eagle 定相](#phasing-using-eagle) 一节末尾原样展示了教程文件 `1KG.JPT.chr22.phased.eagle2.cohort_based.vcf.gz` 的表头和首条变异记录（用 Eagle2 在队列内定相，再执行相同的 `shapeit -convert` 步骤）。基于参考面板的 SHAPEIT2 转换后也采用相同的 VCF 布局，定相结果未必与 Eagle 逐位点一致。

---


## 使用 Eagle 定相 {#phasing-using-eagle}

接下来以 Eagle2 为例演示基于队列的定相。

!!! quote
    Loh, P. R., Danecek, P., Palamara, P. F., Fuchsberger, C., A Reshef, Y., K Finucane, H., ... & L Price, A. (2016). Reference-based phasing using the Haplotype Reference Consortium panel. Nature genetics, 48(11), 1443-1448.

从 [Eagle2 官网](https://alkesgroup.broadinstitute.org/Eagle/) 下载 Eagle，解压后加入运行环境。所需遗传图谱也可在 [Eagle2 官网](https://alkesgroup.broadinstitute.org/Eagle/) 下载。

用 Eagle2 在队列内定相（无参考面板）。与 SHAPEIT2 使用**相同**的 **`inputbedchr22`** 前缀（见[共用子集](#subset-plink-data-for-phasing-shared-input)），不要另用其他过滤条件再运行一次 `plink2`。

```
inputbedchr22=./sample_data.chr22.clean   # same PLINK prefix as SHAPEIT2 (shared subset step)
geneticmap=~/tools/eagle/genetic_map_hg19_withX.txt.gz
out=./1KG.JPT.chr22.phased.eagle2.cohort_based

eagle \
    --bfile=${inputbedchr22} \
    --geneticMapFile=${geneticmap} \
    --outPrefix=${out} \
    --maxMissingPerSnp=1 \
    --maxMissingPerIndiv=1 \
    --numThreads=4 \
    --chrom=22
```

用 SHAPEIT2 将 `.hap` 和 `.sample` 转为 VCF

```
outputhaps=${out}.haps.gz
outputsample=${out}.sample
outputvcf=${out}.vcf

shapeit \
    -convert \
    --input-haps ${outputhaps} ${outputsample} \
    --output-vcf ${outputvcf}

bgzip ${outputvcf} && \
tabix -p vcf ${outputvcf}.gz
```

以下节选自教程运行后的 `1KG.JPT.chr22.phased.eagle2.cohort_based.vcf.gz`，重新运行时 `##fileDate` 和 `##log_file` 会发生变化。

```
##fileformat=VCFv4.1
##fileDate=06042026_14h11m12s
##source=SHAPEIT2.v904
##log_file=shapeit_06042026_14h11m12s_d2d9364e-df91-419a-99c5-4fa00c90526e.log
##FORMAT=<ID=GT,Number=1,Type=String,Description="Phased Genotype">
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	NA18939	NA18940	NA18941	NA18942	NA18943	NA18944	NA18945	NA18946	NA18947	NA18948	NA18949	NA18950	NA18951	NA18952	NA18953	NA18954	NA18956	NA18957	NA18959	NA18960	NA18961	NA18962	NA18964	NA18965	NA18966	NA18967	NA18968	NA18969	NA18970	NA18971	NA18972	NA18973	NA18974	NA18975	NA18976	NA18977	NA18978	NA18979	NA18980	NA18981	NA18982	NA18983	NA18984	NA18985	NA18986	NA18987	NA18988	NA18989	NA18990	NA18991	NA18992	NA18993	NA18994	NA18995	NA18997	NA18998	NA18999	NA19000	NA19001	NA19002	NA19003	NA19004	NA19005	NA19006	NA19007	NA19009	NA19010	NA19011	NA19012	NA19054	NA19055	NA19056	NA19057	NA19058	NA19059	NA19060	NA19062	NA19063	NA19064	NA19065	NA19066	NA19067	NA19068	NA19070	NA19072	NA19074	NA19075	NA19076	NA19077	NA19078	NA19079	NA19080	NA19081	NA19082	NA19083	NA19084	NA19085	NA19086	NA19087	NA19088	NA19089	NA19090	NA19091
22	16051453	22:16051453:A:C	C	A	.	PASS	.	GT	1|1	1|1	1|1	1|1	1|1	1|1	0|1	1|1	1|1	1|1	1|1	1|0	1|0	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	0|1	1|1	0|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	0|1	1|1	0|1	1|1	1|1	1|1	1|1	1|1	0|1	1|1	1|0	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	0|1	0|1	1|1	1|1	1|1	0|1	1|1	1|1	1|0	1|1	1|1	1|1	1|1	1|1	1|1	1|0	1|1	1|0	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1
```

---


## 参考文献 {#references}

- (**Li 与 Stephens 模型**) Li, N., & Stephens, M. (2003). Modeling linkage disequilibrium and identifying recombination hotspots using single-nucleotide polymorphism data. Genetics, 165(4), 2213-2233. https://doi.org/10.1093/genetics/165.4.2213

- (**预定相策略**) Howie, B., Fuchsberger, C., Stephens, M., Marchini, J., & Abecasis, G. R. (2012). Fast and accurate genotype imputation in genome-wide association studies through pre-phasing. Nature Genetics, 44(8), 955-959. https://doi.org/10.1038/ng.2354

- (**PHASE**) Stephens, M., Smith, N. J., & Donnelly, P. (2001). A new statistical method for haplotype reconstruction from population data. The American Journal of Human Genetics, 68(4), 978-989. https://doi.org/10.1086/319501

- (**MaCH**) Li, Y., Willer, C. J., Ding, J., Scheet, P., & Abecasis, G. R. (2010). MaCH: using sequence and genotype data to estimate haplotypes and unobserved genotypes. Genetic Epidemiology, 34(8), 816-834. https://doi.org/10.1002/gepi.20533

- (**EAGLE2**) Loh, P. R., Danecek, P., Palamara, P. F., Fuchsberger, C., A Reshef, Y., K Finucane, H., ... & L Price, A. (2016). Reference-based phasing using the Haplotype Reference Consortium panel. Nature Genetics, 48(11), 1443-1448. https://doi.org/10.1038/ng.3679

- (**SHAPEIT2**) Delaneau, O., Zagury, J. F., & Marchini, J. (2013). Improved whole-chromosome phasing for disease and population genetic studies. Nature Methods, 10(1), 5-6. https://doi.org/10.1038/nmeth.2307

- (**SHAPEIT5**) Delaneau, O., Zagury, J. F., Robinson, M. R., Marchini, J. L., & Dermitzakis, E. T. (2019). Accurate, scalable and integrative haplotype estimation. Nature Communications, 10(1), 5436. https://doi.org/10.1038/s41467-019-13225-y

- (**BEAGLE**) Browning, S. R., & Browning, B. L. (2007). Rapid and accurate haplotype phasing and missing-data inference for whole-genome association studies by use of localized haplotype clustering. The American Journal of Human Genetics, 81(5), 1084-1097. https://doi.org/10.1086/521987

## 更正 {#correction}

- **2026-12-21 · A27** 从指定的 SHAPEIT legend 中取得匹配的 SNV。
- **2026-12-21 · B02** 修复源文件和站点的跨章导航。
- **2026-12-21 · A27** 说明各定相工具使用的子集及排除记录的位置。
- **2026-12-21 · B02** 仓库使用章节目录，导出站点使用页面链接。
- **2026-12-21** 调整间距以正确显示 Markdown 列表。
