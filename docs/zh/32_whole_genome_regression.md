

# 全基因组回归：REGENIE {#whole-genome-regression-regenie}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../32_whole_genome_regression/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 基本概念 {#concepts}

---


### 概述 {#overview}

!!! quote "REGENIE 概述"
    REGENIE 是高效的 C++ 程序，用于大规模全基因组关联研究（GWAS）的全基因组回归建模。它支持数量性状和二分类性状，包括病例对照比例失衡的二分类性状。REGENIE 能高效处理多个表型，考虑群体结构和亲缘关系，执行多种基因或区域检验。其方法分两步。第 1 步拟合全基因组回归模型以捕捉多基因效应，第 2 步利用第 1 步的预测调整多基因背景，逐个变异进行关联检验。

    参考资料 https://rgcgithub.github.io/regenie/overview/

---


### 全基因组模型 {#whole-genome-model}

REGENIE 用全基因组回归对整个基因组上的多基因效应建模。**第 1 步**包括以下操作。

1. **基因组分块**。将基因组划分为多个 SNP 块（用 `--bsize` 指定，如每块 1000 个 SNP）。

!!! example "基因组分块示例"
    假设 22 条常染色体上共有 500,000 个 SNP，设置 `--bsize 1000` 后

    - 第 1 块含 SNP 1–1000
    - 第 2 块含 SNP 1001–2000
    - 第 3 块含 SNP 2001–3000
    - ……（共 500 块）

    第 0 层回归独立处理每个块。

2. **第 0 层回归**。在每个块内，用多个收缩参数分别拟合岭回归，生成块级预测变量，捕捉各基因组区域内局部的多基因效应。

!!! example "第 0 层回归示例"
    以第 1 块（SNP 1–1000）为例。

    - 使用收缩参数 $\lambda_1$ 拟合岭回归 $y = X_1\beta_1 + X_2\beta_2 + ... + X_{1000}\beta_{1000} + \epsilon$。
    - 换用另一收缩参数 $\lambda_2$ 拟合岭回归。
    - ……（重复使用多个不同的 $\lambda$ 值，如 5–10 个值）
    - 每种组合都为每个样本生成一个块级预测值 $P_{1,\lambda}$。

    每个块由此产生多个预测变量，每个收缩参数对应一个。

3. **第 1 层回归**。通过岭回归（数量性状）或逻辑岭回归（二分类性状）组合各块的预测变量，用交叉验证选择最优收缩参数，生成全基因组多基因预测。

!!! example "第 1 层回归示例"
    第 0 层完成后，已得到所有块的预测变量。

    - 第 1 块的 $P_{1,\lambda_1}, P_{1,\lambda_2}, ..., P_{1,\lambda_k}$
    - 第 2 块的 $P_{2,\lambda_1}, P_{2,\lambda_2}, ..., P_{2,\lambda_k}$
    - ……（共 500 个块的预测变量）

    第 1 层将它们组合起来。

    - 对数量性状，使用 $y = \alpha_1 P_{1,\lambda_1} + \alpha_2 P_{1,\lambda_2} + ... + \alpha_n P_{500,\lambda_k} + \epsilon$。
    - 用交叉验证选择最优组合和收缩程度。
    - 为每个样本生成最终的全基因组多基因评分。

4. **逐条留出染色体（Leave-One-Chromosome-Out，LOCO）预测**。针对每条染色体，使用其余染色体生成预测，减少第 2 步检验变异时的过拟合。

!!! example "LOCO 预测示例"
    第 2 步检验 1 号染色体上的变异时

    - 使用基于 2、3、4 至 22 号染色体生成的预测。
    - 构建多基因评分时排除 1 号染色体上的所有变异。

    检验 2 号染色体上的变异时

    - 使用基于 1 号和 3 至 22 号染色体生成的预测。
    - 排除 2 号染色体上的所有变异。

    这样在检验变异时，多基因校正不包含该变异所在的染色体，有助于避免过拟合和检验统计量膨胀。

!!! info "为什么使用全基因组回归？"
    传统 GWAS 分别检验每个变异，群体结构和隐性亲缘关系可能导致假阳性。REGENIE 先拟合捕捉**多基因背景效应**的全基因组模型，从而更好地控制这些混杂因素，提高关联检验的准确性。

---


### 比较线性混合模型与全基因组回归 {#comparison-linear-mixed-models-vs-whole-genome-regression}

线性混合模型（linear mixed model，LMM）和全基因组回归（whole-genome regression，WGR）均旨在考虑 GWAS 中的多基因背景效应，但建模方式不同。

!!! info "理论联系"
    REGENIE 的全基因组回归与基于无限小模型的 LMM 联系紧密。LMM 对多基因效应积分消去，模型仅通过协方差矩阵中的一个方差组分引入遗传关系矩阵（GRM）$K$。REGENIE 用岭回归（带 L2 惩罚的线性回归）**直接估计**多基因效应，无需构建 GRM。检验变异时使用这些估计值控制群体结构。

