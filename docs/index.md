# GWASTutorial

<a href="https://sites.google.com/edu.k.u-tokyo.ac.jp/kamatanilab/"><img width="400" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/3a188b0f-b693-4cd1-819f-50c4e9ebf816" style="float: left; margin-right: 20px; margin-bottom: 10px;"></a>


This tutorial provides hands-on training in Complex Trait Genomics for the course `Basic Seminar II` at [The Laboratory of Complex Trait Genomics](https://sites.google.com/edu.k.u-tokyo.ac.jp/kamatanilab/), University of Tokyo. See [About](99_About.md) for details. Questions or suggestions? Please use the [Issue section](https://github.com/Cloufield/GWASTutorial/issues).

---

<div class="gwas-intro" markdown="1">
<div markdown="1">

## What is GWAS?

A Genome-Wide Association Study (GWAS) is a research approach that investigates the **association** between **genetic variants** (typically SNPs) and **traits** across the entire genome to discover genetic factors that contribute to complex traits and diseases.

[![GWAS word cloud](images/wordcloud.png)](images/wordcloud.png)

</div>
<div markdown="1">

## Why Study GWAS and Statistical Genetics?

GWAS and statistical genetics are revolutionizing our understanding of human biology and medicine. These fields are fundamental to modern genetics research, enabling the discovery of genetic risk factors for common diseases, uncovering biological mechanisms, advancing personalized medicine through polygenic risk prediction, and identifying novel drug targets.

As genetic datasets grow exponentially and precision medicine gains widespread adoption, expertise in GWAS and statistical genetics is increasingly essential for researchers across genomics, medicine, public health, and biotechnology.

</div>
<div markdown="1">

## Why Learn GWAS in the Era of AI?

AI can automate many aspects of genetic analysis. A solid foundation in GWAS and statistical genetics helps you critically evaluate AI-generated results and understand the limitations of existing methods.

These insights can also inspire the development of new AI approaches, from improving individual methods to exploring end-to-end models that could potentially replace entire statistical genetics workflows.

</div>
</div>

---

## Study Aim

This tutorial aims to provide comprehensive, hands-on training in genome-wide association studies (GWAS) and complex trait genomics. Through practical exercises and detailed explanations, students will learn to:

- Understand the fundamental concepts and methodologies of GWAS
- Perform data quality control, association testing
- Interpret and visualize GWAS results
- Apply post-GWAS analyses including heritability estimation, fine-mapping, and polygenic risk scoring
- Develop proficiency in the computational tools and statistical methods essential for modern genetic research

**Your first GWAS** · [Setup](80_miniconda.md#first-gwas) → [Sample data](01_Dataset.md#download) → [QC](04_Data_QC.md#sample-script) → [PCA](05_PCA.md#sample-script) → [Association](06_Association_tests.md#sample-script) → [Visualization](Visualization.md)

---


## Contents

<div class="gwas-map" role="navigation" aria-label="GWAS tutorial map" markdown="1">

[Command Line Basics](02_Linux_basics.md)

<div markdown="1">

**[Pre-GWAS](#pre-gwas)**

- [Data QC](04_Data_QC.md)
- [PCA](05_PCA.md)
- [Phasing](Phasing.md)
- [Imputation](Imputation.md)

</div>
<div markdown="1">

**[GWAS](#gwas)**

- [Linear Model](06_Association_tests.md#association-testing-basics)
- [Visualization](Visualization.md)
- [Linear Mixed Model](33_linear_mixed_model.md)
- [Whole Genome Regression](32_whole_genome_regression.md)

</div>
<div markdown="1">

**[Post-GWAS](#post-gwas)**

- [LD score regression](08_LDSC.md)
- [Colocalization](17_colocalization.md)
- [Fine-mapping](12_fine_mapping.md)
- [PRS](10_PRS.md)

</div>

[GWAS-related Topics](#topics)

</div>

<div class="course-index" markdown="1">

### Home

- [Introduction](00_Introduction.md)<br>Essential background knowledge for understanding genome-wide association studies (GWAS) and complex trait genomics.
- [Datasets & Reference Panels](datasets.md)<br>Find GWAS summary statistics, LD panels, genome builds and verified downloads by chapter.

### Command Line Tools - Linux

- [Linux command line basics](02_Linux_basics.md)<br>For those who haven't used the command line, we will first introduce the basics of the Linux system and commonly used commands.

### Pre-GWAS

- [1000 Genomes Project](40_1000_genome_project.md)<br>Comprehensive catalog of human genetic variation providing reference data for GWAS and imputation.
- [Sample Dataset](01_Dataset.md)<br>Sample dataset of 504 East Asian individuals from 1000 Genomes Project for tutorial exercises.
- [Data formats](03_Data_formats.md)<br>Before any analysis, the first thing is always to get familiar with your data. In this section, we will introduce some basic formats used to store sequence, genotype and dosage data.
- [Data QC](04_Data_QC.md)<br>Usually the raw genotype data is "dirty". This means that there are usually errors, invalid or missing values. In this section, we will learn how to perform quality control for the raw genotype data using PLINK.
- [Principal component analysis (PCA)](05_PCA.md)<br>In this section, we will cover how to perform Principal Component Analysis (PCA) to analyze the population structure.
- [Phasing](Phasing.md)<br>Determining the haplotypes (parental chromosome origin) of genetic variants.
- [Imputation](Imputation.md)<br>Predicting ungenotyped variants using reference panels and LD patterns.

### GWAS

- [Association tests](06_Association_tests.md)<br>After QC, we will perform the very first association tests for a simulated binary trait (case-control trait) with a logistic regression model using PLINK.
- [Visualization](Visualization.md)<br>To visualize the summary statistics generated from association tests, we will use a python package called gwaslab to create Manhattan plots, Quantile-Quantile plots and Regional plots.
- [Linear mixed model (LMM)](33_linear_mixed_model.md)<br>Statistical framework to account for population structure, cryptic relatedness, and confounding in GWAS.
- [Nonlinear models in GWAS](43_nonlinear_gwas.md)<br>How genetic interactions and set-based tests capture nonlinear effects.
- [Whole genome regression by REGENIE](32_whole_genome_regression.md)<br>Computationally efficient whole-genome regression method for large-scale GWAS with multiple phenotypes.
- [Rare variant association tests](34_rare_variant.md)<br>Methods for testing associations of rare variants by aggregating information across variants in genes or regions.
- [Saddlepoint approximation (SAIGE)](35_saddlepoint_approximation.md)<br>Accurate p-value calculation for binary traits with unbalanced case-control ratios using saddlepoint approximation.

### Post-GWAS

- [Variant Annotation by ANNOVAR/VEP](07_Annotation.md)<br>Annotating genetic variants with functional information including gene location, consequence, and population frequency.
- [SNP-Heritability estimation by GCTA-GREML](14_gcta_greml.md)<br>Estimating the proportion of phenotypic variance explained by all SNPs using linear mixed models.
- [LD score regression (univariate, cross-trait and partitioned) by LDSC](08_LDSC.md)<br>Method to estimate heritability, genetic correlation, and cell-type specificity from GWAS summary statistics.
- [Gene / Gene-set analysis by MAGMA](09_Gene_based_analysis.md)<br>Testing associations at the gene and gene-set level by aggregating variant-level signals within genes.
- [Fine-mapping by SUSIE](12_fine_mapping.md)<br>Identifying the most likely causal variant(s) within a genomic region showing significant association.
- [Meta-analysis](11_meta_analysis.md)<br>Combining evidence from multiple GWAS studies to increase statistical power and improve effect size estimation.
- [Polygenic risk scores](10_PRS.md)<br>Calculating genetic risk scores by summing effect sizes of trait-associated variants weighted by their effects.
- [Mendelian randomization](16_mendelian_randomization.md)<br>Using genetic variants as instrumental variables to infer causal relationships between exposures and outcomes.
- [Conditional analysis](18_Conditioning_analysis.md)<br>Identifying independent association signals within a locus by conditioning on lead variants.
- [Colocalization](17_colocalization.md)<br>Testing whether two traits share the same causal variant in a genomic region to support causal inference.
- [TWAS](21_twas.md)<br>Transcriptome-wide association study to identify genes whose expression is associated with traits using expression imputation.

### Topics

- [Linkage disequilibrium (LD)](19_ld.md)<br>Non-random association of alleles at different loci, fundamental concept for understanding GWAS results.
- [chrX, chrY and chrMT](57_chrX.md)<br>Ploidy, pseudoautosomal regions, sex checks and dosage coding.
- [Heritability Concepts](13_heritability.md)<br>Understanding how much phenotypic variation can be explained by genetic variation (broad-sense and narrow-sense heritability).
- [Power analysis for GWAS](20_power_analysis.md)<br>Calculating statistical power to detect associations given sample size, effect size, allele frequency, and significance threshold.
- [Winner's curse](15_winners_curse.md)<br>Systematic overestimation of genetic effect sizes when variants are selected based on significance thresholds.
- [Study design and phenotype definition](27_study_design.md)<br>Study design principles for case/control selection, covariates, trait transformations, and phenotype QC.
- [Relatedness and sample structure](28_relatedness.md)<br>Identifying related samples, handling duplicates, and choosing family-based vs population GWAS designs.
- [Measure of effect](55_measure_of_effect.md)<br>Understanding different measures of genetic effect including odds ratio, relative risk, and hazard ratio.

### Others

- [Recommended reading](90_Recommended_Reading.md)<br>Curated list of textbooks, review articles, and topic-specific papers for further learning.

</div>

---

© 2022–2026 GWASTutorial contributors. Original code and text are available under the [MIT License](LICENSE.txt). See [third-party notices](THIRD_PARTY_NOTICES.md) for data, tools and illustrations.

<!-- Correction 2026-12-21 Linked the nonlinear models and chromosome chapters. -->
<!-- Correction 2026-12-21 Grouped the dataset reference under Home in the guide. -->
<!-- Correction 2026-12-21 Clarified the scope of the MIT License. -->
<!-- Correction 2026-12-21 Connected the three opening questions and linked the full-size word cloud. -->
<!-- Correction 2026-12-21 Restored the original wording of all three questions and answers while retaining the numbered layout. -->
<!-- Correction 2026-12-21 Added a one-line route through the first GWAS exercise. -->
<!-- Correction 2026-12-21 Grouped the contents by category without changing the topic descriptions. -->
<!-- Correction 2026-12-21 Kept the original color blocks and added links to the chapters in the workflow. -->
