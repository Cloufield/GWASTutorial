# 双样本孟德尔随机化（MR） {#two-sample-mr}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../TwoSampleMR/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


使用已安装 `TwoSampleMR`、`data.table` 和 `R.utils` 的 R 内核。最后一个包支持通过 `fread()` 读取压缩输入。

打开此 Notebook 前，先在 `16_mendelian_randomization/` 中运行 `bash download_sumstats.sh`。结局使用 [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706)，Catalog 中的效应等位基因为 `Allele2`。HapMap3 匹配可能排除部分工具变量。请报告保留数量，重新运行分析后再解读历史结果。

对照两个发布版本核实基因组版本、链方向、单位、样本重叠及等位基因定义。此例假设 BMI 效应对应 ALT，BBJ 对数优势对应 Allele2。若 SNPID 含坐标，先使用基因组版本匹配且考虑等位基因的映射表转为唯一 rsID。不可只用位置合并。检查匹配比例、回文变异标记和排除情况。使用 OpenGWAS 做东亚人群（EAS）LD 聚类需要配置访问权限。

对使用坐标或混合标识符的其他输入，将 `BBJ_RSID_MAP` 设为制表符分隔、列名为 `CHR POS Allele1 Allele2 rsID` 的常染色体表格路径。该表应根据同一基因组版本中已核实的正链参考数据建立。例如用 `bcftools query -i 'TYPE="snp" && N_ALT=1' -f '%CHROM\t%POS\t%REF\t%ALT\t%ID\n'` 从匹配的 dbSNP VCF 导出双等位 SNV，在首行添加五个列名。记录数据发布版本和基因组版本。运行前检查结局文件的两列等位基因及坐标。参考键由染色体、从 1 起算的位置和无序等位基因对构成。查表仅赋予 ID，保留 BBJ 效应方向。示例排除重复参考键、重复 rsID、重复结局键及冲突 ID，再报告协调前的重叠数。若所有 ID 均为 rsID，可直接排除重复 ID，无需映射表。


```r
library(data.table)
library(TwoSampleMR)
print(packageVersion("TwoSampleMR"))

```


```r
exp_raw <- fread("koges_bmi.txt.gz")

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


```r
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


```r
harmonized_data <- harmonise_data(clumped_exp, out_dat, action = 2)
print(with(harmonized_data, table(palindromic, ambiguous, mr_keep, useNA = "ifany")))
harmonized_data <- subset(harmonized_data, mr_keep)
stopifnot(nrow(harmonized_data) > 0)

```


```r
harmonized_data

```


```r
res <- mr(harmonized_data)

```


```r
res

```


```r
mr_heterogeneity(harmonized_data)

```


```r
mr_pleiotropy_test(harmonized_data)

```

历史结果中逆方差加权法（IVW）的 Q 为 706.6579，自由度为 27，提示显著异质性。检查影响较大的变异、LD、等位基因协调及工具变量有效性。Egger 截距的 P 值约为 0.248，不能排除多效性。得出因果结论前应使用逐一剔除分析和稳健估计方法重新评估。


```r
res_single <- mr_singlesnp(harmonized_data)

```


```r
res_single

```


```r
res_loo <- mr_leaveoneout(harmonized_data)
res_loo

```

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

```


```r
print(out)

```


```r
res <- mr(harmonized_data)
p1 <- mr_scatter_plot(res, harmonized_data)
p1[[1]]

```


```r
res_single <- mr_singlesnp(harmonized_data)
p2 <- mr_forest_plot(res_single)
p2[[1]]

```


```r
res_loo <- mr_leaveoneout(harmonized_data)
p3 <- mr_leaveoneout_plot(res_loo)
p3[[1]]

```


```r
res_single <- mr_singlesnp(harmonized_data)
p4 <- mr_funnel_plot(res_single)
p4[[1]]

```

## 更正记录 {#correction}

- **2026-12-21 · A20** 在 Steiger 检验前提供样本量及两个相关系数。
- **2026-12-21 · A21** 检查 rsID、样本重叠、链方向歧义和外部患病率。
- **2026-12-21 · A47** 对异质性和 Egger 截距作谨慎解读。
- **2026-12-21 · A67** 根据 Notebook 内核标明导出的 R 代码。
- **2026-12-21 · A20, A21** 增加唯一 SNV 查询、重叠计数和带 P 值检查的患病率敏感性分析表。
- **2026-12-21** 从 GWAS Catalog 准备 BBJ 2 型糖尿病数据，记录工具变量覆盖情况。
- **2026-12-21** 列出读取两个压缩输入所需的 R 包。
