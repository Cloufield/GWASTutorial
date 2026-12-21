# 基因组坐标转换 {#liftover}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../37_liftover/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


本教程介绍**基因组坐标转换（liftover）**的基本原理，以及如何在不同参考基因组版本之间转换**汇总统计量（summary statistics，sumstats）**中的坐标。

!!! note "理解坐标系"
    使用坐标转换工具前，需要先理解**从 1 开始**计数（VCF、UCSC 网页界面）和**从 0 开始**计数（BED、UCSC 数据表）两种坐标系的区别。混用坐标系是转换出错的常见原因。

    详细说明和转换规则见[坐标系](38_coordinate_system.md)。

---

**本页目录**

[TOC]

---

## 什么是坐标转换？ {#liftover_1}

**坐标转换**指将基因组坐标从一个参考基因组版本转换到另一个版本（例如 **hg19 → hg38**），同时尽可能保留原有的序列对应关系。

以下情形需要进行坐标转换。

- 各数据集生成时使用了不同版本的参考基因组。
- 需要整合全基因组关联研究（GWAS）的汇总统计量、注释或功能数据。
- 需要将以往的分析更新到较新的参考基因组版本。

!!! note "重要提示　坐标转换作用于序列坐标层面"
    坐标转换只在**序列坐标层面**进行。

    - 它**不能**保证保留基因注释或生物学解释。
    - 转换后的注释区间可能断裂或变得不连续。
    - 转换依赖预先完成的全基因组比对，比对结果保存在 **chain 文件**中。

---

## chain 文件 {#chain-file}

**chain 文件**记录两个基因组组装版本之间的比对关系，是坐标转换所需的核心输入。

- 每条比对链描述源基因组某一区域与目标基因组某一区域之间的**共线映射**。比对可反映插入、缺失、倒位、组装版本特有差异、拷贝数变异、序列空缺和低复杂度区域等。易位等大型重排要用多条独立的比对链表示，无法在单条链内表达。


!!! note "共线映射"
    **共线映射**描述两个基因组区域在保持染色体上线性次序的前提下如何对应。如果位置 A 和 B 在源基因组中以某种顺序排列，那么它们在目标基因组中也会以相同的相对次序出现（可能在相反的链上），没有发生重排。

    可以写成以下形式。

    源区域　A → B → C

    目标区域　A′ → B′ → C′
    （如果位于负链上，则为 C′ → B′ → A′）


    主要特征

    - 一个源区间 ↔ 一个目标区间
    - 包含链方向信息

    chain 文件**只记录序列的对应关系**，不包含基因、SNP ID 或注释信息。

---


### 文件格式 {#format}

- 文件扩展名为 `.chain` 或 `.chain.gz`。
- 采用按行组织的纯文本格式。
- 由 UCSC 基因组比对流程生成。

每条比对链包含以下内容。

- 一行头信息，描述源区域和目标区域。
- 多行比对块信息，描述对齐的片段及空缺。

---


## chain 文件示例（简化版） {#example-of-a-chain-file-simplified}

```text
chain 123456 chr1 249250621 + 100000 100615 chr1 248956422 + 100200 100815 950
300 10 15
200 5  0
100
```

| `chain` | `123456` | `chr1` | `249250621` | `+` | `100000` | `100615` | `chr1` | `248956422` | `+` | `100200` | `100815` | `950` |
| ------- | -------- | ------ | ----------- | --- | -------- | -------- | ------ | ----------- | --- | -------- | -------- | ----- |
| 记录类型 | 比对链得分 | 源染色体 | 源染色体长度 | 源链方向 | 源起点（从 0 开始） | 源终点 | 目标染色体 | 目标染色体长度 | 目标链方向 | 目标起点（从 0 开始） | 目标终点 | 比对链 ID |

