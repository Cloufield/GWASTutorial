# Two-sample MR

Use an R kernel with `TwoSampleMR`, `data.table` and `R.utils` installed. The last package supports reading compressed input with `fread()`.

Run `bash download_sumstats.sh` in `16_mendelian_randomization/` before opening this notebook. The outcome uses [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706) with `Allele2` as the Catalog effect allele. HapMap3 matching can exclude instruments. Report the number retained and rerun the analysis before interpreting the historical results.

Check build, strand, units, sample overlap and allele definitions against both releases. This example assumes BMI effects on ALT and BBJ log odds on Allele2. If SNPID contains coordinates, first use a build-matched allele-aware map to unique rsIDs. Do not join on position alone. Inspect the match fraction, palindrome flags and exclusions. EAS clumping via OpenGWAS requires configured access.

For alternative inputs with coordinate or mixed identifiers, set `BBJ_RSID_MAP` to a tab-delimited autosomal table with columns `CHR POS Allele1 Allele2 rsID`. Build it from a verified forward-strand reference on the same assembly. For example, export biallelic SNVs from a matching dbSNP VCF with `bcftools query -i 'TYPE="snp" && N_ALT=1' -f '%CHROM\t%POS\t%REF\t%ALT\t%ID\n'` and prepend the five column names. Record the release and assembly. Check both allele columns and coordinates in the outcome file before running. A reference key uses chromosome, 1-based position and the unordered allele pair. This lookup assigns IDs only. It preserves BBJ effect direction. The example excludes repeated reference keys and rsIDs, repeated outcome keys and conflicting IDs, then reports overlap before harmonisation. If all IDs are rsIDs, the direct path excludes repeated IDs without a map.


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

The historical IVW Q of 706.6579 on 27 df indicates marked heterogeneity. Inspect influential variants, LD, harmonization and instrument validity. An Egger intercept P near 0.248 cannot exclude pleiotropy. Reassess with leave-one-out and robust estimators before drawing a causal conclusion.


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

Set `T2D_POPULATION_PREVALENCE` using an external population estimate matched to the target and document its source. Pass several plausible fractions as a comma-separated string to compare results across K. The code uses the overall case fraction as an approximation for each SNP. Report each K and its source. The BBJ case fraction 45,383/177,415 is an ascertainment statistic. Verify these counts against the release and use variant-specific counts where available. Steiger compares explained variance and is sensitive to measurement error. An unavailable P value cannot establish direction.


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

## Correction

- **2026-12-21 · A20** Supplied sample sizes and both correlations before Steiger testing.
- **2026-12-21 · A21** Checked rsIDs, overlap, strand ambiguity and external prevalence.
- **2026-12-21 · A47** Interpreted heterogeneity and the Egger intercept cautiously.
- **2026-12-21 · A67** Used the notebook kernel to label exported R code.
- **2026-12-21 · A20, A21** Added a unique SNV lookup, overlap counts and a prevalence sensitivity table with P-value checks.
- **2026-12-21** Prepared BBJ T2D from the GWAS Catalog and documented instrument coverage.
- **2026-12-21** Listed the R packages needed to read both compressed inputs.
