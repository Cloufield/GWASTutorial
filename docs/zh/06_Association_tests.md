---
module_id: 06_Association_tests
type: hands_on
title: 用 PLINK 进行关联检验
prerequisites: [04_Data_QC, 05_PCA, 01_Dataset]
produces: [1kgeas.B1.glm.firth]
primary_script: run_association_test.sh
tools: [plink2]
concepts:
  - genome-wide association study
  - logistic regression
  - genomic control
---

# 关联检验 {#association-test}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../06_Association_tests/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 概述 {#overview}

<img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/1e4ab229-6f5a-44a0-9850-81244944b969">

---


## 遗传模型 {#genetic-models}

检验表型与基因型的关联时，需要根据遗传模型对基因型分组。

基本的遗传模型有三种。

- 加性模型（additive，ADD）
- 显性模型（dominant，DOM）
- 隐性模型（recessive，REC）

!!! info "三种遗传模型"
    假设某双等位 SNP 的参考等位基因为 A，替代等位基因为 G。

    此 SNP 有 AA、AG 和 GG 三种可能的基因型。

    下表列出各模型在线性回归或逻辑回归关联检验中对不同基因型的编码。

    |遗传模型|AA|AG|GG|
    |-|-|-|-|
    |加性模型|0|1|2|
    |显性模型|0|1|1|
    |隐性模型|0|0|1|

!!! info "列联表和非参数检验"
    一种简单方法是用 2×2 或 2×3 列联表检验关联。显性和隐性模型可对 2×2 表做卡方检验，加性模型可对 2×3 表做 Cochran-Armitage 趋势检验。但这些非参数检验不能校正性别、年龄等其他协变量造成的偏倚。

    <img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/f2b0f941-9405-4ebe-8e89-aef608eb9bb1">

---


## 关联检验基础 {#association-testing-basics}

数量性状可以用简单的线性回归（linear regression）模型检验关联。

$$ 
y = G\beta_G + X\beta_X + e
$$

- $G$ 是基因型矩阵。
- $\beta_G$ 是变异的效应量。
- $X$ 和 $\beta_X$ 分别表示协变量及其效应。
- $e$ 是误差项。

!!! info "如何解释线性回归"
    <img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/d5092f82-c5b5-4f08-873e-c2942955e634">


二分类性状可写作 $Y_i \mid G_i,X_i \sim \mathrm{Bernoulli}(p_i)$，其中

$$
\log\frac{p_i}{1-p_i}=\alpha+G_i\beta_G+X_i^\top\beta_X.
$$

条件方差为 $p_i(1-p_i)$。计数等位基因每增加一个，条件优势（odds）变为原来的 $\exp(\beta_G)$ 倍。

!!! info "线性回归与逻辑回归"
    <img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/1b902ad6-db06-44f7-9215-43b13a1a4fea">

---


## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **数据：PLINK 二进制基因型**（`sample_data.clean`），来自 [04_Data_QC](04_Data_QC.md)。
    - **数据：表型**（`01_Dataset/1kgeas_binary.txt`），包括 `FID`、`IID` 和性状列 `B1`，见 [01_Dataset](01_Dataset.md)。
    - **数据：协变量**（`05_PCA/plink_results_projected.sscore`），来自 [05_PCA](05_PCA.md) 的投影主成分。
    - **软件：PLINK 2**（`plink2`），用于 `--glm` 关联检验，安装见 [04_Data_QC 的准备步骤](04_Data_QC.md#preparation)。

!!! example "表型和协变量文件"

    模拟二分类性状的表型文件。B1 是表型名称，1 表示对照，2 表示病例。

    ```txt title="1kgeas_binary.txt"
    FID IID B1
    HG00403 HG00403 1
    HG00404 HG00404 2
    HG00406 HG00406 1
    HG00407 HG00407 1
    HG00409 HG00409 2
    HG00410 HG00410 2
    HG00419 HG00419 1
    HG00421 HG00421 1
    HG00422 HG00422 1
    ```
    投影得分（历史输出节选）。按列名选取 PC1_AVG 到 PC5_AVG。

    ```txt title="plink_results_projected.sscore"
    #FID    IID     ALLELE_CT       NAMED_ALLELE_DOSAGE_SUM PC1_AVG PC2_AVG PC3_AVG PC4_AVG PC5_AVG PC6_AVG PC7_AVG PC8_AVG PC9_AVG  PC10_AVG
    HG00403 HG00403 390256  390256  0.00290265      -0.0248649      -0.0100407      0.00957595      0.00694056      0.00222996      0.00823028      0.00116497      -0.00334937     0.00434627
    HG00404 HG00404 390696  390696  -0.000141221    -0.027965       -0.025389       -0.00582553     -0.00274711     -0.00657958     0.0113769       -0.00778919     -0.0159685      0.0180678
    HG00406 HG00406 388524  388524  0.00707397      -0.0315445      0.00437013      -0.00126195     -0.0114938      0.00538932      -0.00619657     -0.00454686     0.000969112     -0.00217617
    HG00407 HG00407 388808  388808  0.00683977      -0.025073       0.00652723      0.00679731      -0.0116001      0.0102403       0.0139674       -0.00621948     -0.013797       0.00827744
    HG00409 HG00409 391646  391646  0.000398695     -0.0290334      0.0189352       -0.00135996     0.0290464       -0.00941851     -0.0171911      0.01293 -0.0252628      0.0230819
    HG00410 HG00410 391600  391600  0.00277094      -0.0280021      0.0209991       -0.00799089     0.0318043       0.00283456      -0.0315157      0.000978664     -0.0133768      0.0356721
    HG00419 HG00419 387118  387118  0.00684154      -0.0326244      -0.00237159     0.0167284       -0.0119684      0.00795149      -0.0144241      -0.00716183     -0.0115059      0.0038652
    HG00421 HG00421 387720  387720  0.00157095      -0.0338115      0.00690542      0.0121058       0.00111448      -0.00531714     -0.00175494     0.00118513      -0.00391494     0.00414682
    HG00422 HG00422 387466  387466  0.00439167      -0.0332386      -0.000741482    0.0124843       -0.00362885     0.00342491      -0.0073205      -0.00939123     0.010718        0.00360906
    ```

---

## 示例脚本 {#sample-script}

[PCA](05_PCA.md#sample-script) 完成后，从仓库根目录运行完整脚本。若手动操作，先进入 `06_Association_tests`。

!!! example "运行完整流程"
    ```bash
    bash 06_Association_tests/run_association_test.sh
    ```

先检查报告中的 `ERRCODE` 计数，再按[可视化教程](Visualization.md#preparation) 打开 `06_Association_tests/1kgeas.B1.glm.firth`。

!!! example "在 06_Association_tests 中手动操作"
    ```bash
    REPO_ROOT="$(cd .. && pwd)"
    genotypeFile="${REPO_ROOT}/04_Data_QC/sample_data.clean"
    phenotypeFile="${REPO_ROOT}/01_Dataset/1kgeas_binary.txt"
    covariateFile="${REPO_ROOT}/05_PCA/plink_results_projected.sscore"
    covariateNames=PC1_AVG,PC2_AVG,PC3_AVG,PC4_AVG,PC5_AVG
    printf "Covariates: %s\n" "$covariateNames"
    colName="B1"
    threadnum=2

    # Step: glm_binary
    plink2 \
        --bfile "${genotypeFile}" \
        --pheno "${phenotypeFile}" \
        --pheno-name "${colName}" \
        --maf 0.01 \
        --covar "${covariateFile}" \
        --covar-name "${covariateNames}" \
        --keep "${REPO_ROOT}/05_PCA/plink_results.king.cutoff.in.id" \
        --glm hide-covar firth cols=+a1freq \
        --threads "${threadnum}" \
        --out 1kgeas

    # Count every outcome, including errors. Do not treat missing P as a null result.
    awk 'NR==1 {for(i=1;i<=NF;i++) if($i=="ERRCODE") k=i; if(!k) exit 1; next}
         {count[$k]++} END {for(e in count) print e, count[e]}' 1kgeas.B1.glm.firth
    ```

---

## 使用 PLINK 做关联检验 {#association-tests-using-plink}

详见 https://www.cog-genomics.org/plink/2.0/assoc

使用千人基因组计划（1KG）的东亚样本，针对模拟二分类性状，在加性模型下进行带 Firth 校正的逻辑回归。

!!! note "无亲缘关系的个体"
    `--keep` 再次应用 KING 筛选名单。请核对日志中保留的 ID 和表型计数。亲缘系数阈值限制了近亲关系，但不能保证样本相互独立。

!!! note "Firth 校正"
    拟合逻辑回归时，在对数似然函数中加入惩罚项可减小偏倚。

    惩罚对数似然函数如下。

    $$
    L^*(\beta) = L(\beta) + \frac{1}{2} \log |I(\beta)|
    $$

    其中 $L(\beta)$ 是标准对数似然函数，$I(\beta)$ 是 Fisher 信息矩阵。

    文献：Firth, David. "Bias reduction of maximum likelihood estimates." Biometrika 80.1 (1993): 27-38.

!!! note "数量性状"
    对数量性状做线性回归，无需添加 `firth`，因为 Firth 校正在此不适用。


!!! warning "解读关联区域前先检查拟合失败情况"
    以下 2023 年日志、结果行和图表来自存档运行。第 12 章存档的 1,128,732 次检验中，220,793 次未收敛（19.56%），包括模拟因果变异 `2:55620927:G:A`。缺失结果不能支持无关联结论。请汇总 `ERRCODE` 和 `OBS_CT`，检查稀疏单元格、分离问题、协变量尺度与精度，再用完整精度比较拟合结果。应报告绘图与下游分析纳入了哪些检验。

    更新后的脚本按列名选择主成分，再次应用样本名单，并采用标准 Firth 拟合。请检查 PLINK 版本和输出表头，将其结果视为新一次分析。

    使用 PLINK 2.0.0-b.1.4 M1 重新运行时，498 人有有效表型。全部 1,128,732 个受检标记的 ERRCODE 均为 `.`，62 个达到全基因组显著性阈值。5 个模拟标记中检验了 4 个，包括先前拟合失败的 2 号染色体变异。标记 `8:97094292:C:T` 的频率低于 1% 的阈值。以上统计的是变异数，并非独立关联区域数。版本、主成分和拟合选项同时变化，无法据此分辨单一原因。

!!! example "历史日志"
    ```txt title="1kgeas.log"
    PLINK v2.00a5.9LM AVX2 AMD (12 Dec 2023)       www.cog-genomics.org/plink/2.0/
    (C) 2005-2023 Shaun Purcell, Christopher Chang   GNU General Public License v3
    Logging to 1kgeas.log.
    Options in effect:
    --bfile ../04_Data_QC/sample_data.clean
    --covar ../05_PCA/plink_results_projected.sscore
    --covar-col-nums 6-10
    --glm hide-covar firth firth-residualize single-prec-cc
    --maf 0.01
    --out 1kgeas
    --pheno ../01_Dataset/1kgeas_binary.txt
    --pheno-name B1
    --threads 2

    Start time: Tue Dec 26 15:52:10 2023
    31934 MiB RAM detected, ~30479 available; reserving 15967 MiB for main
    workspace.
    Using up to 2 compute threads.
    500 samples (0 females, 0 males, 500 ambiguous; 500 founders) loaded from
    ../04_Data_QC/sample_data.clean.fam.
    1224104 variants loaded from ../04_Data_QC/sample_data.clean.bim.
    1 binary phenotype loaded (248 cases, 250 controls).
    5 covariates loaded from ../05_PCA/plink_results_projected.sscore.
    Calculating allele frequencies... done.
    95372 variants removed due to allele frequency threshold(s)
    (--maf/--max-maf/--mac/--max-mac).
    1128732 variants remaining after main filters.
    --glm Firth regression on phenotype 'B1': done.
    Results written to 1kgeas.B1.glm.firth .
    End time: Tue Dec 26 15:53:49 2023
    ```

查看输出的前几行。

!!! example "关联检验结果"
    ```txt title="1kgeas.B1.glm.firth"
        #CHROM  POS     ID      REF     ALT     PROVISIONAL_REF?        A1      OMITTED A1_FREQ TEST    OBS_CT  OR      LOG(OR)_SE  Z_STAT  P       ERRCODE
    1       15774   1:15774:G:A     G       A       Y       A       G       0.0282828       ADD     495     NA      NA NA       NA      FIRTH_CONVERGE_FAIL
    1       15777   1:15777:A:G     A       G       Y       G       A       0.0737374       ADD     495     NA      NA NA       NA      FIRTH_CONVERGE_FAIL
    1       57292   1:57292:C:T     C       T       Y       T       C       0.104675        ADD     492     NA      NA NA       NA      FIRTH_CONVERGE_FAIL
    1       77874   1:77874:G:A     G       A       Y       A       G       0.0191532       ADD     496     1.12228 0.46275     0.249299        0.80313 .
    1       87360   1:87360:C:T     C       T       Y       T       C       0.0231388       ADD     497     NA      NA NA       NA      FIRTH_CONVERGE_FAIL
    1       125271  1:125271:C:T    C       T       Y       C       T       0.0292339       ADD     496     1.53387 0.373358    1.1458  0.25188 .
    1       232449  1:232449:G:A    G       A       Y       A       G       0.185484        ADD     496     0.884097   0.168961 -0.729096       0.465943        .
    1       533113  1:533113:A:G    A       G       Y       G       A       0.129555        ADD     494     0.90593 0.196631    -0.50243        0.615365        .
    1       565697  1:565697:A:G    A       G       Y       G       A       0.334677        ADD     496     1.04653 0.15286     0.297509        0.766078        .
    ```

!!! info "其他常用于完善汇总统计量的选项"

    * --keep xxx/kiso2021/for_plink2/unrelated.sample.id　标准线性回归未考虑亲缘关系，建议使用前面剔除近亲后的样本。
    * --mach-r2-filter 0.7 2.0　仅保留通过 (MaCH)Rsq 过滤的变异。使用 pgen 文件时上限应设为 2。
    * --glm **cols=+a1freq,+machr2** firth-fallback **omit-ref**　`cols=` 指定汇总统计量的输出列，这里增加等位基因 1 频率与 (MaCH)Rsq。`firth-fallback` 对常见变异先尝试不带 Firth 校正的检验，有助于提速。`omit-ref` 强制 ALT==A1==效应等位基因，否则检验次要等位基因（上例 ALT 不一定等于 A1）。
    * --covar-variance-standardize　标准化数值尺度可能很大的协变量，如 AGE**AGE（年龄的平方）。
    * --covar-name AGE SEX PC1-PC20　直接指定列名，无需提供列号。



## 基因组控制 {#genomic-control}

基因组控制（genomic control，GC）是控制群体分层等混杂因素的基本方法。

用基因组控制因子（lambda GC）评估膨胀程度。将**观测卡方统计量的中位数**除以**自由度为 1 的卡方分布的中位数**（约 0.455）即可得到这一因子。

$$ 
\lambda_{GC} = {median(\chi^{2}_{observed}) \over median(\chi^{2}_1)} 
$$

接着可用基因组控制因子校正观测卡方统计量。

$$ 
\chi^{2}_{corrected} = {\chi^{2}_{observed} \over \lambda_{GC}} 
$$

这种膨胀评估假定大多数变异与性状无关联，因此除了尾部的尖峰，观测卡方分布应与预期一致。高度多基因的性状可能不满足此假设。

文献：Devlin, B., & Roeder, K. (1999). Genomic control for association studies. Biometrics, 55(4), 997-1004.

## 全基因组显著性阈值 {#genome-wide-significance-threshold}

在全基因组关联研究（GWAS）中，需要检验数百万个变异与性状的关联。这会产生多重检验问题，检验次数越多，至少出现一个假阳性的概率越大。

Bonferroni 法将名义显著性水平除以同一组内的检验次数，以控制族错误率（family-wise error rate，FWER）。即使检验间存在依赖关系，该方法仍然有效。

$$ 
\alpha_{adjusted} = \frac{\alpha}{n}
$$

其中 $n$ 是该组检验的总数。

!!! info "为什么用 5 × 10⁻⁸？"

    GWAS 广泛采用 **P < 5 × 10⁻⁸**（5e-8）作为全基因组显著性阈值，依据如下。

    1. **Bonferroni 校正**。将 α = 0.05 除以约 1,000,000 次独立检验。
       $$
       \alpha_{adjusted} = \frac{0.05}{1,000,000} = 5 \times 10^{-8}
       $$

    2. **独立检验**。现代 GWAS 可检验数百万个变异，但由于连锁不平衡（LD），这些检验并非相互独立。根据人类基因组中有效独立变异数估算，独立检验约为 100 万次。这一估算最初来自对 HapMap3 参考面板的分析，该面板刻画了不同人群中的 LD 模式。

    3. **历史惯例**。早期 GWAS 已确立这一阈值，后来成为领域标准。

!!! note "多重检验校正方法"

    Bonferroni 校正较保守且应用广泛，也可采用下列方法。

    - **错误发现率（false discovery rate，FDR）**。控制所有被拒绝的假设中假阳性比例的期望值，如 Benjamini-Hochberg 法。
    - **置换法**。通过置换表型估计经验显著性阈值。
    - **有效检验次数**。考虑 LD 结构，估计实际独立检验数，如对 LD 矩阵做谱分解。

    不过，**P < 5 × 10⁻⁸** 仍是 GWAS 判断全基因组显著性的常用金标准。

!!! warning "提示性显著"

    P 值介于 1 × 10⁻⁵ 和 5 × 10⁻⁸ 之间的变异有时称为提示性关联。值得在独立队列中验证，但未经进一步验证不可认定关联已经确立。

## 显著关联区域 {#significant-loci}

见[使用 GWASLab 可视化](Visualization.md)。

以下列出历史运行中检验成功且显著的部分信号（$P < 5 × 10^{-8}$）。这些选出的标记可能标记了未经检验的因果变异。
```
SNPID	CHR	POS	EA	NEA	EAF	SE	Z	P	OR	N	STATUS	REF	ALT
1:167562605:G:A	1	167562605	A	G	0.391481	0.159645	7.69462	1.419150e-14	3.415780	493	9999999	G	A
2:55513738:C:T	2	55513738	C	T	0.376008	0.153159	-7.96244	1.686760e-15	0.295373	496	9999999	C	T
7:134368632:T:G	7	134368632	G	T	0.138105	0.225526	6.89025	5.569440e-12	4.730010	496	9999999	T	G
20:42758834:T:C	20	42758834	T	C	0.227273	0.184323	-7.76902	7.909780e-15	0.238829	495	9999999	T	C
```

!!! warning
    这里只展示分析流程和数据格式。模拟条件不符合现实（效应量极大），结果本身没有实际解释意义。

!!! info "等位基因频率与效应量"
    <img width="700" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/d5133405-290c-4436-b61e-60f8a750f194">



## 可视化 {#visualization}

用曼哈顿图、QQ 图和区域图展示汇总统计量。

安装与代码见[使用 GWASLab 可视化](Visualization.md#preparation)。

![示例图](https://github.com/Cloufield/GWASTutorial/assets/40289485/40ad5aff-5ac5-4cd0-b9c2-077c0ce20e46)


### 曼哈顿图 {#manhattan-plot}

曼哈顿图（Manhattan plot）是展示 GWAS 汇总统计量的经典散点图。每个点表示一个变异的检验结果。横轴按基因组坐标排列变异，纵轴表示 GWAS 检验的 -log10(P 值)。

!!! note
    图形酷似纽约曼哈顿的天际线，因此得名。

!!! info "真实的曼哈顿图"
    <img width="686" alt="image" src="https://user-images.githubusercontent.com/40289485/209780549-54a24fdd-485b-4875-8f40-d6812eb644fe.png">
    这张照片是我在 2020 年新冠疫情大流行前拍的。那天阴云密布，雾气弥漫。飞鸟连成一条显著性阈值线，越过这条线的摩天大楼就像 GWAS 中的显著信号。看到这里，想必你已经明白曼哈顿图名字的由来了。

绘制曼哈顿图需要以下汇总统计信息。

- 染色体
- 碱基对位置
- P 值或 -log10(P)

!!! tips "绘制曼哈顿图的步骤"

    1. 按基因组坐标对变异排序。
    2. 将变异的基因组坐标映射到横轴。
    3. 将 P 值转换为 -log10(P)。
    4. 绘制散点图。

### 分位数图 {#quantile-quantile-plot}

分位数图（quantile-quantile plot，Q-Q 图）常用于比较观测分布与预期分布。图中每个点 (x,y) 的纵坐标是观测分布的某一分位数，横坐标为预期分布对应的分位数。

Q-Q 图可检查 P 值分布是否提示检验统计量明显膨胀，这往往提示群体分层或隐性亲缘关系。

绘制 Q-Q 图需要以下汇总统计信息。

- P 值或 -log10(P)

!!! tips "绘制 Q-Q 图的步骤"

    假设汇总统计量包含 `n` 个变异。

    1. 将 `n` 个 P 值转换为 -log10(P)。
    2. 将 -log10(P) 升序排列。
    3. 在 `(0,1)` 内等间距选取 `n` 个数。
    4. 将这 `n` 个数转换为 -log10(P)，再升序排列。
    5. 用汇总统计量排序后的 -log10(P) 为纵坐标，以生成并排序后的 -log10(P) 为横坐标，绘制散点图。

!!! note
    在零假设下，P 值的预期分布为 0 至 1 上的均匀分布。

    $$P_{expected} \sim U(0,1)$$

### 区域图 {#regional-plot}

曼哈顿图便于浏览汇总统计量的全貌。要细看某一基因组区域，需要分辨率更高的区域图（regional plot）。它相当于小范围的曼哈顿图，各点按与该区域先导变异之间的 LD r² 着色。

区域图尤其有助于解读信号及所在区域，包括 LD 结构、独立信号和基因。

以下为 2:55513738:C:T 所在区域的图。

见[使用 GWASLab 可视化](Visualization.md)。

![区域图](https://github.com/Cloufield/GWASTutorial/assets/40289485/2aacd0b4-4a4a-485b-97bd-8548679f19e0)


### GWAS-SSF {#gwas-ssf}

为方便共享，研究者于 2022 年提出 GWAS 汇总统计量标准格式（GWAS-SSF）。GWAS Catalog 现已采用此标准。

GWAS-SSF 包含两部分。

1. 以制表符分隔、字段定义明确的数据文件（见下图）。
2. 描述研究的配套元数据文件，包括样本祖源、分型方法、md5sum 等。

!!! example "GWAS-SSF 数据文件示意图"
    <img width="800" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/9c6526ec-0742-426a-83e5-8134e37078c2">

!!! quote "GWAS-SSF"
    Hayhurst, J., Buniello, A., Harris, L., Mosaku, A., Chang, C., Gignoux, C. R., ... & Barroso, I. (2022). A community driven GWAS summary statistics standard. bioRxiv, 2022-07.

详情见以下资料。

- [https://github.com/EBISPOT/gwas-summary-statistics-standard](https://github.com/EBISPOT/gwas-summary-statistics-standard)
- [https://www.ebi.ac.uk/gwas/docs/summary-statistics-format](https://www.ebi.ac.uk/gwas/docs/summary-statistics-format)

## 关键术语 {#key-terms}

遗传模型、加性模型、显性模型、隐性模型、线性回归、逻辑回归、协变量、主成分、PLINK 2、Firth 校正、无亲缘关系样本、亲缘关系、MAF、基因组控制、lambda GC、全基因组显著性、Bonferroni 校正、族错误率（FWER）、错误发现率（FDR）、多重检验、曼哈顿图、分位数图、区域图、GWAS 汇总统计量、GWAS-SSF、连锁不平衡（LD）、比值比、效应等位基因

---

## 参考文献 {#references}

- (**PLINK / PLINK 2**) Chang, C. C., Chow, C. C., Tellier, L. C., Vattikuti, S., Purcell, S. M., & Lee, J. J. (2015). Second-generation PLINK: rising to the challenge of larger and richer datasets. *GigaScience*, 4, s13742-015-0047-8. https://doi.org/10.1186/s13742-015-0047-8 — 软件和关联检验选项 https://www.cog-genomics.org/plink/2.0/
- (**Cochran–Armitage 趋势检验**) Armitage, P. (1955). Tests for linear trends in proportions and frequencies. *Biometrics*, 11(3), 375–386. https://doi.org/10.2307/3001775
- (**Firth 逻辑回归**) Firth, D. (1993). Bias reduction of maximum likelihood estimates. *Biometrika*, 80(1), 27–38. https://doi.org/10.1093/biomet/80.1.27
- (**基因组控制**) Devlin, B., & Roeder, K. (1999). Genomic control for association studies. *Biometrics*, 55(4), 997–1004. https://doi.org/10.1111/j.0006-341X.1999.00997.x
- (**多重检验负担与有效检验次数**) Pe'er, I., Yelensky, R., Altshuler, D., & Daly, M. J. (2008). Estimation of the multiple testing burden for genomewide association studies of nearly all common variants. *Genetic Epidemiology*, 32(4), 381–385. https://doi.org/10.1002/gepi.20303
- (**错误发现率**) Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B (Methodological)*, 57(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
- (**GWAS-SSF**) Hayhurst, J. D., Buniello, A., Harris, L. W., Mosaku, A., Chang, C., Gignoux, C. R., … Barroso, I. (2022). A community driven GWAS summary statistics standard. *bioRxiv*. https://doi.org/10.1101/2022.07.15.500230 — 格式规范 https://github.com/EBISPOT/gwas-summary-statistics-standard

## 更正 {#correction}

- **2026-12-21 · A06** 将关联分析限定在 KING 保留名单内，单独说明投影。
- **2026-12-21 · A07** 明确伯努利抽样和条件对数优势。
- **2026-12-21 · A08** 根据表头名称选取 PC1 至 PC5。
- **2026-12-21 · A09** 统计拟合失败次数，区分存档与新分析。
- **2026-12-21 · B02** 修复源文件和站点的跨章导航。
- **2026-12-21 · B02** 仓库使用章节目录，导出站点使用页面链接。
- **2026-12-21** 保持从仓库根目录调用脚本，并将输出链接到绘图说明。
