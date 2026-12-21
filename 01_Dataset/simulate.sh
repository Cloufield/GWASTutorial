#!/bin/bash
#$ -S /bin/bash
#$ -cwd
#$ -o temp
#$ -e temp
#$ -q '!mjobs_rerun.q' 
#$ -l mem_req=18G,s_vmem=18G 
#$ -pe def_slot 1
export PATH=~/tools/bin:$PATH
export OMP_NUM_THREADS=1

set -euo pipefail
cd "$(dirname "$0")"

gcta64 \
	--bfile 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing \
	--simu-cc 250 254  \
	--simu-causal-loci causal.snplist  \
	--simu-hsq 0.8  \
	--simu-k 0.5  \
	--seed 12345 \
  --simu-rep 1  \
	--out simulated_B1

echo "FID IID B1" > simulated_B1.txt
cat simulated_B1.phen >> simulated_B1.txt

# Correction
# 2026-12-21 A04 Used the distributed missing-call panel and a seeded, separate simulation output.
