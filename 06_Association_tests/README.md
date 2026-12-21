---
module_id: 06_Association_tests
type: hands_on
title: Association test
prerequisites: [04_Data_QC, 05_PCA, 01_Dataset]
produces: [1kgeas.B1.glm.firth]
primary_script: run_association_test.sh
tools: [plink2]
concepts:
  - genome-wide association study
  - logistic regression
  - genomic control
---

# Association test

---


**On this page**

[TOC]

---


## Overview

<img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/1e4ab229-6f5a-44a0-9850-81244944b969">

---


## Genetic models

To test the association between a phenotype and genotypes, we need to group the genotypes based on genetic models.

There are three basic genetic models:

- Additive model (ADD)
- Dominant model (DOM)
- Recessive model (REC)

!!! info "Three genetic models"
    For example, suppose we have a biallelic SNP whose reference allele is A and the alternative allele is G.
    
    There are three possible genotypes for this SNP: AA, AG, and GG.
    
    This table shows how we group different genotypes under each genetic model for association tests using linear or logistic regressions.
    
    |Genetic models|AA|AG|GG|
    |-|-|-|-|
    |Additive model|0|1|2|
    |Dominant model|0|1|1|
    |Recessive model|0|0|1|

!!! info "Contingency table and non-parametric tests" 
    A simple way to test association is to use the 2x2 or 2x3 contingency table. For dominant and recessive models,  Chi-square tests are performed using the 2x2 table. For the additive model, Cochran-Armitage trend tests are performed for the 2x3 table. However, the non-parametric tests do not adjust for the bias caused by other covariates like sex, age and so forth.
    
    <img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/f2b0f941-9405-4ebe-8e89-aef608eb9bb1">

---


## Association testing basics

For quantitative traits, we can employ a simple linear regression model to test associations:

$$ 
y = G\beta_G + X\beta_X + e
$$

- $G$ is the genotype matrix.
- $\beta_G$ is the effect size for variants.
- $X$ and $\beta_X$ are covariates and their effects.
- $e$ is the error term.

!!! info "Interpretation of linear regression"
    <img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/d5092f82-c5b5-4f08-873e-c2942955e634">


For binary traits write $Y_i \mid G_i,X_i \sim \mathrm{Bernoulli}(p_i)$ with

$$
\log\frac{p_i}{1-p_i}=\alpha+G_i\beta_G+X_i^\top\beta_X.
$$

The conditional variance is $p_i(1-p_i)$. Each additional counted allele multiplies the conditional odds by $\exp(\beta_G)$.

!!! info "Linear regression and logistic regression"
    <img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/1b902ad6-db06-44f7-9215-43b13a1a4fea">

---


## Preparation

