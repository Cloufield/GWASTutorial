---
module_id: 10_PRS
type: hands_on
title: PRS 基础
prerequisites: [04_Data_QC, 06_Association_tests]
produces: [1kgeas.clumped]
primary_script: clumping.sh
tools: [plink, plink2, python]
concepts:
  - polygenic risk score
  - clumping and thresholding
---

# 多基因风险评分 {#polygenic-risk-scores}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../10_PRS/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 定义 {#definition}

**多基因风险评分（polygenic risk score，PRS）**也称**多基因评分（polygenic score，PGS）**或**遗传风险评分（genetic risk score，GRS）**。它汇总遗传变异对某疾病或性状的效应量，即对与该疾病或性状相关的等位基因计数加权求和。

样本 j 的 PRS 计算如下。

$$PRS_j = \sum_{i=1}^{M} x_{i,j}\beta_i$$

- $\beta_i$ 是变异 $i$ 的效应量。
- $x_{i,j}$ 是样本 $j$ 在变异 $i$ 上的效应等位基因计数。
- $M$ 是变异数。

---


## PRS 分析流程 {#prs-analysis-workflow}

1. 利用基础数据**构建 PRS 模型**
2. 通过**验证**选出拟合最好的参数
3. 在独立人群中**评估**模型

---


## 方法 {#methods}

|类别|说明|代表方法|
|-|-|-|
|P 值阈值筛选| P + T |C+T、PRSice|
|Beta 收缩|全基因组 PRS 模型|LDpred、PRS-CS|

本教程先简要介绍如何用示例数据构建 PRS 模型，再演示如何从 PGS Catalog 下载 PRS 模型并应用于示例基因型数据。

---

## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **基因型数据（PLINK 二进制格式）** —— [04_Data_QC/sample_data.clean](04_Data_QC.md)。
    - **权重** —— 用 `extract.sh` 准备日本生物银行（BBJ）2 型糖尿病（T2D）数据，供聚类与评分使用。下文另用第 06 章的示例演示 LD 聚类。
    - **软件** —— PLINK 1.9 用于聚类，PLINK 2 用于评分和 PCA，Python 3.10+ 用于提取数据。
    - **参考资源 PGS Catalog**（可选）—— 已发表的评分，见[用 PLINK 计算 PRS](#calculate-prs-using-plink)。

---

## 示例脚本 {#sample-script}

!!! example "运行 C+T 辅助脚本"
    ```bash
    cd 10_PRS
    bash extract.sh && bash clumping.sh
    ```

先准备 `../04_Data_QC/sample_data.clean.bim`。辅助脚本从 [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706) 下载 BBJ T2D 数据（45,383 名病例和 132,032 名对照）。若已有[共享缓存](datasets.md#gwas-summary-statistics)，运行 `bash extract.sh --offline`。

辅助脚本将 GRCh37 坐标和等位基因对与质控面板匹配，然后用面板中的 ID 写出 `GCST90018706.T2D.tsv.gz`。`BETA` 和 `AF_Allele2` 的 Catalog 效应等位基因均为 `Allele2`。评分前检查匹配数量和等位基因频率。更换数据版本时重新聚类和评分。随附的模拟表型保持不变。

---

## 使用 PLINK 进行 C+T/P+T {#ctpt-using-plink}

P+T 代表剪枝与阈值筛选（Pruning + Thresholding），也称聚类与阈值筛选（Clumping and Thresholding，C+T），是一种简单直观的 PRS 模型构建方法。

!!! info "聚类（Clumping）"

    聚类是基于 P 值的连锁不平衡（LD）剪枝方法，用于在同一区域有多个显著关联且彼此 LD 很强时选择变异。

    PLINK 聚类有三个重要参数。

    - clump-p1 0.0001       # 索引 SNP 的显著性阈值
    - clump-r2 0.10         # 聚类的 LD 阈值
    - clump-kb 250          # 聚类的物理距离阈值

下例用第 06 章的关联分析结果演示聚类，写出 `1kg_eas.clumped`。计算 BBJ 评分时，`clumping.sh` 使用 `t2d_plink_reduced.txt` 和参数 `--clump-p1 1 --clump-r2 0.1 --clump-kb 250`，写出 `1kgeas.clumped`。更宽的 P 值范围有助于评估多种评分阈值。

!!! example "用 PLINK 对第 06 章的结果聚类"

    ```
    #!/bin/bash
    
    plinkFile=../04_Data_QC/sample_data.clean
    sumStats=../06_Association_tests/1kgeas.B1.glm.firth
    
    plink \
        --bfile ${plinkFile} \
        --clump-p1 0.0001 \
        --clump-r2 0.1 \
        --clump-kb 250 \
        --clump ${sumStats} \
        --clump-snp-field ID \
        --clump-field P \
        --out 1kg_eas
    ```

    输出日志
    ```
    --clump: 40 clumps formed from 307 top variants.
    ```

    只看表头和第一组聚类的 SNP。

    ```
    head -n 2 1kg_eas.clumped
      CHR    F              SNP         BP        P    TOTAL   NSIG    S05    S01   S001  S0001    SP2
    2    1   2:55513738:C:T   55513738   1.69e-15       52      0      3      1      6     42 2:55305475:A:T(1),2:55338196:T:C(1),2:55347135:G:A(1),2:55351853:A:G(1),2:55363460:G:A(1),2:55395372:A:G(1),2:55395578:G:A(1),2:55395807:C:T(1),2:55405847:C:A(1),2:55408556:C:A(1),2:55410835:C:T(1),2:55413644:C:G(1),2:55435439:C:T(1),2:55449464:T:C(1),2:55469819:A:T(1),2:55492154:G:A(1),2:55500529:A:G(1),2:55502651:A:G(1),2:55508333:G:C(1),2:55563020:A:G(1),2:55572944:T:C(1),2:55585915:A:G(1),2:55599810:C:T(1),2:55605943:A:G(1),2:55611766:T:C(1),2:55612986:G:C(1),2:55619923:C:T(1),2:55622624:G:A(1),2:55624520:C:T(1),2:55628936:G:C(1),2:55638830:T:C(1),2:55639023:A:T(1),2:55639980:C:T(1),2:55640649:G:A(1),2:55641045:G:A(1),2:55642887:C:T(1),2:55647729:A:G(1),2:55650512:G:A(1),2:55659155:A:G(1),2:55665620:A:G(1),2:55667476:G:T(1),2:55670729:A:G(1),2:55676257:C:T(1),2:55685927:C:A(1),2:55689569:A:T(1),2:55689913:T:C(1),2:55693097:C:G(1),2:55707583:T:C(1),2:55720135:C:G(1)
    ```

---


## 用 PRS-CS 收缩 Beta {#beta-shrinkage-using-prs-cs}

$$ \beta_j | \Phi_j \sim N(0,\phi\Phi_j) ,  \Phi_j \sim g $$

参考文献：Ge, T., Chen, C. Y., Ni, Y., Feng, Y. C. A., & Smoller, J. W. (2019). Polygenic prediction via Bayesian regression and continuous shrinkage priors. Nature communications, 10(1), 1-10.

---


## 参数调优 {#parameter-tuning}

|方法|说明|
|-|-|
|交叉验证|10 折交叉验证，通常需要大规模基因型数据集。|
|独立人群|在相同祖源的独立人群中验证。|
|伪验证|部分方法仅使用基础 GWAS 汇总统计量，就能估计单个最优收缩参数。|

---


## PGS Catalog {#pgs-catalog}

和 GWAS Catalog 类似，现在可以从 PGS Catalog 下载已发表的 PRS 模型。

网址：http://www.pgscatalog.org/

<img width="800" alt="PGS Catalog 网站示例" src="https://user-images.githubusercontent.com/40289485/213737219-efe31848-ab72-4962-9045-2203a0733728.png">

参考文献：Lambert, S. A., Gil, L., Jupp, S., Ritchie, S. C., Xu, Y., Buniello, A., ... & Inouye, M. (2021). The Polygenic Score Catalog as an open database for reproducibility and systematic evaluation. Nature Genetics, 53(4), 420-425.

---


## 用 PLINK 计算 PRS {#calculate-prs-using-plink}

```
plink --score <score_filename> [variant ID col.] [allele col.] [score col.] ['header']
```

- `<score_filename>` 为评分文件。
- `[variant ID col.]` 为变异 ID 所在列的列号。
- `[allele col.]` 为效应等位基因的列号。
- `[score col.]` 为效应值 beta 的列号。
- `['header']` 表示跳过首行表头。

关于 `plink --score` 的详细文档见[这里](https://www.cog-genomics.org/plink/1.9/score)。

!!! example
    ```
    # genotype data
    plinkFile=../04_Data_QC/sample_data.clean
    # summary statistics for scoring
    sumStats=./t2d_plink_reduced.txt
    # SNPs after clumping
    awk 'NR>1 && NF>=3{print $3}' 1kgeas.clumped >  1kgeas.valid.snp
    
    plink \
        --bfile ${plinkFile} \
        --score ${sumStats} 1 2 3 header \
        --extract 1kgeas.valid.snp \
        --out 1kgeas
    ```


按 P 值设定阈值时，可以创建范围文件和 P 值文件。

使用以下选项。
```
--q-score-range <range file> <data file> [variant ID col.] [data col.] ['header']
```

!!! example
    ```
    # SNP - P value file for thresholding
    awk 'NR>1 {print $1,$4}' ${sumStats} > SNP.pvalue
    
    # create a range file with 3 columns: range label, p-value lower bound, p-value upper bound
    cat > range_list << EOF
    pT0.001 0 0.001
    pT0.05 0 0.05
    pT0.1 0 0.1
    pT0.2 0 0.2
    pT0.3 0 0.3
    pT0.4 0 0.4
    pT0.5 0 0.5
    EOF
    ```

    然后根据 P 值范围计算评分。

    ```
    plink2 \
        --bfile ${plinkFile} \
        --score ${sumStats} 1 2 3 header cols=nallele,scoreavgs,denom,scoresums \
        --q-score-range range_list SNP.pvalue \
        --extract 1kgeas.valid.snp \
        --out 1kgeas
    ```

    将得到以下文件。
    ```
    1kgeas.pT0.001.sscore
    1kgeas.pT0.05.sscore
    1kgeas.pT0.1.sscore
    1kgeas.pT0.2.sscore
    1kgeas.pT0.3.sscore
    1kgeas.pT0.4.sscore
    1kgeas.pT0.5.sscore
    ```

    GCST90018706 示例聚类后在 0.1 阈值下保留 31,324 个变异。以下展示第 04 章质控面板的前三个评分。

    ```bash
    head -n 4 1kgeas.pT0.1.sscore
    ```

    ```text
    #IID  ALLELE_CT  DENOM  SCORE1_AVG  SCORE1_SUM
    HG00403  62100  62648  0.000202324  12.6752
    HG00404  62182  62648  0.000253166  15.8604
    HG00406  61840  62648  9.02421e-05  5.65349
    ```

### 评估评分 {#evaluating-the-scores}

使用 `10_PRS` 下的 `prs_tutorial.ipynb` 处理 PLINK 2 的 `.sscore` 文件。各标签来自 `range_list`，从 0.001 开始。示例使用 `SCORE1_AVG`（总和除以其对应的等位基因分母），与总分比较前请先核实分母。单独的历史 `.profile` 练习使用 PLINK 1 评分及独立输入。历史分析集分别为 498 人中 199 名病例和 502 人中 200 名病例。每次运行都要重新统计资料完整的样本。

使用安装了 `prslink==0.0.1` 的 Python 3.10 内核。示例仅按 IID 合并，会检查各文件的 IID 是否唯一且无缺失。不同家庭间存在重复 IID 时，运行前请建立共用的 FID/IID 映射。核查表每行列出截至该步所有输入共有的 ID 数。最终分析还排除缺失值和无效病例编码。请将重新编码为 0/1 的结局保留为整数，因为 PRSlink 0.0.1 将浮点型结局视为定量性状。核实 TYPE=B、N 和 N_CASE。旧版 Notebook（`docs/prs_evaluation.ipynb`）还演示了如何在同一样本上重新生成 profile 文件，以控制其他条件、比较格式。

<span id="the-simulated-t2d-population-prevalence-is-k-04-report-the-observed-case-fraction-separately-scores-and-thresholds-are-compared-in-the-same-simulated-sample-here-select-thresholds-in-validation-data-and-evaluate-a-fixed-model-in-independent-individuals-or-use-nested-resampling-record-exclusions-at-each-merge-both-simulation-and-scoring-involve-t2d-summary-effects-verify-the-two-weight-sources-and-check-discovery-overlap-and-evaluate-calibration-as-well-as-discrimination"></span>
模拟 T2D 的群体患病率 K = 0.4。观测到的病例比例应另行报告。这里在同一模拟样本中比较评分和阈值。实际应在验证数据中选择阈值，固定模型后在独立个体中评估，或采用嵌套重抽样。记录每次合并的排除情况。模拟和评分都涉及 T2D 汇总效应，应核实两组权重的来源并检查发现样本是否重叠，同时评估校准度和区分度。

---


## PRS 的组合评分方法 {#meta-scoring-methods-for-prs}

近期研究表明，通过组合评分方法汇集多个性状构建的 PRS 模型，表现可能优于基于单个性状的模型。
Inouye 等人率先使用这一方法，将多个 PRS 模型组合成冠状动脉疾病（CAD）的 PRS 模型。

!!! note "用组合评分构建 PRS 的潜在优势"

    - 提高标记覆盖度
    - 降低基因分型或基因型填充的不确定性
    - 提高效应量估计准确度

    参考文献：Inouye, M., Abraham, G., Nelson, C. P., Wood, A. M., Sweeting, M. J., Dudbridge, F., ... & UK Biobank CardioMetabolic Consortium CHD Working Group. (2018). Genomic risk prediction of coronary artery disease in 480,000 adults: implications for primary prevention. Journal of the American College of Cardiology, 72(16), 1883-1893.

!!! info "弹性网络"
    存在高度相关的变量时，弹性网络（elastic net）是常用的变量选择方法，例如相关疾病的 PRS 往往高度相关。拟合线性或逻辑回归模型时加入 L1 和 L2 惩罚项进行正则化。

    $$\hat\beta=\arg\min_{\beta}\left(\|y-X\beta\|_2^2+\lambda_2\|\beta\|_2^2+\lambda_1\|\beta\|_1\right)$$

    截距不加惩罚。二分类结局应使用适当的负对数似然。
    验证后，可利用其他具有遗传相关性的疾病的不同 PRS 生成新的 PRS。  

    $$PRS_{meta} = {w_1}PRS_{Trait1} + {w_2}PRS_{Trait2} + {w_3}PRS_{Trait3} + ... $$

    示例：Abraham, G., Malik, R., Yonova-Doing, E., Salim, A., Wang, T., Danesh, J., ... & Dichgans, M. (2019). Genomic risk score offers predictive performance comparable to clinical risk factors for ischaemic stroke. Nature communications, 10(1), 1-10.

---



## 关键术语 {#key-terms}

多基因风险评分、多基因评分、聚类与阈值筛选、LDpred、PRS-CS、PGS Catalog

---

## 参考文献 {#references}

- **PLINK** : Purcell, Shaun, et al. "PLINK: a tool set for whole-genome association and population-based linkage analyses." The American journal of human genetics 81.3 (2007): 559-575.
- **PGS Catalog** : Lambert, Samuel A., et al. "The Polygenic Score Catalog as an open database for reproducibility and systematic evaluation." Nature Genetics 53.4 (2021): 420-425.
- **PRS-CS** : Ge, Tian, et al. "Polygenic prediction via Bayesian regression and continuous shrinkage priors." Nature communications 10.1 (2019): 1-10.
- **PRS 教程**: Choi, Shing Wan, Timothy Shin-Heng Mak, and Paul F. O’Reilly. "Tutorial: a guide to performing polygenic risk score analyses." Nature protocols 15.9 (2020): 2759-2772.
- **metaGRS 1**: Inouye, M., Abraham, G., Nelson, C. P., Wood, A. M., Sweeting, M. J., Dudbridge, F., ... & UK Biobank CardioMetabolic Consortium CHD Working Group. (2018). Genomic risk prediction of coronary artery disease in 480,000 adults: implications for primary prevention. Journal of the American College of Cardiology, 72(16), 1883-1893.
- **metaGRS 2**: Abraham, G., Malik, R., Yonova-Doing, E., Salim, A., Wang, T., Danesh, J., ... & Dichgans, M. (2019). Genomic risk score offers predictive performance comparable to clinical risk factors for ischaemic stroke. Nature communications, 10(1), 1-10.

## 更正记录 {#correction}

- **2026-12-21 · A12** 使用模拟患病率 0.4，单独统计资料完整的样本。
- **2026-12-21 · A13** 区分 PLINK 2 评分与历史 profile 文件，避免文件名冲突。
- **2026-12-21 · A14** 标明样本内评估并要求独立评估。
- **2026-12-21 · A43** 修正标记索引与弹性网络范数。
- **2026-12-21 · B02** 修复源文件和网站的跨章链接。
- **2026-12-21 · B02** 仓库中链接到章节目录，站点导出时替换为页面链接。
- **2026-12-21 · A13** 指明测试过的 PRSlink 接口及逐文件样本检查。
- **2026-12-21** 聚类前核实 BBJ 发布版本、列名和等位基因编码。
- **2026-12-21** 避免说明文字进入目录并保留原链接。
- **2026-12-21** 评分前将 Catalog 的 T2D 权重与质控面板匹配。
- **2026-12-21** 区分两个聚类示例，并用 GCST90018706 更新 PLINK 2 评分。
- **2026-12-21** 添加该分析共用的数据参考页链接。
