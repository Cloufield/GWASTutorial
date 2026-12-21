#!/bin/bash
# Module: 14_gcta_greml | Script: 3_gcta_reml.sh
# Step: reml

set -euo pipefail
cd "$(dirname "$0")"

REPO_ROOT="$(cd .. && pwd)"
GRM=1kg_eas_grm
phenotypeFile="${REPO_ROOT}/01_Dataset/1kgeas_binary.txt"
prevalence=0.5

awk 'NR>1 && ($3==1 || $3==2) {print $1,$2,$3}' "$phenotypeFile" > B1.noheader.txt
awk 'NR==1 {
    sub(/^#/, "", $1)
    for (i=1;i<=NF;i++) col[$i]=i
    split("FID IID PC1_AVG PC2_AVG PC3_AVG PC4_AVG PC5_AVG", names)
    for (i=1;i<=7;i++) if (!(names[i] in col)) exit 1
    next
}
{for(i=1;i<=7;i++) printf "%s%s", $(col[names[i]]), (i==7 ? "\n" : " ")}' \
    "$REPO_ROOT/05_PCA/plink_results_projected.sscore" > B1.5PCs.txt

gcta \
	--grm "${GRM}" \
    --pheno B1.noheader.txt \
	--prevalence "${prevalence}" \
	--qcovar B1.5PCs.txt \
	--reml \
    --out 1kg_eas_B1_K05

# Correction
# 2026-12-21 A08 Selected PC1 through PC5 by header name.
# 2026-12-21 A18 Prepared headerless GREML inputs and separated historical prevalence settings.
