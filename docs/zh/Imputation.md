# 基因型填充 {#imputation}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../Imputation/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


基因型填充（genotype imputation）利用高深度测序参考面板（通常来自全基因组测序，WGS）的单倍型信息，通过统计方法推断研究样本中未观测到的基因型。许多领域都需要填补缺失数据，但基因型的独特性质使其需要专门的方法。

!!! info "为什么要填充基因型？"
    分型芯片通常检测全基因组约 50 万至 100 万个标记，而 WGS 参考面板包含数百万个变异。填充有助于实现以下目标。

    - 检验更多变异，提高统计功效。
    - 对采用不同芯片的研究进行荟萃分析。
    - 与使用其他平台的已发表 GWAS 结果比较。

!!! example "填充示例"
    假设目标样本仅在少数位置完成分型，而参考面板有完整的序列信息。

    **参考单倍型**
    ```
    Ref1:  A  T  G  C  A  T  G  C
    Ref2:  A  T  A  C  A  T  A  C
    Ref3:  G  T  G  C  G  T  G  C
    Ref4:  A  C  G  T  A  C  G  T
    ```

    **目标样本（标明已分型位置，缺失位置用 ? 表示）**
    ```
    Target: A  ?  G  ?  A  ?  G  ?
    ```

    算法发现目标样本在位置 1、3 和 5（A、G、A）与 Ref1 一致。根据这一匹配模式和隐马尔可夫模型（HMM），推断目标最可能复制自 Ref1，进而填充缺失位置。

    **填充结果**
    ```
    Target: A  T  G  C  A  T  G  C
    ```

    实际算法考虑穿过参考单倍型的所有可能路径及重组事件，给出按概率加权的填充结果，而非直接指定一种基因型。

---


**本页目录**

[TOC]

---


## 基本概念 {#concepts}

---


### 为什么采用 HMM？ {#why-hmm-based-methods}

理论上可以用表格数据的缺失值填补方法处理基因型，但以下单倍型的生物学特性让专门的方法更有效。

- **单倍型结构**。不同单倍型向前追溯会汇合至共同祖先，配子形成时的重组产生镶嵌结构。
- **群体遗传学**。参考面板近似代表群体，每个人的单倍型可视作参考单倍型片段的拼接。
- **连锁不平衡**。共同祖源和有限的重组使相邻变异存在相关性。

基于这些特点，隐马尔可夫模型（hidden Markov model，HMM）方法通常优于通用表格数据方法。

!!! quote
    Li, N., & Stephens, M. (2003). Modeling linkage disequilibrium and identifying recombination hotspots using single-nucleotide polymorphism data. Genetics, 165(4), 2213-2233.

    这篇奠基性论文首次描述了用于基因型填充的 HMM 框架。

---


### 隐马尔可夫模型的数学表达 {#hidden-markov-model-formulation}

Li 与 Stephens 的 HMM 将个体单倍型表示为多个参考单倍型片段的拼接。模型有两个关键部分。

1. **发射概率**。给定参考单倍型状态，观测到某等位基因的概率。
2. **转移概率**。在不同参考单倍型之间切换的概率，用于模拟重组。

对于目标单倍型 $h$ 和包含 $K$ 个参考单倍型的集合 $H = \{h_1, h_2, ..., h_K\}$，给定参考面板时，目标单倍型的概率如下。

$$P(h | H) = \sum_{z} P(h, z | H)$$

其中 $z = (z_1, z_2, ..., z_L)$ 是横跨 $L$ 个标记的隐状态序列，指示每个位置复制自哪个参考单倍型。

联合概率可分解如下。

$$P(h, z | H) = P(z_1) \prod_{l=2}^{L} P(z_l | z_{l-1}) \prod_{l=1}^{L} P(h_l | z_l, H)$$

各部分的含义如下。

- **初始状态概率**为 $P(z_1 = k) = \frac{1}{K}$，参考单倍型采用均匀先验。

- **转移概率**描述标记 $l-1$ 和 $l$ 之间的重组。

  若 $k' = k$，则 $P(z_l = k' | z_{l-1} = k) = e^{-\rho_l} + (1 - e^{-\rho_l}) \frac{1}{K}$

  若 $k' \neq k$，则 $P(z_l = k' | z_{l-1} = k) = (1 - e^{-\rho_l}) \frac{1}{K}$

  其中 $\rho_l = 4N_e r_l / K$ 是 Li–Stephens 2003 模型在标记 $l-1$ 与 $l$ 之间的单步重组率参数。$N_e$ 为有效群体大小，$r_l$ 为遗传距离，$K$ 为参考单倍型数。

