# Update Log

## 21 December 2026

Added [third-party notices](../THIRD_PARTY_NOTICES.md). The [METAL exercise](../11_meta_analysis/#metal) now uses synthetic cohorts. The [MAGMA lesson](../09_Gene_based_analysis/#download-reference-files) links to the authors’ reference files. The PRS exercise still uses the simulated T2D phenotype without the original simulation weights.

Added [Datasets & Reference Panels](../docs/datasets.md) under Home, after Overview. Find study accessions, sample sizes, reference files and download checks by chapter. The page and data preparation scripts share `datasets.yml`.

The [BBJ examples](../08_LDSC/#download-sample-summary-statistics) now download HDL-C, LDL-C, rheumatoid arthritis and type 2 diabetes from the GWAS Catalog. Chapters 08, 09, 10, 13, 16 and 45 share verified GRCh37 files and match variants to the reference used in each analysis.

The **On this page** menu now opens on demand. Expand it to browse numbered sections and their subsections. The sidebar still follows your reading position.

Added [Nonlinear models in GWAS](../43_nonlinear_gwas/) and [chrX, chrY and chrMT](../57_chrX/) to the navigation. Fixed list formatting across the tutorial. The [sample dataset](../01_Dataset/#download) now works offline from a clone. Updated input checks for LDSC, MAGMA, PRS, heritability, MR and SMR, and separated public LDSC downloads from billed resources.

Added [Why Learn GWAS in the Era of AI?](../README.md#why-learn-gwas-in-the-era-of-ai) to the homepage. It explores how understanding the limits of current methods can help researchers evaluate AI-generated results and develop end-to-end models for statistical genetics.

Two rounds of review covered 70 findings across the tutorial. The main changes affect how you prepare data, check model results and interpret the examples.

- **Genotypes and quality control.** Corrected the PLINK BED genotype codes and the Hardy–Weinberg test example in [Data formats](../03_Data_formats/) and [Data QC](../04_Data_QC/). Clarified why LD pruning can leave some SNPs correlated.
- **PCA and association testing.** Fixed the random seed in the [PCA example](../05_PCA/) and carried the unrelated-sample list into [association testing](../06_Association_tests/). The revised example distinguishes variants removed by filters from tests that failed to converge.
- **Fine-mapping.** Aligned effect estimates, allele frequencies and signed LD to the same allele and variant order. The [SuSiE-RSS example](../12_fine_mapping/) now explains why the archived GWAS and a fresh run yield different candidate sets.
- **Polygenic scores and Mendelian randomization.** The [PRS example](../10_PRS/) checks that the model treats case status as binary and reports the sample count at each merge. The [MR example](../16_mendelian_randomization/) checks variant IDs and compares Steiger results across population prevalence estimates.
- **Variant matching.** Added checks for ambiguous variants in reference-based phasing and SMR. Corrected how the [liftOver report](../37_liftover/) handles gaps and reverse-strand positions.
- **Navigation and formatting.** Repaired cross-chapter links and fixed three lists in [Winner’s curse](../15_winners_curse/). Thanks to [@enriquemondragon](https://github.com/enriquemondragon) for [PR #26](https://github.com/Cloufield/GWASTutorial/pull/26).

## August 2026

Added [Nonlinear models in GWAS](../43_nonlinear_gwas/), covering genetic interactions, the challenges of genome-wide interaction scans and set-based tests. Thanks to [@FBoyang](https://github.com/FBoyang) for [PR #24](https://github.com/Cloufield/GWASTutorial/pull/24).

## June 2026

Removed the external Polyfill.io script from the documentation site.

## May 2026

Added prerequisites, required tools, entry scripts and expected output files to hands-on chapters so readers can follow the analysis from one step to the next.

## April 2026

Added interactive plots for sample and variant missingness in [Data QC](../04_Data_QC/). You can zoom in and hover over the distributions to inspect counts.

## March 2026

Added a prerequisite guide covering genetics, statistics and genotyping technologies. Expanded the [recommended reading list](../90_Recommended_Reading/).

## February 2026

Expanded the [chromosome X tutorial](https://github.com/Cloufield/GWASTutorial/blob/main/57_chrX/README.md) with a diagram of the pseudoautosomal regions and added a review of haplotype phasing and genotype imputation to the reading list.

<a id="202601"></a>

## January 2026

Introduced LLM-assisted editing to improve formatting, language and grammar across the tutorial. Updated the content of several chapters.

<!-- Correction 2026-12-21: Added the review summary and previously unlisted changes from February through December 2026. -->
<!-- Correction 2026-12-21 Recorded navigation, list and data preparation updates. -->
<!-- Correction 2026-12-21 Documented the new chapter outline. -->
<!-- Correction 2026-12-21 Recorded the BBJ migration to the GWAS Catalog. -->
<!-- Correction 2026-12-21 Recorded the shared dataset registry and its location under Home. -->
<!-- Correction 2026-12-21 Recorded licensing and example data changes. -->
