#!/bin/bash
# Module: 07_Annotation | Script: 0_format_sumstats.sh
# Step: format_sumstats

set -euo pipefail
cd "$(dirname "$0")"

awk 'NR>1 && $4~/^[ACGT]$/ && $5~/^[ACGT]$/ {print $1,$2,$2,$4,$5; if(++n==100000) exit}' ../06_Association_tests/1kgeas.B1.glm.firth > annovar_input.txt
wc -l annovar_input.txt

# Correction
# 2026-12-21 A66 Unified the limit of 100,000 eligible SNV rows.
