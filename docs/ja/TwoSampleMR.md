# 2 標本 MR {#two-sample-mr}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../TwoSampleMR/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


`TwoSampleMR`、`data.table`、`R.utils` を導入した R カーネルを使います。最後のパッケージで `fread()` による圧縮ファイルの読み込みが可能になります。

このノートブックを開く前に `16_mendelian_randomization/` で `bash download_sumstats.sh` を実行します。アウトカムは [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706) で、Catalog の効果アレルは `Allele2` です。HapMap3 との照合で操作変数が除外されることがあります。残った数を報告し、以前の結果を解釈する前に解析をやり直してください。

両リリースのビルド、鎖の向き、単位、標本重複、アレルの定義を確認します。この例では BMI の効果は ALT、BBJ の対数オッズは Allele2 に対する値とします。SNPID に座標が含まれる場合は、先にビルドとアレルの一致するマップで一意の rsID に対応付けます。位置だけで結合せず、一致率、回文型フラグ、除外例を確認します。OpenGWAS での EAS クランピングにはアクセス設定が必要です。

座標または複数の識別子が混在する別の入力を使う場合は、`BBJ_RSID_MAP` に `CHR POS Allele1 Allele2 rsID` の各列を持つタブ区切りの常染色体表を指定します。同じアセンブリの検証済み順鎖参照データから作成します。例えば対応する dbSNP VCF から `bcftools query -i 'TYPE="snp" && N_ALT=1' -f '%CHROM\t%POS\t%REF\t%ALT\t%ID\n'` で 2 アレルの SNV を出力し、冒頭に 5 列の名前を加えます。リリースとアセンブリを記録し、実行前にアウトカムファイルの両アレル列と座標を確認します。参照キーは染色体、1 始まりの位置、順序を問わないアレルペアです。検索は ID の付与だけに用い、BBJ の効果の向きは維持します。この例では参照キーと rsID の重複、アウトカムキーの重複、競合する ID を除き、データ統一前に重複数を報告します。すべて rsID の場合はマップを使わず重複 ID を除きます。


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

以前の IVW の Q は自由度 27 で 706.6579 と、顕著な異質性を示します。影響の大きな変異、LD、アレルの整合、操作変数の妥当性を確認します。Egger 切片の P 値が約 0.248 でも多面発現は否定できません。因果関係について結論を出す前に一つずつ除く解析や頑健な推定法で再評価します。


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

対象に対応する外部の集団推定値で `T2D_POPULATION_PREVALENCE` を設定し、出典を記録します。妥当な割合を複数、カンマ区切りの文字列で渡し、K ごとの結果を比較します。コードでは各 SNP の症例割合を全体の割合で近似します。各 K と出典を報告してください。BBJ の症例割合 45,383/177,415 は標本抽出の結果です。リリースで人数を確認し、可能なら変異ごとの人数を使います。Steiger 検定は説明分散を比較し、測定誤差の影響を受けやすい手法です。P 値が得られなければ方向は判断できません。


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

## 訂正履歴 {#correction}

- **2026-12-21 · A20** Steiger 検定の前にサンプルサイズと両方の相関を指定しました。
- **2026-12-21 · A21** rsID、重複、鎖の曖昧さ、外部の有病率を確認しました。
- **2026-12-21 · A47** 異質性と Egger 切片を慎重に解釈しました。
- **2026-12-21 · A67** ノートブックのカーネルに合わせて出力した R コードの言語を表示しました。
- **2026-12-21 · A20, A21** 一意の SNV 検索、重複数、有病率による感度分析表と P 値の確認を追加しました。
- **2026-12-21** GWAS Catalog から BBJ T2D を準備し、操作変数の網羅範囲を記載しました。
- **2026-12-21** 二つの圧縮入力に必要な R パッケージを記載しました。
