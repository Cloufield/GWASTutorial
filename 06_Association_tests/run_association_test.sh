#!/bin/bash
# Module: 06_Association_tests | Script: run_association_test.sh
# Prerequisites: 04_Data_QC/sample_data.clean, 01_Dataset/1kgeas_binary.txt, 05_PCA/plink_results_projected.sscore
# Steps: glm_binary

set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$(dirname "$0")"

export PATH="${HOME}/tools/bin:${PATH:-}"
export OMP_NUM_THREADS=1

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

# Correction
# 2026-12-21 A06 Restricted association to the KING list and documented projection separately.
# 2026-12-21 A08 Selected PC1 through PC5 by header name.
# 2026-12-21 A09 Counted failed fits and distinguished the archive from new analyses.
