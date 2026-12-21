#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

plinkFile=../01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing
phenoFile=../01_Dataset/1kgeas_binary_regenie.txt
covarFile=./regenie_covariates.txt
sed '1s/^#FID/FID/' ../05_PCA/plink_results_projected.sscore > "$covarFile"
covarList="PC1_AVG,PC2_AVG,PC3_AVG,PC4_AVG,PC5_AVG,PC6_AVG,PC7_AVG,PC8_AVG,PC9_AVG,PC10_AVG"

# A dot in BIM is missing, even when the variant ID contains an ALT.
awk '$5 == "." || $6 == "." || $5 == "0" || $6 == "0" {print $2}' \
  "${plinkFile}.bim" > step2_missing_alleles.txt
exclude=()
if [[ -s step2_missing_alleles.txt ]]; then
  exclude=(--exclude step2_missing_alleles.txt)
fi

regenie \
  "${exclude[@]}" \
  --step 2 \
  --bed ${plinkFile} \
  --phenoFile ${phenoFile} \
  --covarFile ${covarFile} \
  --covarColList ${covarList} \
  --bt \
  --bsize 400 \
  --firth --approx --pThresh 0.01 \
  --pred 1kg_eas_step1_BT_pred.list \
  --out 1kg_eas_step2_BT

# Correction
# 2026-12-21 A29 Kept BIM A2 as reference and isolated the covariate copy.
# 2026-12-21 A68 Separated Step 2 output and genome-wide significance from fit triggers.
# 2026-12-21 A29 Log and exclude variants with a missing BIM allele from Step 2.
