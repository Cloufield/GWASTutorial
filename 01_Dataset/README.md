---
module_id: 01_Dataset
type: resource
title: Sample Dataset
prerequisites: []
produces:
  - 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing
  - 1kgeas_binary.txt
primary_script: download_sampledata.sh
tools: [gcta, plink]
concepts:
  - 1000 Genomes Project
  - genotype simulation
---

# Sample Dataset

504 EAS individuals from 1000 Genomes Project Phase 3 version 5

- CHB: Han Chinese in Beijing, China
- JPT: Japanese in Tokyo, Japan
- CHS: Southern Han Chinese
- CDX: Chinese Dai in Xishuanagbanna, China
- KHV: Kinh in Ho Chi Minh City, Vietnam

Url: [http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/](http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/)

Genome build:  human_g1k_v37.fasta (hg19)

---


**On this page**

[TOC]

---

## Preparation

!!! note "Required data and tools"

    - **Data: 1KG EAS PLINK binary** — included in the repo or via `download_sampledata.sh` (see [Sample script](#sample-script)).
    - **Software: PLINK** (`plink`) — processing and format conversion in this module.
    - **Optional software: GCTA** (`gcta64`) — phenotype simulation ([Phenotype Simulation](#phenotype-simulation)).

---

## Genotype Data Processing

- Selected only autosomal variants
- Split multi-allelic variants
- Variants were normalized
- Remove duplicated variants
- Selected only SNP (ATCG)
- Selected 2% rare SNPs (`plink --mac 2 --max-maf 0.01 --thin 0.02`)
- Selected 15% common SNPs (`plink --maf 0.01 --thin 0.15`)
- Converted to plink bed format and merged to a single file  
- Randomly added some missing data points

---


## Download

See [Datasets & Reference Panels](../docs/datasets.md#individual-level-data) for checksums and the two simulated traits.

A clone includes `1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.zip`. From the repository root, run `bash 01_Dataset/download_sampledata.sh --offline` with Python 3.10 or later. It checks the ZIP against the repository SHA-256, extracts the three PLINK files and stops if any existing output differs.

If the ZIP is missing, omit `--offline` to try Dropbox with curl. If access fails or the checksum differs, move the suspect file aside and copy the original ZIP from a clean clone of the same revision into `01_Dataset/`. Retry offline. Expect these files.

```
1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bed
1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.fam
```

For your first GWAS, continue to [data QC](../04_Data_QC/#sample-script). Chapter 06 uses the bundled `1kgeas_binary.txt`, so you can skip phenotype simulation.

---

## Phenotype Simulation

The [PRS exercise](../10_PRS/) uses the separate simulated trait in `t2d/1kgeas_t2d.txt`. It does not require the historical `.par` file. The original weights are omitted because their redistribution terms are unclear. For a new simulation, use weights you have permission to use and save the output under a new name. See [third-party notices](../THIRD_PARTY_NOTICES.md).

Phenotypes were simulated using GCTA with the 1KG EAS dataset. GCTA provides a function to simulate GWAS data based on observed genotype data.

---


### Quantitative Trait Model

For a quantitative trait, phenotypes are simulated using the simple additive genetic model:

$$y = Wu + \epsilon$$

where:

- $y$ is the phenotype vector
- $W$ is the genotype matrix (coded as 0, 1, or 2 for the number of effect alleles)
- $u$ is the vector of SNP effects
- $\epsilon$ is the vector of residual effects

**Simulation procedure:**

1. **Causal variant effects**: Given a set of SNPs assigned as causal variants, the effects ($u$) are generated from a standard normal distribution: $u \sim N(0, 1)$

2. **Residual effects**: The residual effects ($\epsilon$) are generated from a normal distribution with mean 0 and variance $\sigma^2_g(1/h^2 - 1)$:

    $$\epsilon \sim N(0, \sigma^2_g(1/h^2 - 1))$$
   
    where:

    - $\sigma^2_g$ is the empirical variance of $Wu$ (genetic variance)
    - $h^2$ is the user-specified heritability

---


### Case-Control Study Model

For a case-control study, GCTA assumes a **threshold-liability model**:

1. Disease liabilities are simulated in the same way as phenotypes for a quantitative trait using the model $y = Wu + \epsilon$

2. Any individual with disease liability exceeding a certain threshold $T$ is assigned as a case, and a control otherwise

3. The threshold $T$ is determined from the normal distribution truncating the proportion $K$ (disease prevalence)

---


### Example Command

```Bash
gcta64 \
  --bfile 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing \
  --simu-cc 250 254  \
  --simu-causal-loci causal.snplist  \
  --simu-hsq 0.8  \
  --simu-k 0.5  \
  --seed 12345 \
  --simu-rep 1  \
  --out simulated_B1
```

Run `bash simulate.sh` in `01_Dataset` after extraction. This new simulation uses the panel after missing calls were introduced. The fixed [GCTA seed](https://yanglab.westlake.edu.cn/software/gcta/Simu.html) creates a new example in `simulated_B1.txt`. Downstream lessons use the frozen `1kgeas_binary.txt`. A new draw need not reproduce it. In that file 250 participants are cases, 252 are controls and two have missing B1 (−9). Compare achieved counts with the requested 250/254 before reuse.

```
$ cat causal.snplist
2:55620927:G:A 3
8:97094292:C:T 3
20:42758834:T:C 3
7:134326056:G:T 3
1:167562605:G:A 3
```

!!! warning
    This simulation is just used for showing the analysis pipeline and data format. The trait was simulated under an unreal condition (effect sizes are extremely large) so the result itself is meaningless.   

    Allele frequency and Effect size

    <img width="700" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/d5133405-290c-4436-b61e-60f8a750f194">

---

## Sample script

Run each example from the repository root.

!!! example "Prepare tutorial genotype data"
    ```bash
    bash 01_Dataset/download_sampledata.sh --offline
    ```

!!! example "Optional simulation with GCTA"
    ```bash
    bash 01_Dataset/simulate.sh
    ```

Other helpers: `recode.sh`, `add_missing.sh`, `helper/merge_to_one.sh`.

---

## Key terms

1000 Genomes Project (1KG), EAS, GRCh37, autosomal SNP, multi-allelic variant, variant normalization, PLINK, BED/BIM/FAM, SNP, MAF, MAC, genotype missingness, GCTA, additive genetic model, heritability, causal variant, case-control study, threshold-liability model, disease prevalence

---


## References
- 1000 Genomes Project Consortium. (2015). A global reference for human genetic variation. Nature, 526(7571), 68.
- Yang, J., Lee, S. H., Goddard, M. E., & Visscher, P. M. (2011). GCTA: a tool for genome-wide complex trait analysis. The American Journal of Human Genetics, 88(1), 76-82.

## Correction

- **2026-12-21 · A04** Used the distributed missing-call panel and a seeded, separate simulation output.
- **2026-12-21** Added spacing so Markdown renders the intended lists.
- **2026-12-21** Documented checksum verification, offline reuse and recovery.
- **2026-12-21** Linked the genotype and simulated phenotype inventory.
- **2026-12-21** Distinguished the simulated PRS trait from its historical simulation weights.
- **2026-12-21** Clarified the optional simulation and kept commands in the repository root.
