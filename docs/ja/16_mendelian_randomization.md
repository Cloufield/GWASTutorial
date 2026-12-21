---
module_id: 16_mendelian_randomization
type: hands_on
title: メンデルランダム化の基礎
prerequisites: [06_Association_tests]
produces: [GCST90018706.T2D.tsv.gz, koges_bmi.txt.gz]
primary_script: download_sumstats.sh
tools: [twosamplemr, data.table, R.utils]
concepts:
  - Mendelian randomization
  - instrumental variable
  - two-sample MR
---

# メンデルランダム化 {#mendelian-randomization}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../16_mendelian_randomization/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## メンデルランダム化の基礎 {#mendelian-randomization-introduction}

!!! tip "ランダム化比較試験（RCT）と MR の比較"
    <img width="636" alt="ランダム化比較試験と MR の比較" src="https://user-images.githubusercontent.com/40289485/219572347-1ebc2f0a-3c9a-49a0-a058-638e4973873e.png">

---


## 基本となる仮定　遺伝子と環境の等価性 {#fundamental-assumption-gene-environment-equivalence}

（George Davey Smith「Mendelian Randomization」2024 年 4 月 25 日より引用）

メンデルランダム化（MR）の基本となる仮定に**遺伝子と環境の等価性**があります。MR は表現模写と遺伝模写の対比（Goldschmidt、Schmalhausen）を反映しています。あらゆる環境の効果を一つまたは複数の突然変異で再現できるという考え方です（Zuckerkandl と Villet、PNAS 1988）。

遺伝子と環境の等価性

- 状況ごとに妥当性を説明する必要があります。
- 遺伝的変異の影響を受ける生物学的過程に関わります。

BMI をアウトカムとするとき、次の曝露に関連する変異が等価性の仮定を満たすか考えてみましょう。

- 摂取カロリーの増加は、満たすと考えられます。
- 身体活動の水準も、満たすと考えられます。
- 片脚の喪失は BMI に大きな影響を与えますが、満たしません。
- 喫煙では満たす可能性がありますが、判断は複雑です。

