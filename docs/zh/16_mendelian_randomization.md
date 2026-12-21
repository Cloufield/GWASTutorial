---
module_id: 16_mendelian_randomization
type: hands_on
title: 孟德尔随机化基础
prerequisites: [06_Association_tests]
produces: [GCST90018706.T2D.tsv.gz, koges_bmi.txt.gz]
primary_script: download_sumstats.sh
tools: [twosamplemr, data.table, R.utils]
concepts:
  - Mendelian randomization
  - instrumental variable
  - two-sample MR
---

# 孟德尔随机化 {#mendelian-randomization}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../16_mendelian_randomization/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 孟德尔随机化简介 {#mendelian-randomization-introduction}

!!! tip "随机对照试验（RCT）与孟德尔随机化（MR）的比较"
    <img width="636" alt="随机对照试验与孟德尔随机化的比较" src="https://user-images.githubusercontent.com/40289485/219572347-1ebc2f0a-3c9a-49a0-a058-638e4973873e.png">

---


## 基本假设：基因与环境的等效性 {#fundamental-assumption-gene-environment-equivalence}

（引自 George Davey Smith 于 2024 年 4 月 25 日所作报告 Mendelian Randomization）

孟德尔随机化（Mendelian randomization，MR）的基本假设是**基因与环境等效**。MR 反映了表型模拟与基因模拟的辩证关系（Goldschmidt、Schmalhausen）。其思想是所有环境效应都可以由一个或多个突变模拟（Zuckerkandl 和 Villet，PNAS 1988）。

基因与环境的等效性

- 需要在每种具体情境下论证其合理性。
- 涉及受遗传变异影响的生物过程。

如果以体质指数（BMI）为结局，请思考与下列暴露相关的遗传变异是否满足基因与环境等效的假设。

- 较高的热量摄入：是。
- 身体活动水平：是。
- 失去一条腿（会显著影响 BMI）：否。
- 吸烟：可能，情况较复杂。

