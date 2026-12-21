#!/bin/bash
# Module: 14_gcta_greml | Script: 2_gcta_grm.sh
# Step: make_grm

set -euo pipefail
cd "$(dirname "$0")"

REPO_ROOT="$(cd .. && pwd)"
plinkFile="${REPO_ROOT}/04_Data_QC/sample_data.clean"
prunedSNP="${REPO_ROOT}/04_Data_QC/plink_results.prune.in"

gcta \
	--bfile "${plinkFile}" \
	--extract "${prunedSNP}" \
	--autosome \
	--maf 0.01 \
	--make-grm \
	--out 1kg_eas_grm

# Correction
# 2026-12-21 A18 Prepared headerless GREML inputs and separated historical prevalence settings.