| 比较项 | 线性混合模型（LMM） | 全基因组回归（WGR） |
|--------|---------------------------|------------------------------|
| **模型表达** | 对 $M$ 个标准化标记，$y=X\alpha+Wu+e$，$u\sim N(0,I_M\sigma_g^2/M)$，$A=WW^\top/M$。误差独立时有 $\mathrm{Var}(y)=A\sigma_g^2+I_n\sigma_e^2$。 | 在岭回归模型中，$X\alpha$ 表示固定协变量项，$Wb$ 表示施加惩罚的标记预测项。 |
| **GRM** | 可显式或通过矩阵乘积对协方差建模。 | 岭回归预测可避免存储稠密 GRM。 |
| **处理亲缘关系** | 通过 GRM 显式建模遗传关系 | 通过多基因预测隐式考虑亲缘关系 |

    参考资料 https://rgcgithub.github.io/regenie/faq/

---


### 堆叠回归 {#stacked-regressions}

“堆叠”回归指 REGENIE 第 1 步中的两层回归框架（第 0 层和第 1 层）。

- **第 0 层**在每个基因组块内用不同收缩参数拟合多个岭回归模型，生成一组块级预测变量。

- **第 1 层**用另一个岭回归模型将这些块级预测变量组合成最终的全基因组预测。

!!! example "堆叠回归流程"
    **第一步：第 0 层（各块内部）**
    ```
    Block 1 (1000 SNPs) → Ridge regression (λ=0.1) → Predictor P₁₀.₁
                        → Ridge regression (λ=0.5) → Predictor P₁₀.₅
                        → Ridge regression (λ=1.0) → Predictor P₁₁.₀
                        → ... (5-10 predictors per block)
    
    Block 2 (1000 SNPs) → Similar process → Predictors P₂₀.₁, P₂₀.₅, P₂₁.₀, ...
    
    ... (repeat for all blocks)
    ```

    **第二步：第 1 层（组合所有块的预测变量）**
    ```
    All predictors from Level 0 → Ridge regression → Final polygenic score
    
    For sample i: Score_i = α₁P₁₀.₁ + α₂P₁₀.₅ + ... + αₙP₅₀₀₁.₀
    ```

    两阶段法计算效率高，原因如下。

    - 第 0 层独立处理每个块，可并行计算。
    - 第 1 层只需组合约 500–5000 个预测变量（每块每个收缩参数一个），无需直接处理 500,000 个 SNP。

这种堆叠策略使 REGENIE 能够

- 同时捕捉局部（块内）和全局（跨块）多基因效应。
- 高效处理全基因组数据的高维问题。
- 相比拟合单个含全部变异的全基因组模型，减轻计算负担。

!!! note "内存效率"
    第 1 步的 `--lowmem` 将第 0 层预测写入磁盘，使 REGENIE 能处理超大数据集，同时避免内存占用过高。

---


### Firth 校正 {#firth-correction}

对二分类性状，特别是病例对照比例失衡或检验罕见变异时，标准逻辑回归可能导致效应估计偏倚和检验统计量膨胀。**Firth 校正**是一种缓解此问题的惩罚似然方法。

在 REGENIE 第 2 步中，可用 `--firth` 启用 Firth 校正。

- **`--firth`** 对 P 值低于阈值的变异启用 Firth 逻辑回归。
- **`--approx`** 采用近似 Firth 校正加快计算。
- **`--pThresh`** 设定触发 Firth 校正的 P 值阈值（如 0.01）。

!!! info "何时使用 Firth 校正？"
    以下情况尤其需要考虑 Firth 校正。

    - 病例对照比例严重失衡（如 1:10 或更极端）的二分类性状。
    - 可能使标准逻辑回归失败的罕见变异（MAF < 0.01）。
    - 最大似然估计可能有偏的小样本。

    该校正在似然函数中加入惩罚项，避免估计值趋于无穷，并给出更可靠的 P 值。

---


## 实操教程 {#tutorial}

---


### 安装 {#installation}

