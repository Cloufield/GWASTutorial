# 自主练习 {#self-training}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../95_Assignment/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


## 使用千人基因组计划数据进行主成分分析（PCA） {#pca-using-1000-genome-project-dataset}

本节请你亲自处理千人基因组计划（1000 Genomes Project，1KG）的数据，将已学技能应用到一个小项目中。

!!! note "练习目标"

    本项目的目标如下。

    1. 下载千人基因组计划的 VCF 文件。
    2. 使用千人基因组计划样本进行主成分分析（Principal Component Analysis，PCA）。
    3. 绘制这些个体的主成分（PC）散点图。
    4. 解读结果。

    下图概述了这个小项目的流程。

    ![千人基因组计划 PCA 练习流程](https://user-images.githubusercontent.com/40289485/161699756-13c9f474-f9a2-4514-886f-61022a374bf8.png)

这份作业的最终目标很简单，就是帮你熟悉复杂性状基因组学中最常用的数据集和分析技能。

!!! tip
    请留意每一步的细节。理解为什么要做这一步、具体该怎么做，远比单纯跑通示例代码重要。

---


## 1. 下载千人基因组计划公开的 VCF 文件 {#1-download-the-publicly-available-1000-genome-vcf}


从千人基因组计划的 FTP 站点下载以下文件。

1. 常染色体 VCF 文件
2. 祖源信息文件
3. 参考基因组序列
4. 严格掩膜（strict mask）

!!! tip
    - 常染色体 VCF 文件　从[此目录](http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/)下载 chr1 至 chr22 的文件。
    - 祖源信息文件　[点击下载](http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/integrated_call_samples_v3.20130502.ALL.panel)
    - 参考基因组序列　见[此目录](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/)。
    - 严格掩膜　[点击下载](https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/release/20130502/supporting/accessible_genome_masks/20141020.strict_mask.whole_genome.bed)

!!! note
    如果下载耗时过长，或你正在使用本地笔记本电脑，可以只下载 chr1 的文件。

!!! example "下载文件的 shell 脚本示例"
    ```
    #!/bin/bash
    for chr in $(seq 1 22)  #Note: If it takes too long, you can download just chr1.
    do
    wget https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/release/20130502/ALL.chr${chr}.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz
    wget https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/release/20130502/ALL.chr${chr}.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz.tbi
    done
    
    wget https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.gz
    wget https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.fai
    
    wget https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/release/20130502/integrated_call_samples_v3.20130502.ALL.panel
    wget https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/release/20130502/supporting/accessible_genome_masks/20141020.strict_mask.whole_genome.bed
    ```

---


## 2. 重新对齐、规范化并去重 {#2-re-align-normalize-and-remove-duplication}

使用 bcftools 处理原始 VCF 文件。

!!! tip "安装 bcftools"
    http://www.htslib.org/download/

由于变异尚未规范化，且有许多重复记录，需要先清理 VCF 文件。

- 规范化 https://samtools.github.io/bcftools/bcftools.html#norm
- 去重 https://samtools.github.io/bcftools/bcftools.html#common_options


!!! example "与参考基因组重新对齐、规范化变异并去重"
    ```
    set -euo pipefail
    for chr in $(seq 1 22)
    do
        bcftools norm -m-any --check-ref e -f human_g1k_v37.fasta \
          ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz | \
          bcftools annotate -I '%CHROM:%POS:%REF:%ALT' | \
            bcftools norm -Ob --rm-dup exact \
              > ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.bcf 
        bcftools index -f ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.bcf
    done
    ```

拆分多等位基因记录并依据参考序列规范化后，为每个等位基因重新指定 ID，只去除完全重复的记录。同一位置的不同 ALT 等位基因仍各自单列。若元数据存在冲突，请先核查再决定是否保留第一条记录。

---


## 3. 将 VCF 文件转换为 PLINK 二进制格式 {#3-convert-vcf-files-to-plink-binary-format}

!!! example    
    ```
    #!/bin/bash
    for chr in $(seq 1 22)
    do
    plink \
          --bcf ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.bcf \
          --keep-allele-order \
          --vcf-idspace-to _ \
          --const-fid \
          --allow-extra-chr 0 \
          --split-x b37 no-fail \
          --make-bed \
          --out ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes
    done
    ```

---


## 4. 仅使用严格掩膜区域内的 SNP {#4-using-snps-only-in-strict-masks}

可在[此目录](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/supporting/accessible_genome_masks/)找到严格掩膜。

!!! quote "严格掩膜"
    与该掩膜重叠的区域属于可可靠判定变异的区域（callable）。
    这一掩膜由千人基因组计划的主要论文提出，详细说明见 https://www.biostars.org/p/219634/

!!! tip
    对于单核苷酸变异（SNV），将 BED 的半开区间 `[start,end)` 转换为 PLINK 从 1 开始计数的闭区间 `[start+1,end]`，并在末尾添加集合名称。例如，`chr1 9 10` 仅包含位置 10。`04_extract_strict_mask.sh` 每次运行都会重新生成两份变异列表，且只保留基于坐标的标记 ID。

---


## 5. 进行质量控制和剪枝，保留约 10 万个变异 {#5-qc-it-and-prune-it-to-100k-variants}

!!! tip
    使用 PLINK。

    质量控制（QC）只保留单核苷酸多态性（SNP），排除插入缺失变异（indel），并要求次要等位基因频率（MAF）>0.1。

    剪枝使用 `plink --indep-pairwise`。

---


## 6. 进行 PCA {#6-perform-pca}

!!! tip
    `plink --pca`

---


## 7. 可视化和结果解读 {#7-visualization-and-interpretation}

绘制 PC1 与 PC2 的散点图，按每个人的祖源信息（来自 ALL.panel 文件）着色，并解读结果。

!!! tip
    可以使用 R、Python 或其他喜欢的工具，甚至用 Excel 也能完成。

    （如果某个步骤遇到困难，还可以参考 https://www.biostars.org/p/335605/ ）

---


## 自查清单 {#checklist}
- [x] 什么是变异规范化？变异规范化的两条原则是什么？
- [x] 在 1 号染色体上，常见变异（MAF >5%）、低频变异（1% ≤ MAF <5%）和罕见变异（MAF <1%）各占多少？如果可以，请绘制 MAF 分布图。（plink --freq）
- [x] 从千人基因组计划样本的 PCA 图中观察到了什么规律？

---


## 参考文献 {#references}

- https://www.biostars.org/p/335605/
- 1000 Genomes Project Consortium. "A global reference for human genetic variation." Nature 526.7571 (2015): 68.

## 更正记录 {#correction}

- **2026-12-21 · A36** 将 BED 半开区间转换为带名称的 PLINK 区间。
- **2026-12-21 · A65** 为规范化后的变异分配 ID，并且只删除完全重复的记录。
