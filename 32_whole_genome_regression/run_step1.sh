#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

plinkFile=../04_Data_QC/sample_data.clean
phenoFile=../01_Dataset/1kgeas_binary_regenie.txt
covarFile=./regenie_covariates.txt
sed '1s/^#FID/FID/' ../05_PCA/plink_results_projected.sscore > "$covarFile"
covarList="PC1_AVG,PC2_AVG,PC3_AVG,PC4_AVG,PC5_AVG,PC6_AVG,PC7_AVG,PC8_AVG,PC9_AVG,PC10_AVG"
extract=../05_PCA/plink_results.prune.in

mkdir -p tmpdir

regenie \
  --step 1 \
  --bed ${plinkFile} \
  --extract ${extract} \
  --phenoFile ${phenoFile} \
  --covarFile ${covarFile} \
  --covarColList ${covarList} \
  --bt \
  --bsize 1000 \
  --lowmem \
  --lowmem-prefix tmpdir/regenie_tmp_preds \
  --out 1kg_eas_step1_BT

# Correction
# 2026-12-21 A29 Kept BIM A2 as reference and isolated the covariate copy.