!!! note "Required data and tools"

    - **Data: Genotype (PLINK binary)** (`sample_data.clean`) — from [04_Data_QC](../04_Data_QC/).
    - **Data: Phenotype** (`01_Dataset/1kgeas_binary.txt`) — `FID`, `IID`, trait column `B1`; see [01_Dataset](../01_Dataset/).
    - **Data: Covariates** (`05_PCA/plink_results_projected.sscore`) — projected PCs from [05_PCA](../05_PCA/).
    - **Software: PLINK 2** (`plink2`) — `--glm` association tests; install via [04_Data_QC — Preparation](../04_Data_QC/#preparation).

!!! example "Phenotype and covariate files"

    Phenotype file for a simulated binary trait; B1 is the phenotype name; 1 means the control, 2 means the case.
    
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
    Projected scores (historical excerpt). Select PC1_AVG through PC5_AVG by name.
    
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

## Sample script

After [PCA](../05_PCA/#sample-script), run the full script from the repository root. For the manual alternative, enter `06_Association_tests` first.

!!! example "Run the full pipeline"
    ```bash
    bash 06_Association_tests/run_association_test.sh
    ```

Check the reported `ERRCODE` counts before opening `06_Association_tests/1kgeas.B1.glm.firth` in [Visualization](../docs/Visualization.md#preparation).

!!! example "Manual alternative in 06_Association_tests"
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

## Association tests using PLINK

Please check https://www.cog-genomics.org/plink/2.0/assoc for more details.

We will perform logistic regression with firth correction for a simulated binary trait under the additive model using the 1KG East Asian individuals.

!!! note "Unrelated individuals"
    `--keep` reapplies the KING cutoff list. Check retained IDs and phenotype counts in the log. A kinship cutoff limits close relatedness without guaranteeing independence.

!!! note "Firth correction"
    Adding a penalty term to the log-likelihood function when fitting the logistic model results in less bias. 
    
    The penalized log-likelihood function is:
    
    $$
    L^*(\beta) = L(\beta) + \frac{1}{2} \log |I(\beta)|
    $$
    
    where $L(\beta)$ is the standard log-likelihood function and $I(\beta)$ is the Fisher information matrix.
    
    Reference: Firth, David. "Bias reduction of maximum likelihood estimates." Biometrika 80.1 (1993): 27-38.

!!! note "Quantitative traits"
    For quantitative traits, linear regressions will be performed and in this case, we do not need to add `firth` (since Firth correction is not applicable). 


!!! warning "Check fit failures before interpreting loci"
    The following 2023 log, rows and plots describe the frozen run. In the chapter 12 archive, 220,793 of 1,128,732 tests failed to converge (19.56%), including simulated causal variant `2:55620927:G:A`. A missing test cannot support a null conclusion. Summarize `ERRCODE` and `OBS_CT`, inspect sparse cells, separation, covariate scaling and precision, then compare fits using full precision. Report which tests contributed to plots and downstream analyses.

    The updated script selects PCs by name, reapplies the sample list and uses standard Firth fitting. Check your PLINK version and output header. Treat its results as a new run.

    In a rerun with PLINK 2.0.0-b.1.4 M1, 498 people had valid phenotypes. All 1,128,732 tested markers returned ERRCODE `.` and 62 met the genome-wide threshold. Four of five simulated markers were tested, including the previously failed chromosome 2 variant. Marker `8:97094292:C:T` was below the 1% frequency threshold. Counts refer to variants, not independent loci. Version, PCs and fitting options changed together, so this comparison cannot isolate a cause.

!!! example "Historical log"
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

Let's check the first lines of the output:

!!! example "Association test results"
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

!!! info "Usually, other options are added to enhance the sumstats"

    * --keep xxx/kiso2021/for_plink2/unrelated.sample.id	# Because the standard linear regression does not account for the relatedness, the kinship-pruned samples in last steps are suggested.
    * --mach-r2-filter 0.7 2.0	# It allows to use only the variants passed an (MaCH)Rsq filter.  NOTE: when pgen file is used, the upper boundary should be 2.
    * --glm **cols=+a1freq,+machr2** firth-fallback **omit-ref**	# The `cols=` requests the following columns in the sumstats: here are allele1 frequency and (MaCH)Rsq, `firth-fallback` will test the common variants without firth correction, which could improve the speed, `omit-ref` will force the ALT==A1==effect allele, otherwise the minor allele would be tested (see the above result, which ALT may not equal A1).
    * --covar-variance-standardize	# To normalize the covariates which may be at a huge scale, like AGE**AGE.
    * --covar-name AGE SEX PC1-PC20	# Instead of setting the index of columns, directly specify the column name.



## Genomic control 

Genomic control (GC) is a basic method for controlling for confounding factors including population stratification.
  
We will calculate the genomic control factor (lambda GC) to evaluate the inflation. The genomic control factor is calculated by dividing the **median of observed Chi square statistics** by the **median of Chi square distribution with the degree of freedom being 1** (which is approximately 0.455).

$$ 
\lambda_{GC} = {median(\chi^{2}_{observed}) \over median(\chi^{2}_1)} 
$$

Then, we can use the genomic control factor to correct observed Chi square statistics.

$$ 
\chi^{2}_{corrected} = {\chi^{2}_{observed} \over \lambda_{GC}} 
$$

Genomic inflation is based on the idea that most of the variants are not associated, thus no deviation between the observed and expected Chi square distribution, except the spikes at the end. However, if the trait is highly polygenic, this assumption may be violated.

Reference: Devlin, B., & Roeder, K. (1999). Genomic control for association studies. Biometrics, 55(4), 997-1004.

## Genome-wide significance threshold

In genome-wide association studies, we test millions of genetic variants for association with a trait. This creates a multiple testing problem: when performing many statistical tests, the probability of observing at least one false positive increases with the number of tests performed.

Bonferroni controls family-wise error by dividing the nominal level by the number of tests in the family, even if they are dependent.

$$ 
\alpha_{adjusted} = \frac{\alpha}{n}
$$

where $n$ counts the tests in that family.

!!! info "Why 5 × 10⁻⁸?"

    The genome-wide significance threshold of **P < 5 × 10⁻⁸** (or 5e-8) is widely used in GWAS. This threshold is based on:
    
    1. **Bonferroni correction**: Starting with α = 0.05 and dividing by approximately 1,000,000 independent tests:
       $$
       \alpha_{adjusted} = \frac{0.05}{1,000,000} = 5 \times 10^{-8}
       $$
    
    2. **Independent tests**: Although modern GWAS can test millions of variants, not all are independent due to linkage disequilibrium (LD). The number of independent tests is estimated to be around 1 million based on the effective number of independent variants in the human genome. This estimate was originally derived from analyses of the HapMap3 reference panel, which characterized patterns of LD across diverse populations.
    
    3. **Historical convention**: This threshold was established in early GWAS studies and has become the standard in the field.

!!! note "Multiple testing correction methods"
    
    While Bonferroni correction is conservative and widely used, other methods exist:
    
    - **False Discovery Rate (FDR)**: Controls the expected proportion of false positives among rejected hypotheses (e.g., Benjamini-Hochberg procedure).
    - **Permutation-based methods**: Empirically determine the significance threshold by permuting phenotypes.
    - **Effective number of tests**: Adjusts for LD structure to estimate the true number of independent tests (e.g., using spectral decomposition of the LD matrix).
    
    However, **P < 5 × 10⁻⁸** remains the gold standard for declaring genome-wide significance in GWAS.

!!! warning "Suggestive significance"
    
    Variants with P values between 1 × 10⁻⁵ and 5 × 10⁻⁸ are sometimes considered "suggestive" associations. These may warrant replication in independent cohorts but should not be considered definitively associated without further validation.

## Significant loci

Please check [Visualization using gwaslab](../docs/Visualization.md)

Examples of significant signals among successful historical tests ($P < 5 × 10^{-8}$). These are selected markers and may tag untested causal variants.
```
SNPID	CHR	POS	EA	NEA	EAF	SE	Z	P	OR	N	STATUS	REF	ALT
1:167562605:G:A	1	167562605	A	G	0.391481	0.159645	7.69462	1.419150e-14	3.415780	493	9999999	G	A
2:55513738:C:T	2	55513738	C	T	0.376008	0.153159	-7.96244	1.686760e-15	0.295373	496	9999999	C	T
7:134368632:T:G	7	134368632	G	T	0.138105	0.225526	6.89025	5.569440e-12	4.730010	496	9999999	T	G
20:42758834:T:C	20	42758834	T	C	0.227273	0.184323	-7.76902	7.909780e-15	0.238829	495	9999999	T	C
```

!!! warning
    This is just to show the analysis pipeline and data format. The trait was simulated under an unreal condition (effect sizes are extremely large) so the result is meaningless here.   

!!! info "Allele frequency and Effect size"
    <img width="700" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/d5133405-290c-4436-b61e-60f8a750f194">



## Visualization

To visualize the sumstats, we will create the Manhattan plot, QQ plot and regional plot.

See [Visualization with GWASLab](../docs/Visualization.md#preparation) for setup and code.

![image](https://github.com/Cloufield/GWASTutorial/assets/40289485/40ad5aff-5ac5-4cd0-b9c2-077c0ce20e46)


### Manhattan plot

Manhattan plot is the most classic visualization of GWAS summary statistics. It is a form of scatter plot. Each dot represents the test result for a variant. variants are sorted by their genome coordinates and are aligned along the X axis. Y axis shows the -log10(P value) for tests of variants in GWAS. 

!!! note
    This kind of plot was named after Manhattan in New York City since it resembles the Manhattan skyline.   

!!! info "A real Manhattan plot"
    <img width="686" alt="image" src="https://user-images.githubusercontent.com/40289485/209780549-54a24fdd-485b-4875-8f40-d6812eb644fe.png">
    I took this photo in 2020 just before the COVID-19 pandemic. It was a cloudy and misty day. Those birds formed a significance threshold line. And the skyscrapers above that line resembled the significant signals in your GWAS.  I believe you could easily get how the GWAS Manhattan plot was named. 

Data we need from sumstats to create Manhattan plots:

- Chromosome 
- Basepair position
- P value or -log10(P)

!!! tips "Steps to create Manhattan plot"
    
    1. sort the variants by genome coordinates.
    2. map the genome coordinates of variants to the x axis.
    3. convert P value to -log10(P).
    4. create the scatter plot.

### Quantile-quantile plot

Quantile-quantile plot (also known as Q-Q plot), is commonly used to compare an observed distribution with its expected distribution. For a specific point (x,y) on Q-Q plot, its y coordinate corresponds to one of the quantiles of the observed distribution, while its x coordinate corresponds to the same quantile of the expected distribution.

Quantile-quantile plot is used to check if there is any significant inflation in P value distribution, which usually indicates population stratification or cryptic relatedness. 

Data we need from sumstats to create the Q-Q plot:

- P value or -log10(P)

!!! tips "Steps to create Q-Q plot"
    
    Suppose we have `n` variants in our sumstats,
    
    1. convert the `n` P value to -log10(P).
    2. sort the -log10(P) values in ascending order.
    3. get `n` numbers from `(0,1)` with equal intervals.
    4. convert the `n` numbers to -log10(P) and sort in ascending order.
    5. create scatter plot using the sorted -log10(P) of sumstats as Y and sorted -log10(P) we generated as X.

!!! note 
    The expected distribution of P value is a Uniform distribution from 0 to 1.

    $$P_{expected} \sim U(0,1)$$

### Regional plot

Manhattan plot is very useful to check the overview of our sumstats. But if we want to check a specific genomic locus, we need a plot with finer resolution. This kind of plot is called a regional plot. It is basically the Manhattan plot of only a small region on the genome, with points colored by its LD r2 with the lead variant in this region.

Such a plot is especially helpful to understand the signal and loci, e.g., LD structure, independent signals, and genes.

The regional plot for the loci of 2:55513738:C:T. 

Please check [Visualization using gwaslab](../docs/Visualization.md)

![image](https://github.com/Cloufield/GWASTutorial/assets/40289485/2aacd0b4-4a4a-485b-97bd-8548679f19e0)


### GWAS-SSF

To standardize the format of GWAS summary statistics for sharing, GWAS-SSF format was proposed in 2022. This format is now used as the standard format for GWAS Catalog.

GWAS-SSF consists of :

1. a tab-separated data file with well-defined fields (shown in the following figure)
2. an accompanying metadata file describing the study (such as sample ancestry, genotyping method, md5sum, and so forth)

!!! example "Schematic representation of GWAS-SSF data file"
    <img width="800" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/9c6526ec-0742-426a-83e5-8134e37078c2">

!!! quote "GWAS-SSF"
    Hayhurst, J., Buniello, A., Harris, L., Mosaku, A., Chang, C., Gignoux, C. R., ... & Barroso, I. (2022). A community driven GWAS summary statistics standard. bioRxiv, 2022-07.

For details, please check:

- [https://github.com/EBISPOT/gwas-summary-statistics-standard](https://github.com/EBISPOT/gwas-summary-statistics-standard)
- [https://www.ebi.ac.uk/gwas/docs/summary-statistics-format](https://www.ebi.ac.uk/gwas/docs/summary-statistics-format)

## Key terms

Genetic model, additive model, dominant model, recessive model, linear regression, logistic regression, covariate, principal component, PLINK 2, Firth correction, unrelated sample, kinship, MAF, genomic control, lambda GC, genome-wide significance, Bonferroni correction, family-wise error rate (FWER), false discovery rate (FDR), multiple testing, Manhattan plot, quantile-quantile plot, regional plot, GWAS summary statistics, GWAS-SSF, linkage disequilibrium (LD), odds ratio, effect allele

---

## References

- (**PLINK / PLINK 2**) Chang, C. C., Chow, C. C., Tellier, L. C., Vattikuti, S., Purcell, S. M., & Lee, J. J. (2015). Second-generation PLINK: rising to the challenge of larger and richer datasets. *GigaScience*, 4, s13742-015-0047-8. https://doi.org/10.1186/s13742-015-0047-8 — software and association testing options: https://www.cog-genomics.org/plink/2.0/
- (**Cochran–Armitage trend test**) Armitage, P. (1955). Tests for linear trends in proportions and frequencies. *Biometrics*, 11(3), 375–386. https://doi.org/10.2307/3001775
- (**Firth logistic regression**) Firth, D. (1993). Bias reduction of maximum likelihood estimates. *Biometrika*, 80(1), 27–38. https://doi.org/10.1093/biomet/80.1.27
- (**Genomic control**) Devlin, B., & Roeder, K. (1999). Genomic control for association studies. *Biometrics*, 55(4), 997–1004. https://doi.org/10.1111/j.0006-341X.1999.00997.x
- (**Multiple testing burden / effective number of tests**) Pe'er, I., Yelensky, R., Altshuler, D., & Daly, M. J. (2008). Estimation of the multiple testing burden for genomewide association studies of nearly all common variants. *Genetic Epidemiology*, 32(4), 381–385. https://doi.org/10.1002/gepi.20303
- (**False discovery rate**) Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B (Methodological)*, 57(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
- (**GWAS-SSF**) Hayhurst, J. D., Buniello, A., Harris, L. W., Mosaku, A., Chang, C., Gignoux, C. R., … Barroso, I. (2022). A community driven GWAS summary statistics standard. *bioRxiv*. https://doi.org/10.1101/2022.07.15.500230 — specification: https://github.com/EBISPOT/gwas-summary-statistics-standard

## Correction

- **2026-12-21 · A06** Restricted association to the KING list and documented projection separately.
- **2026-12-21 · A07** Specified Bernoulli sampling and the conditional log odds.
- **2026-12-21 · A08** Selected PC1 through PC5 by header name.
- **2026-12-21 · A09** Counted failed fits and distinguished the archive from new analyses.
- **2026-12-21 · B02** Repaired cross-chapter navigation in the source and site.
- **2026-12-21 · B02** Use chapter directories in the repository and page links in the site export.
- **2026-12-21** Kept the wrapper in the repository root and linked its output to the plotting instructions.
