#!/bin/bash
set -euo pipefail
mkdir -p 1kg-norm-nodup
[[ -s 1kg/human_g1k_v37.fasta ]] || gzip -dc 1kg/human_g1k_v37.fasta.gz > 1kg/human_g1k_v37.fasta

for chr in {1..22}
do
    bcftools norm -m-any --check-ref e -f 1kg/human_g1k_v37.fasta \
      1kg/ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz | \
      bcftools annotate -I '%CHROM:%POS:%REF:%ALT' | \
        bcftools norm -Ob --rm-dup exact \
          > 1kg-norm-nodup/ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.bcf ;

    bcftools index -f 1kg-norm-nodup/ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.bcf ;
done

# Correction
# 2026-12-21 A65 Assigned normalized IDs and removed exact duplicates only.