请参阅[安装说明](https://rgcgithub.github.io/regenie/install/)。

---


### 第 1 步 {#step1}

REGENIE 在第 1 步拟合全基因组回归模型以捕捉多基因背景效应。

- 选用部分变异（通常为 LD 剪枝后保留的变异）减轻计算负担。
- 为每条染色体生成 LOCO 预测。
- 生成预测文件，供第 2 步调整多基因效应。

!!! example "运行第 1 步的示例代码"
    ```
    plinkFile=../04_Data_QC/sample_data.clean
    phenoFile=../01_Dataset/1kgeas_binary_regenie.txt
    covarFile=./regenie_covariates.txt
    sed '1s/^#FID/FID/' ../05_PCA/plink_results_projected.sscore > "$covarFile"
    covarList="PC1_AVG,PC2_AVG,PC3_AVG,PC4_AVG,PC5_AVG,PC6_AVG,PC7_AVG,PC8_AVG,PC9_AVG,PC10_AVG"
    extract=../05_PCA/plink_results.prune.in

    mkdir -p tmpdir

    regenie \
      --step 1 \
      --bed ${plinkFile} \
      --extract ${extract} \
      --phenoFile ${phenoFile} \
      --covarFile ${covarFile} \
      --covarColList ${covarList} \
      --bt \
      --bsize 1000 \
      --lowmem \
      --lowmem-prefix tmpdir/regenie_tmp_preds \
      --out 1kg_eas_step1_BT
    ```

---



### 第 2 步 {#step2}

第 2 步使用第 1 步的预测调整多基因背景，进行单变异关联检验。

- 在全基因组范围逐一检验每个变异与表型的关联。
- 以 LOCO 预测避免过拟合（检验某条染色体上的变异时，预测排除该染色体）。
- 对于二分类性状，检验罕见变异或病例对照比例失衡时，可采用 Firth 校正。

!!! info "第 2 步的关键参数"

    - `--pred` 指定第 1 步生成的预测文件列表（如 `*_pred.list`）。
    - `--firth --approx --pThresh 0.01` 对 p < 0.01 的变异应用 Firth 校正。
    - `--bsize 400` 设置处理时的块大小（可与第 1 步不同）。
    - 此 BED 对应的 BIM 中，A2 与各 ID 中编码的参考等位基因一致，不要启用 `--ref-first`。原面板中有两个 A1 缺失值（`8:20484552:T:C` 和 `14:41619208:A:G`）。第 2 步脚本会排除缺失等位基因的行，并将其 ID 记录到 `step2_missing_alleles.txt`，保持原始 BIM 不变。将此约定用于其他数据前，请先按相应组装版本的 FASTA 核对参考等位基因。

!!! example "运行第 2 步的示例代码"
    ```
    plinkFile=../01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing
    phenoFile=../01_Dataset/1kgeas_binary_regenie.txt
    covarFile=./regenie_covariates.txt
    sed '1s/^#FID/FID/' ../05_PCA/plink_results_projected.sscore > "$covarFile"
    covarList="PC1_AVG,PC2_AVG,PC3_AVG,PC4_AVG,PC5_AVG,PC6_AVG,PC7_AVG,PC8_AVG,PC9_AVG,PC10_AVG"
    awk '$5 == "." || $6 == "." || $5 == "0" || $6 == "0" {print $2}' \
      "${plinkFile}.bim" > step2_missing_alleles.txt
    exclude=()
    if [[ -s step2_missing_alleles.txt ]]; then
      exclude=(--exclude step2_missing_alleles.txt)
    fi

    regenie \
      "${exclude[@]}" \
      --step 2 \
      --bed ${plinkFile} \
      --phenoFile ${phenoFile} \
      --covarFile ${covarFile} \
      --covarColList ${covarList} \
      --bt \
      --bsize 400 \
      --firth --approx --pThresh 0.01 \
      --pred 1kg_eas_step1_BT_pred.list \
      --out 1kg_eas_step2_BT
    ```


运行 REGENIE 第 2 步后，将得到包含关联检验结果的汇总统计量文件（通常以 `.regenie` 为扩展名），可用常规 GWAS 可视化工具绘图。

!!! info "REGENIE 输出格式"
    第 2 步输出文件包含以下列。

    - `CHROM` 染色体
    - `GENPOS` 基因组位置
    - `ID` 变异 ID
    - `ALLELE0` 为参考等位基因。
    - `ALLELE1` 为受检等位基因。解释效应方向前请核对 BIM 和参考 FASTA。
    - `A1FREQ` 效应等位基因频率
    - `N` 样本量
    - `TEST` 检验类型（如 ADD 表示加性模型）
    - `BETA` 效应量估计值
    - `SE` 标准误
    - `CHISQ` 卡方检验统计量
    - `LOG10P` 为 -log10(P 值)
    - 需要时用 $10^{-\mathrm{LOG10P}}$ 还原 P 值。极端值请保留对数尺度。Notebook 以 $5×10^{-8}$ 筛选先导变异，0.01 是控制拟合方式的 Firth 触发阈值。
    - 若使用 Firth 校正，还会有相应附加列（如 `EXTRA`）。

---


## 其他应用 {#other-applications}

除单变异关联检验外，REGENIE 还支持以下高级分析。

---


### 基因和区域检验 {#gene-based-and-region-based-tests}

REGENIE 可汇总一个基因或基因组区域内多个变异的信息，进行基因或区域层面的关联检验。这尤其适合检测单独效应较弱、共同影响疾病风险的罕见变异。

**可选检验如下。**

- **负担检验**将多个变异合并为一个负担评分，如罕见等位基因计数。
- **SKAT/SKATO** 即序列核关联检验（SKAT）及其结合负担检验和方差组分检验的优化版本（SKATO）。
- **ACATV/ACATO** 即变异层面的聚合柯西关联检验（ACATV）及其优化版本（ACATO）。
- **SBAT** 即逐步负担关联检验（Step-up Burden Association Test）。

!!! info "基因检验流程"
    在 REGENIE 中做基因检验需完成以下准备和操作。

    1. 用注释文件定义基因边界和变异注释。
    2. 定义掩码以指定纳入的变异（例如按功能注释或 MAF 阈值筛选）。
    3. 运行第 2 步时使用 `--anno-file`、`--set-list` 和特定检验的选项（如 `--burden`、`--skat`、`--acat`）。

    参考资料 https://rgcgithub.github.io/regenie/options/#gene-based-testing

---


### 交互作用检验 {#interaction-testing}

REGENIE 支持基因与环境（G×E）和基因与基因（G×G）的交互作用检验，可揭示依赖具体条件的遗传效应。

- **G×E 交互作用**检验遗传效应是否随环境暴露（如 BMI、吸烟状态）变化。
- **G×G 交互作用**检验变异对之间的上位性效应。

!!! example "G×E 交互作用示例"
    ```bash
    regenie \
      --step 2 \
      --bed ${plinkFile} \
      --phenoFile ${phenoFile} \
      --covarFile ${covarFile} \
      --interaction BMI \
      --pred step1_pred.list \
      --out gxe_results
    ```

    该检验判断遗传效应在不同 BMI 类别间是否存在差异。

---


### 条件分析 {#conditional-analyses}

从 REGENIE v3.0 起，可以指定变异作为协变量进行条件分析，用途包括

- 识别某一区域中的独立信号
- 以已知关联为条件进行精细定位
- 调整主要关联后检验次级信号

!!! info "条件分析"
    用 `--condition-list` 指定作为条件的变异。REGENIE 会自动将它们从待检验变异中排除，并作为协变量纳入关联模型。

    参考资料 https://rgcgithub.github.io/regenie/options/#conditional-analyses

---


### 生存分析与事件发生时间分析 {#survivaltime-to-event-analyses}

从 REGENIE v4.0 起，支持使用 Cox 比例风险模型对事件发生时间数据进行生存分析，适用于

- 疾病发病时间
- 出现治疗反应所需时间
- 其他事件发生时间表型

!!! example "生存分析示例"
    ```bash
    # Use matching time and event columns in both steps.
    regenie --step 1 --bed "$plinkFile" --phenoFile survival.txt \
      --t2e --phenoColList Time --eventColList Event \
      --covarFile "$covarFile" --bsize 1000 --out survival_step1
    regenie --step 2 --bed "$plinkFile" --phenoFile survival.txt \
      --t2e --phenoColList Time --eventColList Event \
      --covarFile "$covarFile" --bsize 400 \
      --pred survival_step1_pred.list --out survival_results
    ```

    表型文件应包含事件发生时间列和事件指示列（0 表示未发生，1 表示发生，NA 表示缺失）。


REGENIE 全部功能与选项的详细文档见 https://rgcgithub.github.io/regenie/options/

---


## 关键术语 {#key-terms}

REGENIE、全基因组回归、多基因背景、岭回归、堆叠回归、逐条留出染色体（LOCO）、线性混合模型（LMM）、遗传关系矩阵（GRM）、无限小模型、Firth 校正、单变异关联检验、基因检验、负担检验、SKAT、SKAT-O、ACAT、G×E 交互作用、条件分析、Cox 比例风险模型

---


## 参考文献 {#references}
- Mbatchou, J., Barnard, L., Backman, J., Marcketta, A., Kosmicki, J. A., Ziyatdinov, A., ... & Marchini, J. (2021). Computationally efficient whole-genome regression for quantitative and binary traits. Nature genetics, 53(7), 1097-1103.

## 更正 {#correction}

- **2026-12-21 · A29** 保留 BIM A2 为参考等位基因，单独处理协变量副本。
- **2026-12-21 · A30** 按标记数缩放标记效应方差，单独列出固定效应。
- **2026-12-21 · A52** 说明 REGENIE 原生字段及生存分析的两个步骤。
- **2026-12-21 · A68** 区分第 2 步输出、全基因组显著性阈值及拟合触发条件。
- **2026-12-21 · A29** 记录原始面板中的两个 A1 缺失值。
- **2026-12-21** 调整间距以正确显示 Markdown 列表。