- **发射概率**指复制自参考单倍型 $k$ 时，观测到等位基因 $h_l$ 的概率。

  若 $h_l = h_{k,l}$，则 $P(h_l | z_l = k, H) = 1 - \theta$

  若 $h_l \neq h_{k,l}$，则 $P(h_l | z_l = k, H) = \theta$

  其中 $\theta$ 是突变或错误参数（通常很小，如 0.001），$h_{k,l}$ 是参考单倍型 $k$ 在位置 $l$ 的等位基因。

!!! info "关键参数"
    - **$\rho_l$（重组率）**控制模型在参考单倍型之间切换的频率。值越大，允许切换越频繁，重组越多。
    - **$\theta$（突变参数）**允许目标与参考不匹配，从而考虑分型错误、突变或参考面板中缺少某些单倍型的情况。
    - **$K$（参考单倍型数量）**。较大面板提供更多样的单倍型，通常能提高填充准确度。

前向–后向算法可高效计算所有位置和参考单倍型的后验概率 $P(z_l = k | h, H)$，进而用概率加权均值填充缺失基因型。

---


### Minimac {#minimac}

[Minimac](https://www.nature.com/articles/ng.3656) 是广泛使用的填充工具，实现了 Li 与 Stephens 的 HMM，计算效率高，可处理大型参考面板。

!!! quote
    Das, S., et al. (2016). Next-generation genotype imputation service and methods. Nature genetics, 48(10), 1284-1287.

---


## 图示 {#figure-illustration}

<img width="490" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/84720165/afff6f31-6a97-4ed2-975e-6f795a39b440">

!!! example "理解填充过程"
    上图的含义如下。

    - **上图**每行代表参考面板的一个单倍型。
    - **中图**展示分型芯片数据。方框标注已分型标记，圆圈标注仅在 WGS 中出现、需要填充的标记。
    - **颜色**表示参考和替代等位基因或不同的单倍型片段。
    - **红色三角形**表示重组热点，较容易在参考单倍型之间发生交换。

填充过程如下。

1. **计算路径概率**。给定已分型标记，计算所有经过参考单倍型的候选路径的匹配概率。
2. **对重组建模**。模型允许在每个重组热点切换参考单倍型（此简例假设热点处可自由重组）。
3. **加权填充**。将所有可能路径的等位基因按概率加权，填入缺失标记。

!!! example "计算示例"
    图中深蓝色串联的路径与 4 个已分型标记中的 2 个匹配。这些路径等概率。对于左边三个圆圈（缺失标记），两条路径为青色，一条为橙色，填充结果为 1/3 橙色、2/3 青色。

---


## 如何进行填充 {#how-to-do-imputation}

---


### 方案一：填充服务器 {#option-1-imputation-servers}

若无法获取 WGS 参考数据，最简单的方法是使用公共填充服务器。

- **[Michigan 填充服务器](https://imputationserver.sph.umich.edu/index.html#!)**提供千人基因组计划、HRC 和 TOPMed 等多种参考面板。
- **[TOPMed 填充服务器](https://imputation.biodatacatalyst.nhlbi.nih.gov/#!)**使用 NHLBI TOPMed 参考面板。

!!! warning "伦理和数据隐私"
    向公共填充服务器上传数据之前，确认操作符合知情同意、机构审查委员会（IRB）的审批要求及数据保护法规（如 GDPR、HIPAA）。

!!! tip "服务器操作流程"
    典型流程如下。

    1. 准备 VCF 文件。
    2. 提交至服务器。
    3. 选择合适的参考面板。
    4. 下载填充结果。

!!! warning "注意事项"
    填充服务器虽可自动进行定相、坐标转换和质控，仍**强烈建议**在本地完成这些预处理，便于控制流程、复现结果，并对不同参考面板复用定相数据。

    - **坐标转换**。在 hg19 与 hg38 之间转换坐标，正确处理等位基因链翻转，排除方向不明确的变异（A/T 和 G/C SNP）。
    - **单倍型定相**。在本地定相并保存结果，随后可换用不同参考面板进行填充。
    - **祖源匹配**。检查祖源信息，选择与研究人群匹配的参考面板。

---


### 方案二：本地填充 {#option-2-local-imputation}

新一代填充工具在内存和计算方面效率较高，可在小型内部服务器甚至个人电脑上运行。

!!! warning "填充耗时"
    填充通常耗时较长，尤其是大型数据集。以下因素会影响运行时间。

    - **样本量**。耗时随队列规模成比例增加。
    - **参考面板规模**。更大面板（如超过 9 万个样本的 TOPMed）需要更多计算。
    - **变异数**。待填充变异越多，耗时越长。
    - **硬件**。CPU 核心数和可用内存都会影响速度。

    数千个样本的大规模研究即使使用高性能服务器，填充也可能耗时数小时至数天。请预留时间，考虑分批运行或使用高性能计算资源。

#### Minimac 流程 {#minimac-workflow}

Minimac 的典型流程包含两步。

**第一步：估计参数**（创建 [m3vcf](https://genome.sph.umich.edu/wiki/M3VCF_Files) 参考面板文件）

预处理参考面板，生成可加快填充的压缩格式。

```sh
minimac3 \
  --refHaps ./phased_reference.vcf.gz \
  --processReference \
  --prefix ./phased_reference \
  --log
```

**第二步：填充**

对目标数据集执行填充。

```sh
minimac4 \
  --refHaps ./phased_reference.m3vcf \
  --haps ./phased_target.vcf.gz \
  --prefix ./result \
  --format GT,DS,HDS,GP,SD \
  --meta \
  --log \
  --cpus 10
```

!!! info "输出格式选项"
    `--format` 参数指定要输出哪些基因型表示形式。

    - `GT` 为最可能的基因型（0/0、0/1、1/1）。
    - `DS` 为等位基因剂量（替代等位基因数的期望值，0–2）。
    - `HDS` 为单倍型剂量（分别记录两条染色体的剂量）。
    - `GP` 为基因型概率（各基因型的后验概率）。
    - `SD` 为剂量的标准差。

    全部选项见 [Minimac4 文档](https://genome.sph.umich.edu/wiki/Minimac4_Documentation)。

---


## 填充后的处理 {#after-imputation}

---


### 质量控制 {#quality-control}

输出的 VCF 文件包含填充后的基因型。下游分析前务必检查填充质量。

!!! info "填充质量指标"
    常见的两个指标为 **Rsq**（Minimac）与 **INFO**（IMPUTE），均用来概括填充的确定程度，但定义不同。

    - **Rsq** 估计未观测到的真实剂量与填充剂量之间的相关系数平方，通常以剂量的经验方差除以哈迪–温伯格平衡（HWE）下预期的二项方差计算，即 $\mathrm{Var}(\hat{d}) / [2p(1-p)]$。
    - **INFO** 概括基因型后验分布中剩余的不确定性，通常近似为 $1-\mathrm{mean}_i\{\mathrm{Var}(G_i\mid D_i)\}/[2p(1-p)]$。若模型校准良好且总方差模型相同，全方差公式可将其与剂量方差比联系起来。有限样本估计可能不同。

    两者均为数值越高填充质量越好，但不同工具或定义的阈值不能直接互换。

!!! tip "质量阈值"
    通常可在以下条件下考虑下文的阈值。

    - 分型芯片包含超过 50 万个标记。
    - 使用千人基因组计划或祖源匹配的参考面板，或至少面板的主要祖源与目标人群一致。

    此时取 Rsq 阈值 **0.7** 常能有效筛出填充良好的变异。也可放宽至 **0.3** 以便 GWAS 纳入更多变异，但低质量填充可能引入噪声。

!!! warning "质量评估"
    评估填充质量较复杂，受多种因素影响，包括

    - 参考面板规模和祖源匹配程度
    - 变异频率（罕见变异较难填充）
    - 局部连锁不平衡（LD）结构
    - 分型芯片的标记密度

    详见[填充质量综合评估](https://www.biorxiv.org/content/10.1101/2023.05.30.542466v1)。

---


### 过滤填充变异 {#filtering-imputed-variants}

评估质量后，按质量指标过滤变异。

```sh
# Example: Filter variants with R2 >= 0.7
bcftools filter -i 'INFO/R2>=0.7' imputed.vcf.gz -Oz -o imputed.filtered.vcf.gz
```

---


## GWAS 前的准备 {#before-gwas}

---


### 基因型的表示形式 {#genotype-representations}

GWAS 常用三种基因型表示方式。

1. **最可能的基因型（GT）**。将概率最高的基因型作确定判定（0/0、0/1、1/1）。
2. **等位基因剂量（DS）**。替代等位基因数的期望值（0 至 2 的连续值）。
3. **基因型概率（GP）**。每种基因型状态的后验概率。

!!! tip "如何选择表示方式"

    - **剂量（DS）**通常是首选，原因如下。
        - 相比确定判定，可保留部分不确定性信息。
        - 比保存基因型概率更省空间。
        - 多数关联检验软件（PLINK、REGENIE 等）可直接使用剂量。
        - 分析罕见变异时，相比确定判定具有更高的统计功效。
    - **最可能的基因型**可用于以下情况。
        - 软件要求离散基因型。
        - 用于可视化或质量检查。
        - 填充质量很高（Rsq > 0.9）。
    - **基因型概率**适用于以下情况。
        - 显式建模不确定性的方法
        - 不确定性至关重要的罕见变异分析
        - 精细定位

---


### 转换为 PLINK 格式 {#converting-to-plink-format}

如需将填充后的 VCF 转为 PLINK 格式进行关联检验，可使用以下命令。

```sh
# Confirm FORMAT/DS is ALT dosage and inspect the PGEN export
plink2 \
  --vcf imputed.vcf.gz dosage=DS \
  --make-pgen \
  --out imputed.dosage

# Import GT hard calls instead (requires populated GT, discards dosage uncertainty)
plink2 \
  --vcf imputed.vcf.gz \
  --make-bed \
  --out imputed.hardcall
```

!!! note
    使用剂量时，PLINK 2 将生成带剂量值的 `.pgen` 文件。一些旧软件可能要求确定的基因型，但为获得更高统计功效通常优先使用剂量。

---


## 特殊填充应用 {#specialized-imputation-applications}

标准全基因组填充主要用于 GWAS。一些特殊场景需要不同的方法或参考面板，因而发展出了相应的填充技术。

---


### HLA 填充 {#hla-imputation}

6 号染色体上的人类白细胞抗原（HLA）区域是人类基因组中多态性最高的区域之一，多个基因（HLA-A、HLA-B、HLA-C、HLA-DRB1、HLA-DQA1、HLA-DQB1 等）共有数千个等位基因。HLA 分型对以下领域至关重要。

- **器官移植**中的供受者配型
- **自身免疫性疾病研究**，许多此类疾病与 HLA 强关联
- **药物基因组学**中的药物超敏反应（如 HLA-B*57:01 与阿巴卡韦）
- **感染性疾病**中的 HIV 病程进展、乙型和丙型肝炎结局

!!! info "为什么需要专门的 HLA 填充方法？"
    常规方法难以处理 HLA 区域，原因如下。

    - **多态性极高**。每个基因有数百至数千种等位基因。
    - **连锁不平衡**。LD 模式复杂，与基因组其他部分不同。
    - **结构变异**。存在大片段插入、缺失和基因重复。
    - **群体特异的多样性**。不同群体的等位基因频率不同。

专用 HLA 填充工具采用 HLA 特异的参考面板和方法。

- **[HIBAG](https://www.bioconductor.org/packages/release/bioc/html/HIBAG.html)** 使用属性装袋法（Attribute Bagging）填充 HLA 基因型。
- **[HLA*IMP](https://www.ucl.ac.uk/cancer/research-groups/genetic-epidemiology-research-group/hla-imp)** 使用特定群体的参考面板填充 HLA。
- **[CookHLA](https://github.com/WansonChoi/CookHLA)** 从 SNP 数据快速准确地填充 HLA。
- **[HLA-HD](https://www.genome.med.kyoto-u.ac.jp/HLA-HD/)** 利用测序数据进行高分辨率 HLA 分型。

!!! tip "HLA 填充流程"
    典型的 HLA 填充流程如下。

    1. 从分型数据中提取 HLA 区域的 SNP（chr6:25-35 Mb，注明基因组版本，如 GRCh37/GRCh38）。
    2. 使用群体匹配的 HLA 参考面板（如千人基因组计划中已做 HLA 分型的样本）。
    3. 运行 HLA 专用填充软件。
    4. 如有已知分型，核对填充的 HLA 型别。
    5. 按两字段（如 HLA-B*57:01）或四字段分辨率报告 HLA 等位基因。

---


### 古基因组填充 {#ancient-genome-imputation}

古 DNA（aDNA）样本的基因型填充受 DNA 降解、污染和古代人群参考数据有限等特殊因素影响。

!!! info "古 DNA 填充的挑战"

    - **低覆盖度**。古代样本测序深度常很低（<1x）。
    - **DNA 损伤**。死后损伤模式（C→T 脱氨）可能被误判为变异。
    - **污染**。操作过程中可能混入现代人 DNA。
    - **群体结构**。现代参考面板对古代人群的代表性可能不足。
    - **时间跨度**。古代样本与现代参考面板之间相隔久远。

!!! tip "古 DNA 填充方法"
    常用策略如下。

    - **考虑损伤的填充**纳入死后 DNA 损伤模式。
    - **古代参考面板**在可行时使用其他古基因组作参考。
    - **群体特异参考**选取与古代样本遗传距离最近的群体面板。
    - **质量过滤**对低质量位点和样本采用更严格的过滤标准。

    适用于古 DNA 的工具

    - **[GLIMPSE](https://odelaneau.github.io/GLIMPSE/)** 能处理低覆盖度数据，已用于古 DNA 研究。
    - **[Beagle](http://faculty.washington.edu/browning/beagle/beagle.html)** 已结合考虑损伤的模型用于古 DNA。
    - 将损伤校正、污染估计与填充相结合的定制流程。

!!! example "古 DNA 填充示例"
    典型流程可包括以下步骤。

    1. **损伤校正**。移除或降低读段末端 C→T 和 G→A 转换的权重。
    2. **污染估计**。估计现代人 DNA 的污染程度。
    3. **选择参考面板**。例如，利用 PCA 或 f 统计量选择与古代样本遗传距离最近的现代人群。
    4. **低覆盖度填充**。使用能处理高度稀疏数据的方法。
    5. **验证**。如有高覆盖度古基因组，将填充基因型与之比较。

!!! warning "特殊填充应用的注意事项"
    在特殊填充场景下，应注意以下几点。

    - **参考面板质量**。确保面板适用于研究场景，质量高且群体匹配。
    - **验证**。尽可能验证填充结果，例如与金标准分型比较。
    - **质量指标**。使用针对具体场景的指标，如 HLA 填充置信度评分。
    - **群体匹配**。祖源匹配在特殊应用中尤为重要。

---


## 参考文献 {#references}

- (**Li 与 Stephens 模型**) Li, N., & Stephens, M. (2003). Modeling linkage disequilibrium and identifying recombination hotspots using single-nucleotide polymorphism data. Genetics, 165(4), 2213-2233. https://doi.org/10.1093/genetics/165.4.2213

- (**Minimac**) Das, S., Forer, L., Schönherr, S., Sidore, C., Locke, A. E., Kwong, A., ... & Fuchsberger, C. (2016). Next-generation genotype imputation service and methods. Nature Genetics, 48(10), 1284-1287. https://doi.org/10.1038/ng.3656

- (**HIBAG**) Zheng, X., Shen, J., Cox, C., Wakefield, J. C., Ehm, M. G., Nelson, M. R., & Weir, B. S. (2014). HIBAG—HLA genotype imputation with attribute bagging. The Pharmacogenomics Journal, 14(2), 192-200. https://doi.org/10.1038/tpj.2013.18

- (**GLIMPSE**) Rubinacci, S., Ribeiro, D. M., Hofmeister, R. J., & Delaneau, O. (2021). Efficient phasing and imputation of low-coverage sequencing data using large reference panels. Nature Genetics, 53(1), 120-126. https://doi.org/10.1038/s41588-020-00756-0

- (**古 DNA 填充**) Margaryan, A., Lawson, D. J., Sikora, M., Racimo, F., Rasmussen, S., Moltke, I., ... & Willerslev, E. (2020). Population genomics of the Viking world. Nature, 585(7825), 390-396. https://doi.org/10.1038/s41586-020-2225-9

## 更正 {#correction}

- **2026-12-21 · A28** 在 VCF 导入命令中指定 DS。
- **2026-12-21 · A51** 区分 INFO 后验不确定性和剂量方差比。
- **2026-12-21** 调整间距以正确显示 Markdown 列表。
