---
module_id: 09_Gene_based_analysis
type: hands_on
title: Gene and gene-set analysis
prerequisites: [08_LDSC]
produces: [HDLC_chr3.magma.input.p.txt]
primary_script: 0_format.sh
tools: [magma]
concepts:
  - gene-based test
  - gene-set analysis
  - MAGMA
---

# Gene and gene-set analysis

---


**On this page**

[TOC]

---

## Preparation

!!! note "Required data and tools"

    - **Software: MAGMA** — install the binary and add to `PATH` ([Install MAGMA](#install-magma)).
    - **Reference: MAGMA resources** — gene locations, LD reference, optional MSigDB sets ([Download reference files](#download-reference-files)).
    - **Data: GWAS summary statistics** — per-chromosome SNP *p*-values (example: BBJ HDL-C from [08_LDSC](../08_LDSC/)).

---


### MAGMA Introduction

MAGMA is one of the most commonly used tools for gene-based and gene-set analysis. 

!!! info "Overview of MAGMA"
    <img width="700" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/3b0c887b-ead4-4146-ad01-c3693b9cff2f">


**Gene-level analysis** in MAGMA uses two models:

**1.Multiple linear principal components regression**

MAGMA employs a multiple linear principal components regression, and F test to obtain P values for genes.
The multiple linear principal components regression: 

$$
Y = \alpha_{0,g} + X_g \alpha_g + W \beta_g + \epsilon_g
$$

- $X_g$ : principal component matrix 
- $\alpha_g$ : genetic effects
- $W$ : covariate matrix
- $\beta_g$ : effects of covariates 

$X_g$ is obtained by first projecting the variant matrix of a gene onto its PC, and removing PCs with small eigenvalues.

!!! note
    The linear principal components regression model requires raw genotype data.

**2.SNP-wise models**

SNP-wise Mean: perform tests on mean SNP association

!!! note
    SNP-wise models use summary statistics and reference LD panel

**Gene-set analysis**

!!! quote
The competitive test compares genes inside each set with other genes in the analyzed universe. The bundled commands restrict inputs to chromosome 3. Their comparator is other analyzed chromosome 3 genes, and pathways may be severely truncated. For genome-wide inference rebuild annotation, SNP inputs and gene statistics across all intended chromosomes, match background and gene IDs, and adjust for the tested sets.

P values for each gene were converted to Z scores to perform gene-set level analysis.

$$
Z = \beta_{0,S} + S_S \beta_S + \epsilon
$$

- $S_S$ : indicator (if the gene is in a specified gene set)
- $\beta_S$ : difference in effects between genes in the specified set and genes outside the set.

---


### Install MAGMA

Download the appropriate release from the [MAGMA authors](https://cncr.nl/research/magma/). Review the [terms for your version](https://github.com/cadeleeuw/MAGMA), put the executable on your `PATH` and run `magma --version`.

### Download reference files

Use GRCh37 coordinates throughout. The [data reference](../docs/datasets.md#annotation-resources) records the gene table checksum.

1. Download the raw [NCBI37.3 gene locations](https://github.com/cadeleeuw/MAGMA/blob/main/auxiliary/NCBI37.3.gene.loc) to `~/tools/magma/NCBI37/NCBI37.3.gene.loc` or set `MAGMA_GENE_LOC` to an absolute file path. The checked release has 19,210 rows. The former chapter 19 copy had 19,427 rows, so results can differ.
2. Extract the [1000 Genomes East Asian panel](https://zenodo.org/records/24716621) with PLINK file prefix `~/tools/magma/g1000_eas/g1000_eas`.
3. For gene-set analysis, obtain the human Entrez GMT file from [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb/) and adjust the gene-set path for your release.

---

### Format input files
```
# From 09_Gene_based_analysis after preparing chapter 08 HDL-C
bash 0_format.sh
```

---

Use the chromosome 3 HapMap3 subset of [GCST90018736](https://www.ebi.ac.uk/gwas/studies/GCST90018736) from [chapter 08](../08_LDSC/#download-sample-summary-statistics). The formatter selects `SNP CHR POS P` by name and checks for unique rsIDs and raw probabilities in (0, 1]. The example uses the study total of 74,970. Coverage is limited to mapped markers, so gene results can differ from a full GWAS analysis.

### Annotate SNPs

```
bash 1_annotation.sh
```

!!! tip
    Usually, to capture the variants in the regulatory regions, we will add windows upstream and downstream of the genes with `--annotate window`. 
    
    For example, `--annotate window=35,10` set a 35 kilobase pair(kb) upstream and 10kb downstream window.

---



### Gene-based analysis
```
ref=~/tools/magma/g1000_eas/g1000_eas
magma \
	--bfile $ref \
	--pval ./HDLC_chr3.magma.input.p.txt N=74970 \
	--gene-annot HDLC_chr3.genes.annot \
	--out HDLC_chr3

```

---

### Gene-set level analysis

```
geneset=~/tools/magma/MSigDB/msigdb_v2022.1.Hs_files_to_download_locally/msigdb_v2022.1.Hs_GMTs/msigdb.v2022.1.Hs.entrez.gmt
magma \
	--gene-results HDLC_chr3.genes.raw \
	--set-annot "$geneset" \
	--out HDLC_chr3
```

---

## Sample script

Check the local reference and gene-set paths in each script. Prepare `08_LDSC/GCST90018736.HDLC.tsv.gz` first. Run from the repository root.

!!! example "Run MAGMA pipeline (after installing MAGMA and references)"
    ```bash
    cd 09_Gene_based_analysis
    bash 0_format.sh && bash 1_annotation.sh && \
        bash 2_gene_based_tests.sh && bash 3_gene_set_tests.sh
    ```

Scripts: `0_format.sh`, `1_annotation.sh`, `2_gene_based_tests.sh`, `3_gene_set_tests.sh`.

---

## Key terms

MAGMA, gene-based test, gene-set analysis, MSigDB

---

## References

- de Leeuw, Christiaan A., et al. "MAGMA: generalized gene-set analysis of GWAS data." PLoS computational biology 11.4 (2015): e1004219.

## Correction

- **2026-12-21 · A42** Defined the chromosome 3 competitive background.
- **2026-12-21 · B02** Repaired cross-chapter navigation in the source and site.
- **2026-12-21 · R02** Replaced the missing MAGMA wrapper with the four existing scripts.
- **2026-12-21 · B02** Use chapter directories in the repository and page links in the site export.
- **2026-12-21** Replaced the assumed column 11 transformation with named P values.
- **2026-12-21** Updated the HDL-C input, coverage and sample size for MAGMA.
- **2026-12-21** Aligned the gene-set path with the tutorial installation under the user's home directory.
- **2026-12-21** Linked the shared data reference for this analysis.
- **2026-12-21** Linked the authors’ reference files, documented the change in gene count and added an input check.
