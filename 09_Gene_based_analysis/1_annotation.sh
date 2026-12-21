#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
snploc=./HDLC_chr3.magma.input.snp.chr.pos.txt
ncbi37="${MAGMA_GENE_LOC:-$HOME/tools/magma/NCBI37/NCBI37.3.gene.loc}"
if [[ ! -s "$ncbi37" ]]; then
    echo "Missing gene locations at $ncbi37. Download NCBI37.3.gene.loc as described in chapter 09 or set MAGMA_GENE_LOC." >&2
    exit 1
fi
if [[ ! -s "$snploc" ]]; then
    echo "Missing $snploc. Run bash 0_format.sh in chapter 09 first." >&2
    exit 1
fi
magma --annotate \
      --snp-loc "$snploc" \
      --gene-loc "$ncbi37" \
      --out HDLC_chr3

# Correction 2026-12-21 Check locally supplied inputs before annotation.