**译注**　英文原表将得分和 ID 的位置写反了。根据 [UCSC 的 chain 格式说明](https://genome.ucsc.edu/goldenPath/help/chain.html)，第二列为得分（score），末列为标识符（id），上表已据此更正。

---


### 比对块记录行 {#block-lines}

每行描述一个对齐的片段及其后的空缺。

```
chain 123456 chr1 249250621 + 100000 100615 chr1 248956422 + 100200 100815 950
300 10 15  <- this line
200 5  0
100
```

| `300` | `10` | `15` |
| ----- | ---- | ---- |
| 比对块长度（bp） | 源基因组中的空缺（bp） | 目标基因组中的空缺（bp） |


```
chain 123456 chr1 249250621 + 100000 100615 chr1 248956422 + 100200 100815 950
300 10 15  
200 5  0  <- this line
100
```

| `200` | `5` | `0` |
| ----- | --- | --- |
| 比对块长度 | 源序列中的空缺 | 目标序列无空缺 |

```
chain 123456 chr1 249250621 + 100000 100615 chr1 248956422 + 100200 100815 950
300 10 15  
200 5  0  
100 <- this line
```

| `100` |
| ----- |
| 最后一个比对块（后面没有空缺） |


```
Source: chr1:100000 ──300bp── gap10 ──200bp── gap5 ──100bp──
Target: chr1:100200 ──300bp── gap15 ──200bp── gap0 ──100bp──
```

---

!!! info "如何创建 chain 文件"

    创建 chain 文件包括两个主要步骤，即 **BLAT 比对**和 **chain/net 构建**。以下介绍 UCSC 用于同一物种不同组装版本之间坐标转换的流程。

    ### 第一步　BLAT 比对 {#step-1-blat-alignment}

    1. **准备基因组**
        - 将源基因组和目标基因组转换为 **2bit 格式**（`.2bit`）。
        - 使用 `twoBitInfo` 生成染色体长度文件。

    2. **划分基因组**
        - 将两个基因组划分成若干块，每块通常约 1,000 万个碱基。
        - 对于较小的基因组，每条染色体各为一块。
        - 对于较大的基因组，一条染色体可能分成多块。
        - 所用工具为 kent 源码树中的 `partitionSequence.pl`。
        - 输出为坐标范围列表（`.lst` 文件）。

    3. **配置 BLAT**
        - 为目标基因组创建 **11.ooc 文件**（overlap-only count）。
        - 此文件帮助 BLAT 高效跳过重复区域。
        - 其内容根据基因组大小和重复序列含量计算得到。

    4. **用 BLAT 两两比对**
        - 将每个查询序列块与每个目标序列块分别用 BLAT 比对。
        - 参数为 `-tileSize=11`、`-minScore=100`、`-minIdentity=98`、`-fastMap`。
        - 对于较大的查询序列块，再细分为约 5000 bp 的片段进行比对。
        - 输出为 **PSL 文件**（成对序列比对格式）。
        - 每个 PSL 文件记录一个查询序列块和一个目标序列块之间的比对结果。

    ### 第二步　构建 chain/net {#step-2-chainnet-construction}

    5. **连接比对块**（`axtChain`）
        - 将 PSL 比对结果转换为**原始 chain 文件**。
        - 将 PSL 文件中的**共线**比对块分到同一组。
        - 允许存在由插入和缺失造成的空缺。
        - 保留链方向和次序信息。
        - 参数为 `-linearGap=medium`（也可根据基因组相似度选择 `loose` 或 `tight`）。
        - 输出为原始 chain 文件，每条染色体或每个序列块各一个文件。

    6. **合并比对链并排序**
        - 使用 `chainMergeSort` 合并所有序列块的比对链。
        - 为每条比对链分配唯一 ID。
        - 将合并后的比对链拆成便于管理的文件（如每个文件 100 条链）。
        - 输出为合并和排序后的 chain 文件。

    7. **构建比对网络**（`chainNet`）
        - 处理比对链之间的重叠。
        - 根据得分为每个基因组区域选择**最佳比对链（主链）**。
        - 为重复区域和旁系同源区域保留次级比对链。
        - 需要两个基因组各自的染色体长度文件。
        - 输出为记录比对链层级关系的 **net 文件**（`.net`）。

    8. **提取主链**（`netChainSubset`）
        - 从比对网络中提取主链。
        - 用 `chainStitchId` 拼接具有相同 ID 的比对链。
        - 输出为可用于坐标转换的主链文件。

    9. **生成最终的 chain 文件**
        - 串联所有主链。
        - 压缩为 `.chain.gz` 格式。
        - 输出为**可直接用于坐标转换的 chain 文件**，如 `hg19ToHg38.over.chain.gz`。

    ### 主要工具和程序 {#key-tools-and-programs}

    - **BLAT**　用于寻找相似区域的快速序列比对工具
    - **axtChain**　将比对结果（PSL/AXT）转换为 chain 格式
    - **chainMergeSort**　合并 chain 文件并排序
    - **chainNet**　创建比对网络，处理比对链的重叠
    - **netChainSubset**　从比对网络中提取主链
    - **chainStitchId**　为拼接的比对链分配一致的 ID

    ### 注意事项 {#notes}

    - **同一物种**内的转换使用 BLAT，并设定高一致性阈值（98% 及以上）。
    - **跨物种**转换使用 LASTZ 或类似工具，采用不同的参数。
    - 该过程计算量很大，对于大型基因组可能需要使用计算集群。
    - 也可以使用 UCSC 的 `DoSameSpeciesLiftOver.pl` 自动执行整个流程。

    ### 参考资料 {#references}

    - UCSC 基因组浏览器 Wiki 的 **Chains and Nets**
      https://genomewiki.ucsc.edu/index.php/Chains_Nets
    - UCSC 基因组浏览器 Wiki 的 **Same species lift over construction**
      https://genomewiki.ucsc.edu/index.php?title=Same_species_lift_over_construction
    - UCSC 基因组浏览器 Wiki 的 **SameSpeciesChainNet.sh**（构建 chain/net 的脚本）
      https://genomewiki.ucsc.edu/images/d/d3/SameSpeciesChainNet.sh.txt
    - UCSC 基因组浏览器 Wiki 的 **SameSpeciesBlatSetup.sh**（配置 BLAT 的脚本）
      https://genomewiki.ucsc.edu/images/9/91/SameSpeciesBlatSetup.sh.txt
    - UCSC 基因组浏览器 Wiki 的 **BlatJob.csh**（执行 BLAT 作业的脚本）
      https://genomewiki.ucsc.edu/images/f/fa/BlatJob.csh.txt

---


## 坐标转换的具体过程 {#how-liftover-is-performed}

所需输入包括以下两项。

- 待转换的坐标（如汇总统计量中的 SNP 位置）
- 描述源基因组到目标基因组比对关系的 chain 文件

坐标转换工具依次执行以下步骤。

1. 找到覆盖源坐标的比对链。
2. 确定该坐标所在的比对块。
3. 根据需要处理偏移、链方向变化或倒位。
4. 输出目标基因组中对应的坐标。

如果出现以下任一情况，

- 没有合适的比对链，或
- 坐标落在未对齐的区域，  

→ 该位置就会**转换失败**，应在结果中报告或将其过滤掉。

常用工具

- UCSC `liftOver`
- CrossMap
- Picard `LiftoverVcf`

---




## 比对链得分 {#scores}

每条比对链都有一个反映比对可靠性的**得分**。

得分通常由以下因素决定。

- 对齐的碱基数
- 匹配与错配的质量
- 对空缺和重排的惩罚

得分之所以重要，有以下原因。

- 一个区域可能出现在多条比对链中，例如重复区域。
- 坐标转换时可使用**得分最高且满足条件的比对链**。
- 得分较低的比对链视为次级映射。

高分不等于生物学上正确。  
得分仅反映**序列层面的相似性**。

---

## 坐标转换失败的常见原因 {#common-reasons-for-liftover-failures}

| 转换结果（观察现象） | 主要机制 | hg19 与 hg38 之间的变化 | 常见基因组背景 | 对 GWAS 的实际影响 |
| ------------------------------------------------ | -------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------- | ---------------------------------------------- |
| **转换失败（无输出坐标）** | 缺乏有效比对链 | hg19 对应区域在 hg38 中缺乏同源序列或连续的比对链 | 端粒、着丝粒周围区域、组装空缺 | 转换过程中丢弃该变异 |
| | 着丝粒或空缺重新界定 | hg38 重建了着丝粒和空缺，或改变了其位置 | 着丝粒两侧 | 汇总统计量转换失败率高 |
| | 映射有歧义（丢弃） | hg19 坐标可映射到多个 hg38 位点，较保守的工具会将其丢弃 | 片段重复区域、免疫相关位点、嗅觉受体（OR）基因簇 | 转换后找不到该变异 |
| | 忽略 ALT 重叠群 | 仅在工具未使用的 ALT 或诱饵（decoy）重叠群上存在有效映射 | HLA、多态性区域 | UCSC liftOver 转换失败，但 dbSNP 中有记录 |
| | 坐标系错误 | 混用从 0 和从 1 开始的坐标，或误解区间含义 | 任意位点 | 误判为转换失败或等位基因不匹配 |
| **一对多映射（有歧义）** | 解析片段重复 | hg38 更明确地表示重复或旁系同源序列 | 免疫基因簇、近端粒区域 | 工具可能丢弃该位点或任意选择一个位置 |
| | 跨染色体重复 | 重复序列被重新分配到多条染色体 | 着丝粒周围的重复区域 | 表面上发生染色体变化或出现歧义 |
| **多对一映射（坐标合并）** | 组装纠正或合并 | hg38 移除了 hg19 中冗余或错误组装的序列 | 片段重复、重复序列 | 多个 hg19 变异对应同一 hg38 位置 |
| | 插入缺失导致坐标压缩 | hg38 中的缺失使 hg19 中相邻的碱基对应同一个碱基 | 插入缺失密集区域 | 转换后出现重复位置 |
| | 变异规范化 | hg19 中的不同表示在 hg38 上规范化为同一个变异 | 插入缺失、左对齐规范化位点 | 需要去重 |
| **重新分配染色体** | 纠正错误组装 | hg19 中被放错染色体的序列在 hg38 中得到纠正 | 重复或多拷贝区域 | 变异映射到不同的染色体 |
| **区间拆分或丢弃** | 区间内部出现比对链断点 | 只有部分区间能连续映射 | 结构变异边界 | 不满足 minMatch 时丢弃区间 |
| **明确的一对一映射** | 唯一、稳定的序列 | 区域未发生变化，且能够唯一比对 | 大部分常染色质区域 | 可用于下游 GWAS |



坐标转换为什么会失败？以 hg19 → hg38 为例说明实际原因。

如果使用 chain 文件时，无法将某个基因组坐标或区间从 hg19
**唯一、可靠且一致地**映射到 hg38，就会出现转换失败。
以下是 hg19 → hg38 转换中最常见的原因，尤其与 GWAS 有关。

---

## UCSC liftOver 与 NCBI 基因组重映射的比较 {#ucsc-liftover-vs-ncbi-genome-remapping}

**（1）方法不同。** UCSC liftOver 基于预先计算的全基因组比对链投射坐标。NCBI Genome Remapping（ReMap）使用 NCBI 的基因组比对结果在不同组装版本间投射基因组特征。在从 GRCh37 过渡到 GRCh38 时，dbSNP 的重映射还利用了侧翼序列信息。

**（2）为什么转换结果可能不同？** UCSC liftOver 的默认策略偏保守，例如，同一物种的转换默认要求高匹配比例和唯一映射。它常丢弃有歧义或不唯一的映射，只保留明确的一对一坐标。考虑替代序列（ALT）的重映射流程（包括部分针对 GRCh38 的流程）则可能保留多个位置或 ALT 上的位置，并明确标出歧义。这有助于解释为什么有些变异用 UCSC liftOver 转换失败，仍能在 dbSNP 中查到对应的 GRCh38 位置。

---


### 主要参考资料 {#key-references}

- **NCBI Insights: NCBI Remap**　重映射“利用基因组比对将特征从一条序列投射到另一条序列”。  
   https://ncbiinsights.ncbi.nlm.nih.gov/2014/01/16/ncbis-genome-remapping-service-assists-in-the-transition-to-the-new-human-genome-reference-assembly-grch38/

- **Ensembl 博客（dbSNP 与 GRCh38）**　在 GRCh37 向 GRCh38 过渡期间，使用**提交给 dbSNP 的侧翼序列信息**重新映射具有多个匹配位置的变异。  
   https://www.ensembl.info/2014/07/30/variation-annotation-for-grch38/

---

## 为什么多个 hg19 位置会映射到同一个 hg38 位置？ {#why-multiple-hg19-positions-liftover-to-the-same-hg38-position}

这是**可能出现的正常现象**，反映了不同组装版本间的真实差异，
并不意味着软件出错。下面用**具体的简化示例**说明主要机制。

> 符号说明
>
> - hg19 位置为从 1 开始计数的单碱基坐标。
> - “→”表示在 hg38 上的转换结果。
> - 以下均为示意例子，不对应具体位点。

---

### 1. hg38 中合并或缩短的区域（组装纠正） {#1-collapsed-or-shortened-regions-in-hg38-assembly-correction}

hg38 修正了以下几类区域。

- 过度扩展的区域
- 冗余区域
- 错误组装的区域

hg19 中多余或重复的碱基在 hg38 中被移除后，
原先的多个坐标可能落到同一个 hg38 坐标上，
因为 hg38 在这段区域实际上更“短”。

**简化示例（重复片段合并）**

```text
hg19 sequence (misassembled / duplicated):
... A B C [D E F] [D E F] G H ...
        ^ copy1    ^ copy2

hg38 sequence (corrected, only one copy retained):
... A B C [D E F] G H ...
```

坐标变化示意

- hg19:pos=1000（副本 1 中的 D）→ hg38:pos=2000（D）
- hg19:pos=1003（副本 2 中的 D）→ hg38:pos=2000（D） ✅ 多对一

**结果**　hg19 中“多出来”的碱基或片段在 hg38 中没有各自独立的位置，
因而出现多对一映射。

---

### 2. 重复序列压缩和多拷贝解析（从多个有歧义的拷贝到单个位点） {#2-repeat-compression-and-duplication-resolution-multi-copy-ambiguity-one-locus}

hg19 中存在以下情况。

- 重复序列被合并，或拷贝数不准确。
- 重复序列难以确定位置。

在 hg38 中，

- 重复序列的表示和比对得到了改进。
- 一些比对链中证据最充分的映射可能会被“合并”，
  也可能在你的分析流程随后进行规范化或去重时被合并。

这些情况可能产生表面上的多对一结果，
尤其是在多个重复序列比对效果同样好时。

**简化示例（hg19 中两个几乎相同的重复拷贝比对到 hg38 中一个最合适的位点）**

```text
hg19:
... [ATATATAT] ........ [ATATATAT] ...
    R1                  R2

hg38 (or the chain’s best-supported mapping):
... [ATATATAT] ...
    R
```

坐标变化示例

- hg19:pos=50010（R1 中的 A）→ hg38:pos=80010（A）
- hg19:pos=90010（R2 中的 A）→ hg38:pos=80010（A） ✅ 多对一

**实际操作中的注意事项**

- 一些坐标转换工具会把这种情况标记为**有歧义**（多重映射），
  并丢弃其中一个或两个位置。

- 即使工具的原始输出不同，多对一的现象也常常会在
  **转换后去重或规范化**时出现。

---

### 3. 插入缺失与坐标压缩（相邻的 hg19 碱基对应同一个 hg38 碱基） {#3-indels-and-coordinate-compression-adjacent-hg19-bases-map-onto-one-hg38-base}

不同组装版本之间的插入或缺失可能导致以下现象。

- hg19 的几个相邻碱基对应 hg38 的同一个碱基。
- 这种现象常见于插入缺失附近或低复杂度序列中。

基于比对链的序列比对包含空缺。在用锚点表示空缺边界的示意中，
多个源位置可能对应同一个目标锚点。
这并不表示空缺内部的每个碱基都能直接比对到目标序列。

#### 3.1 hg38 存在缺失（hg19 多出一些碱基） {#31-deletion-in-hg38-hg19-has-extra-bases}

```text
hg19:
... A C T [G G G] T A ...
        ^ extra in hg19

hg38 (deletion of "GGG"):
... A C T T A ...
```

缺失区块附近的映射示意

- hg19:pos=1200（缺失区块前的最后一个碱基）→ hg38:pos=3400
- hg19:pos=1201 (G) → hg38:pos=3400
- hg19:pos=1202 (G) → hg38:pos=3400
- hg19:pos=1203 (G) → hg38:pos=3400
- hg19:pos=1204（缺失区块后的第一个碱基）→ hg38:pos=3401

在这个例子中，多个 hg19 位置“堆叠”到同一比对锚点的
hg38 坐标上。✅ 多对一

#### 3.2 不同的变异表示在规范化后合并 {#32-different-variant-representations-collapse-after-normalization}

同一个插入缺失变异在 hg19 上的两种表示形式

- 变异 A　pos=100, REF=AT, ALT=A（删除 T）
- 变异 B　pos=101, REF=T, ALT=-（同一缺失的另一种表示）

转换到 hg38 并进行左对齐规范化后，

- 两者都可能变成 pos=500, REF=AT, ALT=A

这看起来像“两个 hg19 位置 → 一个 hg38 位置”，但真正原因是
**变异表示方式及规范化**，未必是比对链压缩。

---

## UCSC LiftOver 工具 {#ucsc-liftover-tool}

有关 UCSC LiftOver 工具的安装、用法和示例等详细信息，请参阅 [LiftOver.md](LiftOver.md)。

---


## 参考文献 {#references_1}

- Kent WJ et al. *The Human Genome Browser at UCSC*. Genome Research, 2002.  
- Kent WJ et al. *The UCSC Genome Browser Database: update papers*. Nucleic Acids Research.  
- UCSC 基因组浏览器 Wiki 的 **Chains and Nets**  
  https://genomewiki.ucsc.edu/index.php/Chains_Nets  
- UCSC 基因组浏览器 Wiki 的 **Same species lift over construction**  
  https://genomewiki.ucsc.edu/index.php?title=Same_species_lift_over_construction  
- UCSC 基因组浏览器 Wiki 的 **SameSpeciesChainNet.sh**（构建 chain/net 的脚本）  
  https://genomewiki.ucsc.edu/images/d/d3/SameSpeciesChainNet.sh.txt  
- UCSC 基因组浏览器 Wiki 的 **SameSpeciesBlatSetup.sh**（配置 BLAT 的脚本）  
  https://genomewiki.ucsc.edu/images/9/91/SameSpeciesBlatSetup.sh.txt  
- UCSC 基因组浏览器 Wiki 的 **BlatJob.csh**（执行 BLAT 作业的脚本）  
  https://genomewiki.ucsc.edu/images/f/fa/BlatJob.csh.txt  
- Zhao H et al. *A comprehensive evaluation of genome coordinate liftover tools*. NAR Genomics and Bioinformatics, 2020.

## 更正记录 {#correction}
- **2026-12-21 · B02** 仓库内使用章节目录链接，导出站点时改为页面链接。
- **2026-12-21** 补充空行，确保 Markdown 正确渲染列表。
