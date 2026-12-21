#!/bin/bash
set -euo pipefail
mkdir -p 1kg-prune
awk 'BEGIN {OFS="\t"}
    /^#/ || /^track/ || /^browser/ || !NF {next}
    $2 !~ /^[0-9]+$/ || $3 !~ /^[0-9]+$/ || $2 >= $3 {exit 1}
    {sub(/^chr/, "", $1); print $1,$2+1,$3,"strict_" NR}
' 1kg/20141020.strict_mask.whole_genome.bed > 1kg-prune/strict.ranges
test -s 1kg-prune/strict.ranges
: > strict_mask_variants.txt
: > high_ld_variants.txt

for chr in {1..22}
do
plink \
      --bfile 1kg-plink/ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes \
      --make-set 1kg-prune/strict.ranges \
      --write-set \
      --out 1kg-prune/strict_mask_chr${chr}

awk 'NF && $1!="END" && $1~/^[0-9]+:[0-9]+:/ {print $1}' "1kg-prune/strict_mask_chr${chr}.set" >>strict_mask_variants.txt

plink \
      --bfile 1kg-plink/ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes \
      --make-set high_ld_hg19.txt \
      --write-set \
      --out 1kg-prune/high_ld_chr${chr}

awk 'NF && $1!="END" && $1~/^[0-9]+:[0-9]+:/ {print $1}' "1kg-prune/high_ld_chr${chr}.set" >>high_ld_variants.txt
done

# Correction
# 2026-12-21 A36 Converted half-open BED intervals to named PLINK ranges.