!!! warning "多种方法交叉验证（Triangulation）"
    做 MR 分析前应认识到，仅靠 MR 很少能得出稳健的因果推断。MR 本身的假设和潜在偏倚（多效性、群体分层、弱工具变量）都可能影响结果。因此，请计划结合其他偏倚来源不同的流行病学方法（例如随机对照试验、观察性研究、阴性对照）来补充 MR 发现。不同方法所得结果一致时，因果关系的可信度提高。结果不一致时，有助于识别可能影响分析的偏倚。

    参考文献：Lawlor 等（2016）[IJE](https://academic.oup.com/ije/article/45/6/1866/2930550)，Munafò 与 Davey Smith（2018）[Nature](https://www.nature.com/articles/d41586-018-01023-3)。

---


## 方法：工具变量（IV） {#methods-instrumental-variables-iv}

工具变量（instrumental variable，IV）可定义为与暴露 X 相关、与下列回归中的误差 $\epsilon$ 不相关的变量。

$$ Y = X\beta + \epsilon $$

- $Y$ 为结局。
- $X$ 为暴露。
- $C$ 为混杂因素。

<img width="600" alt="工具变量、暴露、混杂因素与结局的关系" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/63c25ce6-e086-4010-86bf-212818f2ac64">

---


## 工具变量假设 {#iv-assumptions}

!!! danger "关键假设"
    |假设|说明|
    |-|-|
    |**相关性**|工具变量与暴露强相关（IV 与 X 不独立）。|
    |**排除限制**|工具变量仅通过暴露影响结局（给定 X 和 C 时，IV 与 Y 条件独立）。|
    |**独立性**|工具变量与结局之间不存在混杂因素（IV 与 C 独立）。|
    |单调性|变异对所有个体暴露的影响方向一致。|
    |无选型交配|选型交配可能使 MR 产生偏倚。|

---


## 两阶段最小二乘法（2SLS） {#two-stage-least-squares-2sls}

$$ X = \mu_1 + \beta_{IV} IV + \epsilon_1  $$

$$ Y = \mu_2 + \beta_{2SLS} \hat{X} + \epsilon_2 $$

---


## 双样本 MR {#two-sample-mr}

双样本 MR 中，估计工具变量对暴露的遗传效应所用的样本，可以独立于估计工具变量对结局的效应所用的样本。随着越来越多的 GWAS 汇总统计量公开，双样本 MR 方法也拓展了 MR 的适用范围。

$$ \hat{\beta}_{X,Y} = {{\hat{\beta}_{IV,Y}}\over{\hat{\beta}_{IV,X}}} $$

!!! warning "注意事项"
    双样本 MR 还有一个关键假设。

    **用于 MR 的两个样本来自同一基础人群（工具变量对暴露的效应量在两个样本中应相同）。**

    因此，双样本 MR 通常采用来自祖源和情境因素均相似、样本不重叠的人群的数据集。

---


## 工具变量选择 {#iv-selection}

计划开展任何类型的 MR 时，都应先检查工具变量与暴露的关联，避免弱工具变量所致的偏倚。

最常用的方法是通过 **F 统计量**检验工具变量与暴露的关联。

---

## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **软件 R**（≥ 4.1）—— **TwoSampleMR**（`remotes::install_github("MRCIEU/TwoSampleMR")`，见 [R 包 TwoSampleMR](#r-package-twosamplemr)）。
    - **GWAS 汇总统计量** —— 暴露和结局取自不重叠的样本。本教程采用 BBJ 和 KoGES（见 [GWAS 汇总统计量](#gwas-summary-statistics)）。
    - **环境配置 OpenGWAS API 令牌** —— 多数 `ieugwasr` 查询需要令牌（见 [OPENGWAS API](#opengwas-api)）。

---

## 示例脚本 {#sample-script}

下载教程所用的暴露和结局汇总统计量。

!!! example "下载汇总统计量"
    ```bash
    cd 16_mendelian_randomization
    bash download_sumstats.sh
    ```

按[实操](#practice) 部分的步骤在 R 中进行 TwoSampleMR 分析（[TwoSampleMR.ipynb](../TwoSampleMR.ipynb)）。

---

## 实操 {#practice}

本教程将带你完成一个最简双样本 MR 分析。R 包 [TwoSampleMR](https://mrcieu.github.io/TwoSampleMR/index.html) 提供了一系列易用的函数，可对 GWAS 汇总统计量进行格式转换、聚类和协调。

该包整合了多种常用 MR 分析方法，具体如下。
```
> mr_method_list()
                             obj
1                  mr_wald_ratio
2               mr_two_sample_ml
3            mr_egger_regression
4  mr_egger_regression_bootstrap
5               mr_simple_median
6             mr_weighted_median
7   mr_penalised_weighted_median
8                         mr_ivw
9                  mr_ivw_radial
10                    mr_ivw_mre
11                     mr_ivw_fe
12                mr_simple_mode
13              mr_weighted_mode
14         mr_weighted_mode_nome
15           mr_simple_mode_nome
16                       mr_raps
17                       mr_sign
18                        mr_uwr

                                                        name PubmedID
1                                                 Wald ratio
2                                         Maximum likelihood
3                                                   MR Egger 26050253
4                                       MR Egger (bootstrap) 26050253
5                                              Simple median
6                                            Weighted median
7                                  Penalised weighted median
8                                  Inverse variance weighted
9                                                 IVW radial
10 Inverse variance weighted (multiplicative random effects)
11                 Inverse variance weighted (fixed effects)
12                                               Simple mode
13                                             Weighted mode
14                                      Weighted mode (NOME)
15                                        Simple mode (NOME)
16                      Robust adjusted profile score (RAPS)
17                                     Sign concordance test
18                                     Unweighted regression
```

---


### 逆方差加权法（固定效应） {#inverse-variance-weighted-fixed-effects}

假设各变异对应的潜在真实效应相同。

第 i 个变异的效应权重如下。

$$W_i = {1 \over Var(\beta_i)}$$

效应量

$$\beta = {{\sum_{i=1}^N{w_i \beta_i}}\over{\sum_{i=1}^Nw_i}}$$

标准误（SE）

$$SE = {\sqrt{{1}\over{\sum_{i=1}^Nw_i}}}$$

---


### OPENGWAS API {#opengwas-api}
自 2024 年 5 月 1 日起，多数 OpenGWAS API 查询需要用户身份验证。使用步骤如下。

1. 登录 [OPENGWAS API](https://api.opengwas.io/profile/) 并生成令牌。
2. 在 .Renviron 文件中按如下格式添加令牌：`OPENGWAS_JWT=<your_token>`
3. 重新启动 R 会话。
4. 运行 `ieugwasr::get_opengwas_jwt()` 确认身份验证状态。若返回令牌，说明已经完成配置。
5. 运行 `user()` 检查令牌是否有效，正常情况下应返回个人资料信息。

令牌的作用类似密码。请妥善保管，切勿分享。详见 [ieugwasr 指南](https://mrcieu.github.io/ieugwasr/articles/guide.html#authentication)。

---


### GWAS 汇总统计量 {#gwas-summary-statistics}

双样本 MR 分析需要来自祖源相同、相互独立的人群的暴露和结局汇总统计量。

以 KoGES 的 BMI 为暴露，以日本生物银行（BBJ）的 2 型糖尿病（T2D）为结局。解读估计值前请检查祖源差异、连锁不平衡（LD）和可能的样本重叠。

在 `16_mendelian_randomization/` 中运行 `bash download_sumstats.sh`。离线使用时，请准备下列两份输入并运行 `bash download_sumstats.sh --offline`。

- **BBJ T2D** 来自 [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706)（N = 177,415）。准备[共享缓存](datasets.md#gwas-summary-statistics)。辅助脚本使用 HapMap3 rsID，在本章目录中写出 `GCST90018706.T2D.tsv.gz`。请勿把面板专用的 PRS 或 SMR 文件复制到此处。
- 将 [KoGES BMI](datasets.md#gwas-summary-statistics) 保存为 `koges_bmi.txt.gz`。检查 `rsids alt ref beta sebeta af pval` 并确认 ALT 是效应等位基因。

辅助脚本检查指定列名和压缩数据。协调前请根据提供方的元数据核实数据发布版本、基因组版本和链方向。

---


### R 包 TwoSampleMR {#r-package-twosamplemr}

使用 R 4.1 或更高版本。安装 `data.table` 以使用 `fread()`，并安装 `R.utils` 以读取压缩输入。

```R
install.packages(c("remotes", "data.table", "R.utils"))
remotes::install_github("MRCIEU/TwoSampleMR")
```

---


### 加载软件包 {#loading-package}

```R
library(data.table)
library(TwoSampleMR)
print(packageVersion("TwoSampleMR"))
```

---


### 读取暴露汇总统计量 {#reading-exposure-sumstats}

```R
exp_raw <- fread("koges_bmi.txt.gz")

```

---


### 提取工具变量 {#extracting-instrumental-variables}

结局使用 [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706)，Catalog 中的效应等位基因为 `Allele2`。HapMap3 匹配可能排除部分工具变量。请报告保留数量，重新运行分析后再解读历史结果。

对照两个发布版本核实基因组版本、链方向、单位、样本重叠及等位基因定义。此例假设 BMI 效应对应 ALT，BBJ 对数优势对应 Allele2。若 SNPID 含坐标，先使用基因组版本匹配且考虑等位基因的映射表转为唯一 rsID。不可只用位置合并。检查匹配比例、回文变异标记和排除情况。使用 OpenGWAS 做东亚人群（EAS）LD 聚类需要配置访问权限。

对使用坐标或混合标识符的其他输入，将 `BBJ_RSID_MAP` 设为制表符分隔、列名为 `CHR POS Allele1 Allele2 rsID` 的常染色体表格路径。该表应根据同一基因组版本中已核实的正链参考数据建立。例如用 `bcftools query -i 'TYPE="snp" && N_ALT=1' -f '%CHROM\t%POS\t%REF\t%ALT\t%ID\n'` 从匹配的 dbSNP VCF 导出双等位 SNV，在首行添加五个列名。记录数据发布版本和基因组版本。运行前检查结局文件的两列等位基因及坐标。参考键由染色体、从 1 起算的位置和无序等位基因对构成。查表仅赋予 ID，保留 BBJ 效应方向。示例排除重复参考键、重复 rsID、重复结局键及冲突 ID，再报告协调前的重叠数。若所有 ID 均为 rsID，可直接排除重复 ID，无需映射表。

```r
exp_raw <- subset(exp_raw,exp_raw$pval<5e-8)

exp_raw$phenotype <- "BMI"

exp_raw$n <- 72282

print(head(exp_raw$rsids))
# The historical export warned about rs4665740 and rs7201608.
# Exclude every occurrence of ambiguous IDs and record the count.
dup <- duplicated(exp_raw$rsids) | duplicated(exp_raw$rsids, fromLast = TRUE)
keep <- grepl("^rs[0-9]+$", exp_raw$rsids) & !dup
message("Exposure rows excluded for invalid or duplicated ID: ", sum(!keep))
exp_raw <- exp_raw[keep, ]
stopifnot(nrow(exp_raw) > 0, !anyDuplicated(exp_raw$rsids))
exp_dat <- format_data(as.data.frame(exp_raw),
    type = "exposure",
    snp_col = "rsids",
    beta_col = "beta",
    se_col = "sebeta",
    effect_allele_col = "alt",
    other_allele_col = "ref",
    eaf_col = "af",
    pval_col = "pval",
    phenotype_col = "phenotype",
    samplesize_col= "n"
)
clumped_exp <- clump_data(exp_dat,clump_r2=0.01,pop="EAS")
```

---


### 结局 {#outcome}

```R
# Use an allele-aware map if the outcome contains non-rs identifiers.
match_outcome <- function(x, instruments, map_path = Sys.getenv("BBJ_RSID_MAP")) {
    stopifnot(length(instruments) > 0, !anyDuplicated(instruments))
    is_rs <- function(z) !is.na(z) & grepl("^rs[0-9]+$", z)
    repeated <- function(z) duplicated(z) | duplicated(z, fromLast = TRUE)
    variant_key <- function(d) {
        a <- toupper(d$Allele1)
        b <- toupper(d$Allele2)
        chr <- sub("^chr", "", as.character(d$CHR), ignore.case = TRUE)
        ok <- grepl("^([1-9]|1[0-9]|2[0-2])$", chr) & grepl("^[1-9][0-9]*$", d$POS) &
              grepl("^[ACGT]$", a) & grepl("^[ACGT]$", b) & a != b
        ifelse(ok, paste(chr, d$POS, pmin(a,b), pmax(a,b), sep = ":"), NA_character_)
    }
    ids <- as.character(x$SNPID)
    if (!all(is_rs(ids))) {
        if (!file.exists(map_path)) stop("Set BBJ_RSID_MAP to a build-matched SNV table")
        ref <- fread(map_path, select = c("CHR","POS","Allele1","Allele2","rsID"))
        ref_key <- variant_key(ref)
        unique_ref <- is_rs(ref$rsID) & !is.na(ref_key) &
                      !repeated(ref$rsID) & !repeated(ref_key)
        message("Reference rows excluded: ", sum(!unique_ref))
        obs_key <- variant_key(x)
        ids <- ref$rsID[unique_ref][match(obs_key, ref_key[unique_ref])]
        conflict <- is_rs(x$SNPID) & (is.na(ids) | x$SNPID != ids)
        ids[conflict | repeated(obs_key)] <- NA_character_
    }
    good <- is_rs(ids) & !repeated(ids)
    keep <- good & ids %in% instruments
    message("Outcome rows: ", nrow(x), ", invalid/unmapped/ambiguous: ", sum(!good),
            ", retained instruments: ", sum(keep), "/", length(instruments))
    if (!any(keep)) stop("No unique instruments overlap the outcome")
    result <- x[keep, ]
    result$SNPID <- ids[keep]
    result
}

out_raw <- fread("GCST90018706.T2D.tsv.gz",
                 select=c("CHR","POS","SNPID","Allele1","Allele2","BETA","SE","p.value","N","AF_Allele2"))
out_raw <- match_outcome(out_raw, clumped_exp$SNP)
out_raw$phenotype <- "T2D"
out_dat <- format_data(as.data.frame(out_raw),
    type = "outcome",
    snp_col = "SNPID",
    beta_col = "BETA",
    se_col = "SE",
    effect_allele_col = "Allele2",
    other_allele_col = "Allele1",
    pval_col = "p.value",
    phenotype_col = "phenotype",
    samplesize_col= "N",
    eaf_col="AF_Allele2"
)
```

---


### 协调数据 {#harmonizing-data}

```R
harmonized_data <- harmonise_data(clumped_exp, out_dat, action = 2)
print(with(harmonized_data, table(palindromic, ambiguous, mr_keep, useNA = "ifany")))
harmonized_data <- subset(harmonized_data, mr_keep)
stopifnot(nrow(harmonized_data) > 0)
```

---


### 进行 MR 分析 {#perform-mr-analysis}
以下图表展示一次历史运行的结果。请在过滤和协调后重新计算。
```R
res <- mr(harmonized_data)
```

```text
id.exposure	id.outcome	outcome	exposure	method	nsnp	b	se	pval
<chr>	<chr>	<chr>	<chr>	<chr>	<int>	<dbl>	<dbl>	<dbl>
9J8pv4	IyUv6b	outcome	exposure	MR Egger	28	1.3337580	0.69485260	6.596064e-02
9J8pv4	IyUv6b	outcome	exposure	Weighted median	28	0.6298980	0.09401352	2.083081e-11
9J8pv4	IyUv6b	outcome	exposure	Inverse variance weighted	28	0.5598956	0.23225806	1.592361e-02
9J8pv4	IyUv6b	outcome	exposure	Simple mode	28	0.6097842	0.15180476	4.232158e-04
9J8pv4	IyUv6b	outcome	exposure	Weighted mode	28	0.5946778	0.12820220	8.044488e-05
```

<span id="the-historical-ivw-q-of-7066579-on-27-df-indicates-marked-heterogeneity-inspect-influential-variants-ld-harmonization-and-instrument-validity-an-egger-intercept-p-near-0248-cannot-exclude-pleiotropy-reassess-with-leave-one-out-and-robust-estimators-before-drawing-a-causal-conclusion"></span>
历史结果中逆方差加权法（IVW）的 Q 为 706.6579，自由度为 27，提示显著异质性。检查影响较大的变异、LD、等位基因协调及工具变量有效性。Egger 截距的 P 值约为 0.248，不能排除多效性。得出因果结论前应使用逐一剔除分析和稳健估计方法重新评估。

---



## 敏感性分析 {#sensitivity-analysis}

---


### 异质性 {#heterogeneity}

检验用各变异估计的 x 对 y 的因果效应之间是否存在异质性。

```R
mr_heterogeneity(harmonized_data)
```

```text
id.exposure	id.outcome	outcome	exposure	method	Q	Q_df	Q_pval
<chr>	<chr>	<chr>	<chr>	<chr>	<dbl>	<dbl>	<dbl>
9J8pv4	IyUv6b	outcome	exposure	MR Egger	670.7022	26	1.000684e-124
9J8pv4	IyUv6b	outcome	exposure	Inverse variance weighted	706.6579	27	1.534239e-131
```

---


### 水平多效性 {#horizontal-pleiotropy}

MR-Egger 的截距

```R
mr_pleiotropy_test(harmonized_data)
```

```text
id.exposure	id.outcome	outcome	exposure	egger_intercept	se	pval
<chr>	<chr>	<chr>	<chr>	<dbl>	<dbl>	<dbl>
9J8pv4	IyUv6b	outcome	exposure	-0.03603697	0.0305241	0.2484472
```

---


### 单 SNP MR 和逐一剔除 MR {#single-snp-mr-and-leave-one-out-mr}

单 SNP MR

```R
res_single <- mr_singlesnp(harmonized_data)
res_single

exposure	outcome	id.exposure	id.outcome	samplesize	SNP	b	se	p
<chr>	<chr>	<chr>	<chr>	<lgl>	<chr>	<dbl>	<dbl>	<dbl>
1	exposure	outcome	9J8pv4	IyUv6b	NA	rs10198356	0.6323140	0.2082837	2.398742e-03
2	exposure	outcome	9J8pv4	IyUv6b	NA	rs10209994	0.9477808	0.3225814	3.302164e-03
3	exposure	outcome	9J8pv4	IyUv6b	NA	rs10824329	0.6281765	0.3246214	5.297739e-02
4	exposure	outcome	9J8pv4	IyUv6b	NA	rs10938397	1.2376316	0.2775854	8.251150e-06
5	exposure	outcome	9J8pv4	IyUv6b	NA	rs11066132	0.6024303	0.2232401	6.963693e-03
6	exposure	outcome	9J8pv4	IyUv6b	NA	rs12522139	0.2905201	0.2890240	3.148119e-01
7	exposure	outcome	9J8pv4	IyUv6b	NA	rs12591730	0.8930490	0.3076687	3.700413e-03
8	exposure	outcome	9J8pv4	IyUv6b	NA	rs13013021	1.4867889	0.2207777	1.646925e-11
9	exposure	outcome	9J8pv4	IyUv6b	NA	rs1955337	0.5442640	0.2994146	6.910079e-02
10	exposure	outcome	9J8pv4	IyUv6b	NA	rs2076308	1.1176226	0.2657969	2.613132e-05
11	exposure	outcome	9J8pv4	IyUv6b	NA	rs2278557	0.6238587	0.2968184	3.556906e-02
12	exposure	outcome	9J8pv4	IyUv6b	NA	rs2304608	1.5054682	0.2968905	3.961740e-07
13	exposure	outcome	9J8pv4	IyUv6b	NA	rs2531995	1.3972908	0.3130157	8.045689e-06
14	exposure	outcome	9J8pv4	IyUv6b	NA	rs261967	1.5303384	0.2921192	1.616714e-07
15	exposure	outcome	9J8pv4	IyUv6b	NA	rs35332469	-0.2307314	0.3479219	5.072217e-01
16	exposure	outcome	9J8pv4	IyUv6b	NA	rs35560038	-1.5730870	0.2018968	6.619637e-15
17	exposure	outcome	9J8pv4	IyUv6b	NA	rs3755804	0.5314915	0.2325073	2.225933e-02
18	exposure	outcome	9J8pv4	IyUv6b	NA	rs4470425	0.6948046	0.3079944	2.407689e-02
19	exposure	outcome	9J8pv4	IyUv6b	NA	rs476828	1.1739083	0.1568550	7.207355e-14
20	exposure	outcome	9J8pv4	IyUv6b	NA	rs4883723	0.5479721	0.2855004	5.494141e-02
21	exposure	outcome	9J8pv4	IyUv6b	NA	rs509325	0.5491040	0.1598196	5.908641e-04
22	exposure	outcome	9J8pv4	IyUv6b	NA	rs55872725	1.3501891	0.1259791	8.419325e-27
23	exposure	outcome	9J8pv4	IyUv6b	NA	rs6089309	0.5657525	0.3347009	9.096620e-02
24	exposure	outcome	9J8pv4	IyUv6b	NA	rs6265	0.6457693	0.1901871	6.851804e-04
25	exposure	outcome	9J8pv4	IyUv6b	NA	rs6736712	0.5606962	0.3448784	1.039966e-01
26	exposure	outcome	9J8pv4	IyUv6b	NA	rs7560832	0.6032080	0.2904972	3.785077e-02
27	exposure	outcome	9J8pv4	IyUv6b	NA	rs825486	-0.6152759	0.3500334	7.878772e-02
28	exposure	outcome	9J8pv4	IyUv6b	NA	rs9348441	-4.9786332	0.2572782	1.992909e-83
29	exposure	outcome	9J8pv4	IyUv6b	NA	All - Inverse variance weighted	0.5598956	0.2322581	1.592361e-02
30	exposure	outcome	9J8pv4	IyUv6b	NA	All - MR Egger	1.3337580	0.6948526	6.596064e-02
```

逐一剔除 MR

```R
res_loo <- mr_leaveoneout(harmonized_data)
res_loo

exposure	outcome	id.exposure	id.outcome	samplesize	SNP	b	se	p
<chr>	<chr>	<chr>	<chr>	<lgl>	<chr>	<dbl>	<dbl>	<dbl>
1	exposure	outcome	9J8pv4	IyUv6b	NA	rs10198356	0.5562834	0.2424917	2.178871e-02
2	exposure	outcome	9J8pv4	IyUv6b	NA	rs10209994	0.5520576	0.2388122	2.079526e-02
3	exposure	outcome	9J8pv4	IyUv6b	NA	rs10824329	0.5585335	0.2390239	1.945341e-02
4	exposure	outcome	9J8pv4	IyUv6b	NA	rs10938397	0.5412688	0.2388709	2.345460e-02
5	exposure	outcome	9J8pv4	IyUv6b	NA	rs11066132	0.5580606	0.2417275	2.096381e-02
6	exposure	outcome	9J8pv4	IyUv6b	NA	rs12522139	0.5667102	0.2395064	1.797373e-02
7	exposure	outcome	9J8pv4	IyUv6b	NA	rs12591730	0.5524802	0.2390990	2.085075e-02
8	exposure	outcome	9J8pv4	IyUv6b	NA	rs13013021	0.5189715	0.2386808	2.968017e-02
9	exposure	outcome	9J8pv4	IyUv6b	NA	rs1955337	0.5602635	0.2394505	1.929468e-02
10	exposure	outcome	9J8pv4	IyUv6b	NA	rs2076308	0.5431355	0.2394403	2.330758e-02
11	exposure	outcome	9J8pv4	IyUv6b	NA	rs2278557	0.5583634	0.2394924	1.972992e-02
12	exposure	outcome	9J8pv4	IyUv6b	NA	rs2304608	0.5372557	0.2377325	2.382639e-02
13	exposure	outcome	9J8pv4	IyUv6b	NA	rs2531995	0.5419016	0.2379712	2.277590e-02
14	exposure	outcome	9J8pv4	IyUv6b	NA	rs261967	0.5358761	0.2376686	2.415093e-02
15	exposure	outcome	9J8pv4	IyUv6b	NA	rs35332469	0.5735907	0.2378345	1.587739e-02
16	exposure	outcome	9J8pv4	IyUv6b	NA	rs35560038	0.6734906	0.2217804	2.391474e-03
17	exposure	outcome	9J8pv4	IyUv6b	NA	rs3755804	0.5610215	0.2413249	2.008503e-02
18	exposure	outcome	9J8pv4	IyUv6b	NA	rs4470425	0.5568993	0.2392632	1.993549e-02
19	exposure	outcome	9J8pv4	IyUv6b	NA	rs476828	0.5037555	0.2443224	3.922224e-02
20	exposure	outcome	9J8pv4	IyUv6b	NA	rs4883723	0.5602050	0.2397325	1.945000e-02
21	exposure	outcome	9J8pv4	IyUv6b	NA	rs509325	0.5608429	0.2468506	2.308693e-02
22	exposure	outcome	9J8pv4	IyUv6b	NA	rs55872725	0.4419446	0.2454771	7.180543e-02
23	exposure	outcome	9J8pv4	IyUv6b	NA	rs6089309	0.5597859	0.2388902	1.911519e-02
24	exposure	outcome	9J8pv4	IyUv6b	NA	rs6265	0.5547068	0.2436910	2.282978e-02
25	exposure	outcome	9J8pv4	IyUv6b	NA	rs6736712	0.5598815	0.2387602	1.902944e-02
26	exposure	outcome	9J8pv4	IyUv6b	NA	rs7560832	0.5588113	0.2396229	1.969836e-02
27	exposure	outcome	9J8pv4	IyUv6b	NA	rs825486	0.5800026	0.2367545	1.429330e-02
28	exposure	outcome	9J8pv4	IyUv6b	NA	rs9348441	0.7378967	0.1366838	6.717515e-08
29	exposure	outcome	9J8pv4	IyUv6b	NA	All	0.5598956	0.2322581	1.592361e-02
```

---


## 可视化 {#visualization}

---


### 散点图 {#scatter-plot}

将遗传变异与暴露的关联（横轴）和与结局的关联（纵轴）绘制成图，用来评估 MR 关系。

```R
res <- mr(harmonized_data)
p1 <- mr_scatter_plot(res, harmonized_data)
p1[[1]]
```

![遗传变异与暴露及结局关联的散点图](https://user-images.githubusercontent.com/40289485/214480227-396f816f-e1e6-49a1-9f3e-2e43a9d03abf.png)

---



### 单个 SNP {#single-snp}

森林图显示各工具变量单独给出的因果效应估计值。

```R
res_single <- mr_singlesnp(harmonized_data)
p2 <- mr_forest_plot(res_single)
p2[[1]]
```

![单个工具变量的效应估计森林图](https://user-images.githubusercontent.com/40289485/214480253-6de266cf-2737-4d4f-b7fb-e889fea3ea4e.png)

---


### 逐一剔除 {#leave-one-out}

森林图展示依次剔除各个变异后的 MR 估计值，用于评估单个变异的影响。

```R
res_loo <- mr_leaveoneout(harmonized_data)
p3 <- mr_leaveoneout_plot(res_loo)
p3[[1]]
```

![逐一剔除变异后的 MR 效应森林图](https://user-images.githubusercontent.com/40289485/214480292-5bc318a3-1d74-4f09-8b07-b8a3cc62d2e0.png)

---



### 漏斗图 {#funnel-plot}

将效应估计值与其精度作图，直观评估潜在的发表偏倚或异质性。

```R
res_single <- mr_singlesnp(harmonized_data)
p4 <- mr_funnel_plot(res_single)
p4[[1]]
```

![效应估计与精度的漏斗图](https://user-images.githubusercontent.com/40289485/214480351-86288d44-52fb-416a-bdf4-2a4f4804e744.png)

---



## MR Steiger 方向性检验 {#mr-steiger-directionality-test}

使用与目标人群匹配的外部患病率估计设置 `T2D_POPULATION_PREVALENCE` 并注明来源。将多个合理的比例以逗号分隔的字符串传入，比较不同 K 下的结果。代码以总体病例比例近似各 SNP 的病例比例。报告每个 K 及其来源。BBJ 的病例比例 45,383/177,415 反映的是样本选取情况。请根据发布版本核实这些数量，若有各变异的计数则用相应计数。Steiger 检验比较解释方差，对测量误差敏感。缺失 P 值不能确立因果方向。

```r
# Supply one or more externally justified values separated by commas.
K <- unique(as.numeric(strsplit(Sys.getenv("T2D_POPULATION_PREVALENCE"), ",", fixed=TRUE)[[1]]))
if (!length(K) || any(!is.finite(K) | K <= 0 | K >= 1))
    stop("Set T2D_POPULATION_PREVALENCE to population fractions strictly between 0 and 1")
steiger_at <- function(h, prevalence) {
    stopifnot(nrow(h) > 0, all(is.finite(h$samplesize.exposure)), all(h$samplesize.exposure > 2),
              all(is.finite(h$samplesize.outcome)), all(h$samplesize.outcome > 2),
              all(h$eaf.outcome > 0 & h$eaf.outcome < 1))
    h$r.exposure <- get_r_from_bsen(h$beta.exposure, h$se.exposure, h$samplesize.exposure)
    h$r.outcome <- get_r_from_lor(h$beta.outcome, h$eaf.outcome, 45383, 132032,
                                  prevalence, model = "logit", correction = FALSE)
    stopifnot(all(is.finite(h$r.exposure)), all(is.finite(h$r.outcome)))
    result <- directionality_test(h)
    p <- result$steiger_pval
    if (!length(p) || any(!is.finite(p) | p < 0 | p > 1))
        stop("Directionality could not be evaluated")
    data.frame(K = prevalence, result)
}
out <- do.call(rbind, lapply(K, function(k) steiger_at(harmonized_data, k)))
print(out)
```

参考文献：Hemani, G., Tilling, K., & Davey Smith, G. (2017). Orienting the causal relationship between imprecisely measured traits using GWAS summary data. PLoS genetics, 13(11), e1007081.

---


## MR-Base（网页应用） {#mr-base-web-app}

[MR-Base 网页应用](https://app.mrbase.org/)

---


## MR 词典 {#mr-dictionary}

[MR 词典](https://mr-dictionary.mrcieu.ac.uk/) 全面定义和解释孟德尔随机化研究的关键术语，涵盖遗传学术语、MR 方法（单样本和双样本）、偏倚和局限、异质性检测以及相关软件资源，是理解 MR 术语和概念的重要参考。

---


## STROBE-MR {#strobe-mr}

报告 MR 结果之前，请先核对 STROBE-MR 清单，其中列出孟德尔随机化研究报告应说明的 20 个事项。

- Skrivankova, V. W., Richmond, R. C., Woolf, B. A., Yarmolinsky, J., Davies, N. M., Swanson, S. A., ... & Richards, J. B. (2021). Strengthening the reporting of observational studies in epidemiology using Mendelian randomization: the STROBE-MR statement. Jama, 326(16), 1614-1621.

---

## 关键术语 {#key-terms}

孟德尔随机化、工具变量、双样本 MR、TwoSampleMR、多效性、MR-Egger、Wald 比值、F 统计量、OpenGWAS、STROBE-MR

---

## 参考文献 {#references}

- Sanderson, E., Glymour, M. M., Holmes, M. V., Kang, H., Morrison, J., Munafò, M. R., ... & Davey Smith, G. (2022). Mendelian randomization. Nature Reviews Methods Primers, 2(1), 1-21.
- Hemani, G., Zheng, J., Elsworth, B., Wade, K. H., Haberland, V., Baird, D., ... & Haycock, P. C. (2018). The MR-Base platform supports systematic causal inference across the human phenome. elife, 7, e34408.
- Zuckerkandl, E., & Villet, R. (1988). Concentration-affinity equivalence in gene regulation: convergence of genetic and environmental effects. Proceedings of the National Academy of Sciences, 85(13), 4784-4788.
- Skrivankova, V. W., Richmond, R. C., Woolf, B. A., Yarmolinsky, J., Davies, N. M., Swanson, S. A., ... & Richards, J. B. (2021). Strengthening the reporting of observational studies in epidemiology using Mendelian randomization: the STROBE-MR statement. Jama, 326(16), 1614-1621.
- Lawlor, D. A., Tilling, K., & Davey Smith, G. (2016). Triangulation in aetiological epidemiology. International Journal of Epidemiology, 45(6), 1866-1886.
- Munafò, M. R., & Davey Smith, G. (2018). Robust research needs many lines of evidence. Nature, 553, 399-401.

## 更正记录 {#correction}

- **2026-12-21 · A20** 在 Steiger 检验前提供样本量及两个相关系数。
- **2026-12-21 · A21** 检查 rsID、样本重叠、链方向歧义和外部患病率。
- **2026-12-21 · A47** 对异质性和 Egger 截距作谨慎解读。
- **2026-12-21 · A20, A21** 增加唯一 SNV 查询、重叠计数和带 P 值检查的患病率敏感性分析表。
- **2026-12-21** 调整空行以正确渲染 Markdown 列表。
- **2026-12-21** 说明 MR 专用输入、归档路径和本地验证。
- **2026-12-21** 避免说明文字进入目录并保留原链接。
- **2026-12-21** 从 GWAS Catalog 准备 BBJ T2D 数据，记录工具变量覆盖情况。
- **2026-12-21** 使 R 包导入和版本检查与 Notebook 保持一致，并列出压缩输入所需依赖。
- **2026-12-21** 链接本分析共用的数据参考页。