!!! warning "トライアンギュレーション"
    MR だけで頑健な因果推論ができることはまれです。MR には固有の仮定があり、多面発現、集団の層別化、弱い操作変数などによるバイアスが結果に影響し得ます。解析前に、異なるバイアス構造をもつ他の疫学的手法（ランダム化比較試験、観察研究、負の対照など）で結果を補う計画を立てましょう。手法間で結果が一致すれば因果関係への確信が強まり、一致しなければ影響しているバイアスを探る手掛かりになります。

    参考文献　Lawlor ら（2016）[IJE](https://academic.oup.com/ije/article/45/6/1866/2930550)、Munafò と Davey Smith（2018）[Nature](https://www.nature.com/articles/d41586-018-01023-3)。

---


## 方法　操作変数（IV） {#methods-instrumental-variables-iv}

操作変数（IV）は、次の回帰式で曝露 X と相関し、誤差 $\epsilon$ とは相関しない変数と定義できます。

$$ Y = X\beta + \epsilon $$

- $Y$ はアウトカムです。
- $X$ は曝露です。
- $C$ は交絡因子です。

<img width="600" alt="操作変数、曝露、交絡因子、アウトカムの関係" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/63c25ce6-e086-4010-86bf-212818f2ac64">

---


## 操作変数の仮定 {#iv-assumptions}

!!! danger "主な仮定"
    |仮定|説明|
    |-|-|
    |**関連性**|操作変数は曝露と強く関連します（IV と X は独立ではありません）。|
    |**除外制約**|操作変数は曝露を通じてのみアウトカムに影響します（X と C を条件として IV は Y と独立です）。|
    |**独立性**|操作変数とアウトカムの間に交絡がありません（IV は C と独立です）。|
    |単調性|各変異はすべての人で同じ方向に曝露に影響します。|
    |同類交配がないこと|同類交配は MR にバイアスを生じさせることがあります。|

---


## 二段階最小二乗法（2SLS） {#two-stage-least-squares-2sls}

$$ X = \mu_1 + \beta_{IV} IV + \epsilon_1  $$

$$ Y = \mu_2 + \beta_{2SLS} \hat{X} + \epsilon_2 $$

---


## 2 標本 MR {#two-sample-mr}

2 標本 MR では、操作変数の曝露に対する遺伝的効果とアウトカムに対する効果を独立した別の標本で推定できます。GWAS 要約統計量の公開が進むにつれ、2 標本 MR の手法で MR の応用範囲も広がっています。

$$ \hat{\beta}_{X,Y} = {{\hat{\beta}_{IV,Y}}\over{\hat{\beta}_{IV,X}}} $$

!!! warning "注意点"
    2 標本 MR には重要な追加の仮定があります。

    **MR に用いる 2 標本は同じ母集団に由来します（操作変数の曝露に対する効果量が両標本で同じと仮定します）。**

    したがって通常は、祖先集団だけでなく背景要因も類似し、対象者が重複しないデータセットを用います。

---


## 操作変数の選択 {#iv-selection}

どの MR でも、弱い操作変数によるバイアスを避けるため、計画の早い段階で操作変数と曝露の関連を確認します。

最もよく使われるのが、操作変数と曝露の関連を検定する **F 統計量**です。

---

## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **ソフトウェア R**（4.1 以上）と **TwoSampleMR**（`remotes::install_github("MRCIEU/TwoSampleMR")`、[R パッケージ TwoSampleMR](#r-package-twosamplemr)）を使います。
    - **GWAS 要約統計量**　標本の重複しない曝露とアウトカムのデータを用います。実習では BBJ と KoGES を使います（[GWAS 要約統計量](#gwas-summary-statistics)）。
    - **環境設定 OpenGWAS API トークン**　`ieugwasr` の多くの問い合わせに必要です（[OPENGWAS API](#opengwas-api)）。

---

## サンプルスクリプト {#sample-script}

実習用の曝露とアウトカムの要約統計量をダウンロードします。

!!! example "要約統計量の取得"
    ```bash
    cd 16_mendelian_randomization
    bash download_sumstats.sh
    ```

[実習](#practice)に従い R で TwoSampleMR の解析を行います（[TwoSampleMR.ipynb](../TwoSampleMR.ipynb)）。

---

## 実習 {#practice}

最小構成の 2 標本 MR を体験します。R パッケージ [TwoSampleMR](https://mrcieu.github.io/TwoSampleMR/index.html) には GWAS 要約統計量の整形、クランピング、アレルの統一に便利な関数があります。

次のような代表的な MR 手法も利用できます。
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


### 逆分散重み付け法（固定効果） {#inverse-variance-weighted-fixed-effects}

真の効果は変異間で共通と仮定します。

i 番目の変異の効果の重み

$$W_i = {1 \over Var(\beta_i)}$$

効果量

$$\beta = {{\sum_{i=1}^N{w_i \beta_i}}\over{\sum_{i=1}^Nw_i}}$$

標準誤差（SE）

$$SE = {\sqrt{{1}\over{\sum_{i=1}^Nw_i}}}$$

---


### OPENGWAS API {#opengwas-api}
2024 年 5 月 1 日以降、OpenGWAS API の大半の問い合わせにユーザー認証が必要です。次の手順で利用します。

1.  [OPENGWAS API](https://api.opengwas.io/profile/) にログインし、トークンを生成します。
2.  .Renviron ファイルにトークンを次の形式で追加します。`OPENGWAS_JWT=<your_token>`
3.  R セッションを再起動します。
4.  `ieugwasr::get_opengwas_jwt()` を実行し、トークンが読み込まれていることを自分の環境で確認します。
5.  `user()` を実行してプロフィールが返れば、トークンは機能しています。

トークンはパスワードと同様に厳重に管理し、他人と共有しないでください。詳しくは [ieugwasr のガイド](https://mrcieu.github.io/ieugwasr/articles/guide.html#authentication)を参照してください。

---


### GWAS 要約統計量 {#gwas-summary-statistics}

2 標本 MR には、同じ祖先集団の独立した標本から得た曝露とアウトカムの要約統計量が必要です。

ここでは KoGES の BMI を曝露、日本の BBJ の T2D をアウトカムとします。推定値を解釈する前に、祖先集団や LD の違い、標本の重複の可能性を確認してください。

`16_mendelian_randomization/` で `bash download_sumstats.sh` を実行します。オフラインでは次の両方の入力を用意し、`bash download_sumstats.sh --offline` を実行します。

- **BBJ T2D** は [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706)（N = 177,415）を使います。[共有キャッシュ](datasets.md#gwas-summary-statistics)を準備します。補助スクリプトは HapMap3 の rsID でこの章に `GCST90018706.T2D.tsv.gz` を作成します。パネル固有の PRS や SMR のファイルをここにコピーしないでください。
- [KoGES BMI](datasets.md#gwas-summary-statistics) は `koges_bmi.txt.gz` として準備します。`rsids alt ref beta sebeta af pval` を確認し、ALT が効果アレルであることを確かめます。

補助スクリプトは列名と圧縮データを確認します。データ統一の前に提供元のメタデータでリリース、ゲノムビルド、鎖の向きを確認します。

---


### R パッケージ TwoSampleMR {#r-package-twosamplemr}

R 4.1 以降を使います。`fread()` 用に `data.table`、圧縮ファイルの入力用に `R.utils` を導入します。

```R
install.packages(c("remotes", "data.table", "R.utils"))
remotes::install_github("MRCIEU/TwoSampleMR")
```

---


### パッケージの読み込み {#loading-package}

```R
library(data.table)
library(TwoSampleMR)
print(packageVersion("TwoSampleMR"))
```

---


### 曝露の要約統計量の読み込み {#reading-exposure-sumstats}

```R
exp_raw <- fread("koges_bmi.txt.gz")

```

---


### 操作変数の抽出 {#extracting-instrumental-variables}

アウトカムは [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706) で、Catalog の効果アレルは `Allele2` です。HapMap3 との照合で操作変数が除外されることがあります。残った数を報告し、以前の結果を解釈する前に解析をやり直してください。

両リリースのビルド、鎖の向き、単位、標本重複、アレルの定義を確認します。この例では BMI の効果は ALT、BBJ の対数オッズは Allele2 に対する値とします。SNPID に座標が含まれる場合は、先にビルドとアレルの一致するマップで一意の rsID に対応付けます。位置だけで結合せず、一致率、回文型フラグ、除外例を確認します。OpenGWAS での EAS クランピングにはアクセス設定が必要です。

座標または複数の識別子が混在する別の入力を使う場合は、`BBJ_RSID_MAP` に `CHR POS Allele1 Allele2 rsID` の各列を持つタブ区切りの常染色体表を指定します。同じアセンブリの検証済み順鎖参照データから作成します。例えば対応する dbSNP VCF から `bcftools query -i 'TYPE="snp" && N_ALT=1' -f '%CHROM\t%POS\t%REF\t%ALT\t%ID\n'` で 2 アレルの SNV を出力し、冒頭に 5 列の名前を加えます。リリースとアセンブリを記録し、実行前にアウトカムファイルの両アレル列と座標を確認します。参照キーは染色体、1 始まりの位置、順序を問わないアレルペアです。検索は ID の付与だけに用い、BBJ の効果の向きは維持します。この例では参照キーと rsID の重複、アウトカムキーの重複、競合する ID を除き、データ統一前に重複数を報告します。すべて rsID の場合はマップを使わず重複 ID を除きます。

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


### アウトカム {#outcome}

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


### データの統一 {#harmonizing-data}

```R
harmonized_data <- harmonise_data(clumped_exp, out_dat, action = 2)
print(with(harmonized_data, table(palindromic, ambiguous, mr_keep, useNA = "ifany")))
harmonized_data <- subset(harmonized_data, mr_keep)
stopifnot(nrow(harmonized_data) > 0)
```

---


### MR 解析の実行 {#perform-mr-analysis}
以下の表と図は以前の実行例です。フィルタリングとアレルの統一後に再計算してください。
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
以前の IVW の Q は自由度 27 で 706.6579 と、顕著な異質性を示します。影響の大きな変異、LD、アレルの整合、操作変数の妥当性を確認します。Egger 切片の P 値が約 0.248 でも多面発現は否定できません。因果関係について結論を出す前に一つずつ除く解析や頑健な推定法で再評価します。

---



## 感度分析 {#sensitivity-analysis}

---


### 異質性 {#heterogeneity}

各変異から推定した x の y に対する因果効果に異質性があるか検定します。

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


### 水平多面発現 {#horizontal-pleiotropy}

MR-Egger の切片

```R
mr_pleiotropy_test(harmonized_data)
```

```text
id.exposure	id.outcome	outcome	exposure	egger_intercept	se	pval
<chr>	<chr>	<chr>	<chr>	<dbl>	<dbl>	<dbl>
9J8pv4	IyUv6b	outcome	exposure	-0.03603697	0.0305241	0.2484472
```

---


### 単一 SNP の MR と一つずつ除く MR {#single-snp-mr-and-leave-one-out-mr}

単一 SNP の MR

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

一つずつ除く MR（leave-one-out MR）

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


## 可視化 {#visualization}

---


### 散布図 {#scatter-plot}

各変異の曝露との関連（横軸）とアウトカムとの関連（縦軸）を描き、MR による関係を評価します。

```R
res <- mr(harmonized_data)
p1 <- mr_scatter_plot(res, harmonized_data)
p1[[1]]
```

![各変異と曝露・アウトカムの関連の散布図](https://user-images.githubusercontent.com/40289485/214480227-396f816f-e1e6-49a1-9f3e-2e43a9d03abf.png)

---



### 単一 SNP {#single-snp}

操作変数ごとの因果効果の推定値をフォレストプロットで示します。

```R
res_single <- mr_singlesnp(harmonized_data)
p2 <- mr_forest_plot(res_single)
p2[[1]]
```

![各操作変数の効果推定値のフォレストプロット](https://user-images.githubusercontent.com/40289485/214480253-6de266cf-2737-4d4f-b7fb-e889fea3ea4e.png)

---


### 一つずつ除く解析 {#leave-one-out}

各変異を順番に一つずつ除いたときの MR 推定値をフォレストプロットで示し、個々の変異の影響を評価します。

```R
res_loo <- mr_leaveoneout(harmonized_data)
p3 <- mr_leaveoneout_plot(res_loo)
p3[[1]]
```

![各変異を一つずつ除いた MR 効果のフォレストプロット](https://user-images.githubusercontent.com/40289485/214480292-5bc318a3-1d74-4f09-8b07-b8a3cc62d2e0.png)

---



### ファンネルプロット {#funnel-plot}

効果推定値と精度の関係を描き、出版バイアスや異質性の可能性を視覚的に評価します。

```R
res_single <- mr_singlesnp(harmonized_data)
p4 <- mr_funnel_plot(res_single)
p4[[1]]
```

![効果推定値と精度のファンネルプロット](https://user-images.githubusercontent.com/40289485/214480351-86288d44-52fb-416a-bdf4-2a4f4804e744.png)

---



## MR Steiger 方向性検定 {#mr-steiger-directionality-test}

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
print(out)
```

参考文献　Hemani, G., Tilling, K., & Davey Smith, G. (2017). Orienting the causal relationship between imprecisely measured traits using GWAS summary data. PLoS genetics, 13(11), e1007081.

---


## MR-Base（ウェブアプリ） {#mr-base-web-app}

[MR-Base ウェブアプリ](https://app.mrbase.org/)

---


## MR 用語辞典 {#mr-dictionary}

[MR Dictionary](https://mr-dictionary.mrcieu.ac.uk/) はメンデルランダム化研究の重要用語を定義・解説する資料です。遺伝学用語、MR の手法（1 標本・2 標本）、バイアスと限界、異質性の検出、関連ソフトウェアを網羅し、MR の用語や概念の理解に役立ちます。

---


## STROBE-MR {#strobe-mr}

MR の結果を報告する前に STROBE-MR チェックリストを確認してください。メンデルランダム化研究の報告で取り上げるべき 20 項目からなります。

- Skrivankova, V. W., Richmond, R. C., Woolf, B. A., Yarmolinsky, J., Davies, N. M., Swanson, S. A., ... & Richards, J. B. (2021). Strengthening the reporting of observational studies in epidemiology using Mendelian randomization: the STROBE-MR statement. Jama, 326(16), 1614-1621.

---

## 重要用語 {#key-terms}

メンデルランダム化、操作変数、2 標本 MR、TwoSampleMR、多面発現、MR-Egger、Wald 比、F 統計量、OpenGWAS、STROBE-MR

---

## 参考文献 {#references}

- Sanderson, E., Glymour, M. M., Holmes, M. V., Kang, H., Morrison, J., Munafò, M. R., ... & Davey Smith, G. (2022). Mendelian randomization. Nature Reviews Methods Primers, 2(1), 1-21.
- Hemani, G., Zheng, J., Elsworth, B., Wade, K. H., Haberland, V., Baird, D., ... & Haycock, P. C. (2018). The MR-Base platform supports systematic causal inference across the human phenome. elife, 7, e34408.
- Zuckerkandl, E., & Villet, R. (1988). Concentration-affinity equivalence in gene regulation: convergence of genetic and environmental effects. Proceedings of the National Academy of Sciences, 85(13), 4784-4788.
- Skrivankova, V. W., Richmond, R. C., Woolf, B. A., Yarmolinsky, J., Davies, N. M., Swanson, S. A., ... & Richards, J. B. (2021). Strengthening the reporting of observational studies in epidemiology using Mendelian randomization: the STROBE-MR statement. Jama, 326(16), 1614-1621.
- Lawlor, D. A., Tilling, K., & Davey Smith, G. (2016). Triangulation in aetiological epidemiology. International Journal of Epidemiology, 45(6), 1866-1886.
- Munafò, M. R., & Davey Smith, G. (2018). Robust research needs many lines of evidence. Nature, 553, 399-401.

## 訂正履歴 {#correction}

- **2026-12-21 · A20** Steiger 検定の前にサンプルサイズと両方の相関を指定しました。
- **2026-12-21 · A21** rsID、重複、鎖の曖昧さ、外部の有病率を確認しました。
- **2026-12-21 · A47** 異質性と Egger 切片を慎重に解釈しました。
- **2026-12-21 · A20, A21** 一意の SNV 検索、重複数、有病率による感度分析表と P 値の確認を追加しました。
- **2026-12-21** Markdown でリストを正しく表示するため空行を追加しました。
- **2026-12-21** MR 専用入力、アーカイブのパス、ローカルでの検証を記載しました。
- **2026-12-21** 説明文を目次から外し、元のリンクを維持しました。
- **2026-12-21** GWAS Catalog から BBJ T2D を準備し、操作変数の網羅範囲を記載しました。
- **2026-12-21** R のパッケージ読み込みとバージョン確認をノートブックに合わせ、圧縮入力に必要なパッケージを明記しました。
- **2026-12-21** 共通のデータ一覧にリンクしました。
