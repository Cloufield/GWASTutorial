---
module_id: 05_PCA
type: hands_on
title: 样本主成分分析
prerequisites: [04_Data_QC]
produces:
  - plink_results.eigenvec
  - plink_results.eigenvec.allele
  - plink_results_projected.sscore
primary_script: run_pca.sh
tools: [plink, plink2]
concepts:
  - principal component analysis
  - genetic relationship matrix
  - population stratification
  - linkage disequilibrium
---

# 主成分分析（PCA） {#principal-component-analysis-pca}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../05_PCA/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


主成分分析（principal component analysis，PCA）寻找**方差最大的相互正交的方向**，将数据投影到维数不超过原空间的新子空间中。

!!! info "PCA 步骤"
    <img width="600" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/ee6bccfd-cf65-4126-88b1-047fc835b69b">

!!! example "PCA 简图"

    原始数据（与下方交互图相同）
    ```python
    import numpy as np
    np.random.seed(7)
    mean = [0, 0]
    cov = [[6.5, -3.8], [-3.8, 3.5]]
    pts = np.random.multivariate_normal(mean, cov, size=550)
    ```

    红箭头为第一主成分轴（PC1），蓝箭头为第二主成分轴（PC2）。两轴相互垂直。

    交互图可平移、缩放。在 `05_PCA` 目录运行 `python3 plot_pca_interactive.py` 即可重新绘图。

    <iframe src="../assets/plots/05_pca/pca_illustration.html" width="100%" height="500" style="border:0;" title="主成分示意图（PC1 和 PC2）"></iframe>

!!! info "如何解释主成分"
    **第一主成分**是原始 p 个变量的线性组合，在所有单位长度的投影方向中，它**解释的方差最多**。这里假定这些变量服从联合正态分布。去掉第一主成分的影响后，第二主成分解释的剩余方差最多。可一直重复到第 p 步，解释所有方差。

---


**本页目录**

[TOC]

---


## 基因型 PCA {#genotype-pca}

关联检验常将基因型主成分作为协变量，以校正群体分层（population stratification）。
此处通常使用 SNP 芯片的基因型矩阵。PCA 使用的协方差矩阵称为**遗传关系矩阵（genetic relationship matrix，GRM）**。
先用连锁不平衡（LD）剪枝后保留的常见 SNP 估计 GRM，再对该矩阵做 PCA，得到**特征向量**和**特征值**。
最后，利用前 $k$ 个最大特征值对应的特征向量将原始基因型投影到新的低维特征子空间，实现降维。

!!! info "遗传关系矩阵（GRM）"
    <img width="600" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/767d940c-0ade-47b9-b53e-8e55cc3e0591">

    文献：Yang, J., Lee, S. H., Goddard, M. E., & Visscher, P. M. (2011). GCTA: a tool for genome-wide complex trait analysis. The American Journal of Human Genetics, 88(1), 76-82.

PCA 既能揭示祖源结构，也可能反映批次效应、亲缘关系或数据错误。先调查离群点，再决定是否纳入。应预先界定目标人群和排除标准，报告样本数，并选取合适的协变量比较分层分析与联合分析模型。还需检查残余混杂和样本代表性。

关于 PCA 在遗传数据中的应用，请阅读以下论文。
Price, A., Patterson, N., Plenge, R. et al. Principal components analysis corrects for stratification in genome-wide association studies. Nat Genet 38, 904–909 (2006). https://doi.org/10.1038/ng1847 https://www.nature.com/articles/ng1847

在关联分析前，先学习如何运行 PCA。

!!! info "基因型 PCA 流程"
    <img width="600" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/6a5880c7-10bd-4fac-a364-12ab14171f72">

---



## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **数据：PLINK 二进制基因型**（`sample_data.clean`）。使用 [04_Data_QC](04_Data_QC.md) 质控后的数据，基因组版本须与高 LD 区域列表一致（下文为 **hg19/GRCh37**）。
    - **参考资料：高 LD 区域和人类白细胞抗原（HLA）区域**（`high-ld-hg19.txt`）。本目录含 BED 风格的列表，见[下载高 LD 或 HLA 区域文件](#download-bed-like-files-for-high-ld-or-hla-regions)。
    - **软件：PLINK 1.9**（`plink`），用 `--make-set` 和 `--write-set` 构建高 LD 或 HLA 区域内的 SNP 集合。
    - **软件：PLINK 2**（`plink2`），用于 LD 剪枝、KING 亲缘筛选、PCA 和投影，见[示例脚本](#sample-script)。

    按 [04_Data_QC 的准备步骤](04_Data_QC.md#preparation) 安装 PLINK 并获取教程数据。

---

### 排除高 LD 或 HLA 区域中的 SNP {#exclude-snps-in-high-ld-or-hla-regions}
做 PCA 前，先从基因型数据中排除高 LD 或 HLA 区域中的 SNP。

!!! quote "为什么要排除高 LD 或 HLA 区域"
    - Price, A. L., Weale, M. E., Patterson, N., Myers, S. R., Need, A. C., Shianna, K. V., Ge, D., Rotter, J. I., Torres, E., Taylor, K. D., Goldstein, D. B., & Reich, D. (2008). Long-range LD can confound genome scans in admixed populations. American journal of human genetics, 83(1), 132–139. https://doi.org/10.1016/j.ajhg.2008.06.005

---

### 下载高 LD 或 HLA 区域的类 BED 文件 {#download-bed-like-files-for-high-ld-or-hla-regions}

`05_PCA/high-ld-hg19.txt` 已包含下列 GRCh37 区域。[完整脚本](#sample-script) 直接读取此文件。

!!! quote "高 LD 区域来源"
    [https://genome.sph.umich.edu/wiki/Regions_of_high_linkage_disequilibrium_(LD)](https://genome.sph.umich.edu/wiki/Regions_of_high_linkage_disequilibrium_(LD))


!!! info "hg19 的高 LD 区域"
    ```txt title="high-ld-hg19.txt"
    1	48000000	52000000	highld
    2	86000000	100500000	highld
    2	134500000	138000000	highld
    2	183000000	190000000	highld
    3	47500000	50000000	highld
    3	83500000	87000000	highld
    3	89000000	97500000	highld
    5	44500000	50500000	highld
    5	98000000	100500000	highld
    5	129000000	132000000	highld
    5	135500000	138500000	highld
    6	25000000	35000000	highld
    6	57000000	64000000	highld
    6	140000000	142500000	highld
    7	55000000	66000000	highld
    8	7000000	13000000	highld
    8	43000000	50000000	highld
    8	112000000	115000000	highld
    10	37000000	43000000	highld
    11	46000000	57000000	highld
    11	87500000	90500000	highld
    12	33000000	40000000	highld
    12	109500000	112000000	highld
    20	32000000	34500000	highld
    ```

---


### 列出高 LD 或 HLA 区域中的 SNP {#create-a-list-of-snps-in-high-ld-or-hla-regions}

若手动操作，在仓库根目录运行一次 `cd 05_PCA`。用质控后的二进制面板构建 `hild.set`，后续命令都在此目录运行。

!!! example "提取随附高 LD 区域中的 SNP"

    ```
    plinkFile="../04_Data_QC/sample_data.clean"
    
    plink \
    	--bfile ${plinkFile} \
    	--make-set high-ld-hg19.txt \
    	--write-set \
    	--out hild
    ```

    这些区域中的全部 SNP 都将提取到 hild.set。

    ```
    $head hild.set
    highld
    1:48000156:C:G
    1:48002096:C:G
    1:48003081:T:C
    1:48004776:C:T
    1:48006500:A:G
    1:48006546:C:T
    1:48008102:T:G
    1:48009994:C:T
    1:48009997:C:A
    ```

下游分析可用 `--exclude hild.set` 排除这些 SNP。

---------

---

## PCA 步骤 {#pca-steps}

!!! info "典型的基因组 PCA 步骤"

    1. 进行 LD 剪枝 (https://www.cog-genomics.org/plink/2.0/ld#indep)
    2. 计算主成分前排除亲属（通常排除二级以内亲属） (https://www.cog-genomics.org/plink/2.0/distance#king_cutoff)
    3. 用无亲缘关系的样本和 LD 剪枝后保留的 SNP 做 PCA (https://www.cog-genomics.org/plink/2.0/strat#pca)
    4. 投影到所有样本 (https://www.cog-genomics.org/plink/2.0/score#pca_project)

!!! info "LD 剪枝和 PCA 的 MAF 过滤"
    为使估计更稳健，LD 剪枝和 PCA 通常只用次要等位基因频率（MAF）> 0.01 或 MAF>0.05 的变异（`--maf 0.01` 或 `--maf 0.05`）。

---------

---

## 示例脚本 {#sample-script}

[质控](04_Data_QC.md#sample-script) 后，从仓库根目录运行完整流程。如果当前在 `05_PCA`，先用 `cd ..` 返回根目录。

!!! example "运行完整流程"
    ```bash
    bash 05_PCA/run_pca.sh
    ```

仅需提取高 LD 区域 SNP 时可用 [extract_highld.sh](https://github.com/cloufield/GWASTutorial/blob/main/05_PCA/extract_highld.sh)。

!!! example "在 05_PCA 目录创建 hild.set 后手动运行的替代方案"
    ```bash
    plinkFile="../04_Data_QC/sample_data.clean"
    outPrefix="plink_results"
    threadnum=2
    hildset="hild.set" 
    
    # LD-pruning, excluding high-LD and HLA regions
    plink2 \
            --bfile ${plinkFile} \
            --maf 0.01 \
    	    --threads ${threadnum} \
    	    --exclude ${hildset} \
    	    --indep-pairwise 500 50 0.2 \
            --out ${outPrefix}
    
    # Remove related samples using king-cutoff
    plink2 \
            --bfile ${plinkFile} \
    	    --extract ${outPrefix}.prune.in \
            --king-cutoff 0.0884 \
    	    --threads ${threadnum} \
            --out ${outPrefix}
    
    # PCA after pruning and removing related samples
    plink2 \
            --bfile ${plinkFile} \
            --keep ${outPrefix}.king.cutoff.in.id \
    	    --extract ${outPrefix}.prune.in \
            --maf 0.05 \
            --freq counts \
    	    --threads ${threadnum} \
            --seed 12345 \
            --pca approx allele-wts 10 \
            --out ${outPrefix}
    
    # Projection (related and unrelated samples)
    plink2 \
            --bfile ${plinkFile} \
    	    --threads ${threadnum} \
            --read-freq ${outPrefix}.acount \
    	    --score ${outPrefix}.eigenvec.allele 2 6 header-read no-mean-imputation variance-standardize \
            --score-col-nums 7-16 \
            --out ${outPrefix}_projected
    ```
对于此小型面板，在 KING 筛选后使用 MAF ≥ 0.05 的变异拟合主成分。下方旧版输出使用了不同的标记集合。计算得分前请检查 `.eigenvec.allele` 的表头（本例中 ID、计数等位基因和 PC1–PC10 分别为第 2、6、7–16 列）。投影为所有人估计得分。关联分析时要再次用 `plink_results.king.cutoff.in.id` 限定样本。
为便于重复运行，`run_pca.sh` 设置了 `--seed 12345`，并使用两个线程。请将 PLINK 版本、日志、投影所得主成分与关联分析结果一同保存。不同编译版本的结果可能略有差异。

!!! info "`--pca` 与 `--pca approx`"
    第 3 步的 `approx` 选项只建议用于超过 5000 个样本的分析。示例数据虽仅约 500 个样本，但考虑到实际分析的样本量通常更大，示例代码仍演示该选项。

第 3 步中，`allele-wts 10` 要求额外输出每个等位基因占一行的 `.eigenvec.allele` 文件，用等位基因权重代替样本权重表示前 `10 PCs`。

得到的 `plink_results.eigenvec.allele` 文件将与等位基因计数文件 `plink_results.acount` 一起用于对所有样本进行投影。

投影时，`score ${outPrefix}.eigenvec.allele 2 6` 指定 `ID`（第 2 列）和 `A1`（第 6 列），`score-col-nums 7-16` 指定投影前 10 个主成分。详细用法见 https://www.cog-genomics.org/plink/2.0/score#pca_project

!!! warning "请核对 `.eigenvec.allele` 文件的内容"
    新版 PLINK 2 的输出格式略有变化。
    `A1` 在第 6 列，`score-col-nums` 应为 `7-16`。
    请根据实际文件调整脚本列号。

!!! example "等位基因权重和计数文件"
    ```txt title="plink_results.eigenvec.allele"
    #CHROM  ID      REF     ALT     PROVISIONAL_REF?        A1      PC1     PC2     PC3     PC4     PC5     PC6     PC7     PC8     PC9     PC10
    1       1:15774:G:A     G       A       Y       G       0.57834 -1.03002        0.744557        -0.161887       0.389223    -0.0514592      0.133195        -0.0336162      -0.846376       0.0542876
    1       1:15774:G:A     G       A       Y       A       -0.57834        1.03002 -0.744557       0.161887        -0.389223   0.0514592       -0.133195       0.0336162       0.846376        -0.0542876
    1       1:15777:A:G     A       G       Y       A       -0.585215       0.401872        -0.393071       -1.79583   0.89579  -0.700882       -0.103729       -0.694495       -0.007313       0.513223
    1       1:15777:A:G     A       G       Y       G       0.585215        -0.401872       0.393071        1.79583 -0.89579    0.700882        0.103729        0.694495        0.007313        -0.513223
    1       1:57292:C:T     C       T       Y       C       -0.123768       0.912046        -0.353606       -0.220148  -0.893017        -0.374505       -0.141002       -0.249335       0.625097        0.206104
    1       1:57292:C:T     C       T       Y       T       0.123768        -0.912046       0.353606        0.220148   0.893017 0.374505        0.141002        0.249335        -0.625097       -0.206104
    1       1:77874:G:A     G       A       Y       G       1.49202 -1.12567        1.19915 0.0755314       0.401134   -0.015842        0.0452086       0.273072        -0.00716098     0.237545
    1       1:77874:G:A     G       A       Y       A       -1.49202        1.12567 -1.19915        -0.0755314      -0.401134   0.015842        -0.0452086      -0.273072       0.00716098      -0.237545
    1       1:87360:C:T     C       T       Y       C       -0.191803       0.600666        -0.513208       -0.0765155 -0.656552        0.0930399       -0.0238774      -0.330449       -0.192037       -0.727729
    ```

    ```txt title="plink_results.acount"
    #CHROM  ID      REF     ALT     PROVISIONAL_REF?        ALT_CTS OBS_CT
    1       1:15774:G:A     G       A       Y       28      994
    1       1:15777:A:G     A       G       Y       73      994
    1       1:57292:C:T     C       T       Y       104     988
    1       1:77874:G:A     G       A       Y       19      994
    1       1:87360:C:T     C       T       Y       23      998
    1       1:125271:C:T    C       T       Y       967     996
    1       1:232449:G:A    G       A       Y       185     996
    1       1:533113:A:G    A       G       Y       129     992
    1       1:565697:A:G    A       G       Y       334     996
    ```

最终可获得所有样本的 PCA 结果。

!!! example "所有样本的 PCA 结果"
    ```txt title="plink_results_projected.sscore"
    #FID    IID     ALLELE_CT       NAMED_ALLELE_DOSAGE_SUM PC1_AVG PC2_AVG PC3_AVG PC4_AVG PC5_AVG PC6_AVG PC7_AVG PC8_AVG     PC9_AVG PC10_AVG
    HG00403 HG00403 390256  390256  0.00290265      -0.0248649      0.0100408       0.00957591      0.00694349      -0.00222251 0.0082228       -0.00114937     0.00335249      0.00437471
    HG00404 HG00404 390696  390696  -0.000141221    -0.027965       0.025389        -0.00582538     -0.00274707     0.00658501  0.0113803       0.0077766       0.0159976       0.0178927
    HG00406 HG00406 388524  388524  0.00707397      -0.0315445      -0.00437011     -0.0012621      -0.0114932      -0.00539483 -0.00620153     0.00452379      -0.000870627    -0.00227979
    HG00407 HG00407 388808  388808  0.00683977      -0.025073       -0.00652723     0.00679729      -0.0116 -0.0102328 0.0139572        0.00618677      0.0138063       0.00825269
    HG00409 HG00409 391646  391646  0.000398695     -0.0290334      -0.0189352      -0.00135977     0.0290436       0.00942829  -0.0171194      -0.0129637      0.0253596       0.022907
    HG00410 HG00410 391600  391600  0.00277094      -0.0280021      -0.0209991      -0.00799085     0.0318038       -0.00284209 -0.031517       -0.0010026      0.0132541       0.0357565
    HG00419 HG00419 387118  387118  0.00684154      -0.0326244      0.00237159      0.0167284       -0.0119737      -0.0079637  -0.0144339      0.00712756      0.0114292       0.00404426
    HG00421 HG00421 387720  387720  0.00157095      -0.0338115      -0.00690541     0.0121058       0.00111378      0.00530794  -0.0017545      -0.00121793     0.00393407      0.00414204
    HG00422 HG00422 387466  387466  0.00439167      -0.0332386      0.000741526     0.0124843       -0.00362248     -0.00343393 -0.00735112     0.00944759      -0.0107516      0.00376537
    ```

---

## 输出及核对 {#outputs-and-checks}

运行 `run_pca.sh` 后应至少得到以下文件。

- `hild.set` 为高 LD 或 HLA 区域中的 SNP（剪枝前排除）。
- `plink_results.prune.in` 为 LD 剪枝后保留的 SNP 列表。
- `plink_results.king.cutoff.in.id` 为拟合 PCA 使用的无亲缘关系个体。
- `plink_results.eigenvec`, `plink_results.eigenvec.allele`, `plink_results.acount`
- `plink_results_projected.sscore` 为**所有**样本投影得到的主成分（供 [06_Association_tests](06_Association_tests.md) 使用）。

首次进行 GWAS 时，下一步是[关联检验](06_Association_tests.md#sample-script)。本练习直接使用质控后的面板，可以跳过单倍型定相和基因型填充。

---

## 绘制主成分图 {#plotting-the-pcs}
现在可用 R 或 Python 绘制主成分散点图。

Python 绘图示例
[plot_PCA.ipynb](https://github.com/Cloufield/GWASTutorial/blob/main/05_PCA/plot_PCA.ipynb)

!!! example "1KG 东亚人群 PC1 和 PC2 散点图"

    交互图支持平移、缩放和悬停查看样本 ID。与 [plot_PCA.ipynb](https://github.com/Cloufield/GWASTutorial/blob/main/05_PCA/plot_PCA.ipynb) 相同，取 `plink_results_projected.sscore` 中的投影得分 **`PC1_AVG`** 和 **`PC2_AVG`**，与 `01_Dataset/integrated_call_samples_v3.20130502.ALL.panel` 合并，只保留 **EAS**，按 **`pop`** 着色。在 `05_PCA` 目录运行 `python3 plot_pca_interactive.py` 即可重新绘图。

    <iframe src="../assets/plots/05_pca/pc1_pc2_eas.html" width="100%" height="580" style="border:0;" title="千人基因组计划东亚样本的 PC1 和 PC2"></iframe>

    注意，这里只用了全部可用变异中的一小部分，图中只能粗略展示东亚人群结构。

环境要求

- python>3
- numpy,pandas,seaborn,matplotlib
- plotly（用于重新生成上述交互图）

---


## PCA-UMAP {#pca-umap}
（可选）

!!! info "什么是 UMAP？"
    **统一流形逼近与投影（Uniform Manifold Approximation and Projection，UMAP）**是一种非线性降维技术，力求保留高维数据的局部与整体结构。PCA 采用线性投影，而 UMAP 可捕捉非线性关系，尤其适合展示复杂的数据结构。

还可对主成分应用 UMAP，进一步识别局部结构（PCA-UMAP）。

详见以下资料。

- https://umap-learn.readthedocs.io/en/latest/index.html

!!! example "群体遗传学中应用 PCA 和 PCA-UMAP 的例子"
    Sakaue, S., Hirata, J., Kanai, M., Suzuki, K., Akiyama, M., Lai Too, C., ... & Okada, Y. (2020). Dimensionality reduction reveals fine-scale structure in the Japanese population with consequences for polygenic risk prediction. Nature communications, 11(1), 1-11.

---


## 关键术语 {#key-terms}

主成分分析（PCA）、主成分、遗传关系矩阵（GRM）、特征向量、特征值、降维、群体分层、祖源、连锁不平衡（LD）、LD 剪枝、高 LD 区域、HLA、KING 阈值、亲缘关系、PCA 投影、等位基因权重、MAF、UMAP

## 参考文献 {#references}

- (**PCA**) Price, A., Patterson, N., Plenge, R. et al. Principal components analysis corrects for stratification in genome-wide association studies. Nat Genet 38, 904–909 (2006). https://doi.org/10.1038/ng1847 https://www.nature.com/articles/ng1847
- (**为何排除高 LD 区域**) Price, A. L., Weale, M. E., Patterson, N., Myers, S. R., Need, A. C., Shianna, K. V., Ge, D., Rotter, J. I., Torres, E., Taylor, K. D., Goldstein, D. B., & Reich, D. (2008). Long-range LD can confound genome scans in admixed populations. American journal of human genetics, 83(1), 132–139. https://doi.org/10.1016/j.ajhg.2008.06.005
- (**UMAP**) McInnes, L., Healy, J., & Melville, J. (2018). Umap: Uniform manifold approximation and projection for dimension reduction. arXiv preprint arXiv:1802.03426.
- (**群体遗传学中的 UMAP**) Diaz-Papkovich, A., Anderson-Trocmé, L. & Gravel, S. A review of UMAP in population genetics. J Hum Genet 66, 85–91 (2021). https://doi.org/10.1038/s10038-020-00851-4 https://www.nature.com/articles/s10038-020-00851-4
- (**king-cutoff**) Manichaikul, A., Mychaleckyj, J. C., Rich, S. S., Daly, K., Sale, M., & Chen, W. M. (2010). Robust relationship inference in genome-wide association studies. Bioinformatics, 26(22), 2867-2873.

## 更正 {#correction}

- **2026-12-21 · A06** 将关联分析限定在 KING 保留名单内，单独说明投影。
- **2026-12-21 · A40** 根据研究设计确定祖源排除标准。
- **2026-12-21 · B02** 修复源文件和站点的跨章导航。
- **2026-12-21 · A39, A09** 区分 LD 剪枝与独立性，记录近似 PCA 的随机种子。
- **2026-12-21 · B02** 仓库使用章节目录，导出站点使用页面链接。
- **2026-12-21** 调整间距以正确显示 Markdown 列表。
- **2026-12-21** 在导出的站点中链接仓库中的辅助脚本。
- **2026-12-21** 统一 PCA 路径，明确首次关联检验所需步骤。
