#!/bin/bash
# Module: 09_Gene_based_analysis | Script: 0_format.sh
# Step: format

set -euo pipefail
cd "$(dirname "$0")"

tmp=$(mktemp -d ./magma.XXXXXX)
trap 'rm -f "$tmp/snp.chr.pos" "$tmp/p"; rmdir "$tmp"' EXIT
gzip -dc ../08_LDSC/GCST90018736.HDLC.tsv.gz | awk -v dir="$tmp" '
  NR==1 {
    sub(/^#/, "", $1)
    for(i=1;i<=NF;i++) {if ($i in col) exit 1; col[$i]=i}
    if (!("SNP" in col && "CHR" in col && "POS" in col && "P" in col)) exit 1
    width=NF
    next
  }
  NF!=width {exit 1}
  $(col["CHR"])==3 {
    id=$(col["SNP"]); pos=$(col["POS"]); p=$(col["P"])
    if (id !~ /^rs[0-9]+$/ || seen[id]++ || pos !~ /^[1-9][0-9]*$/ ||
        p !~ /^([0-9]+[.]?[0-9]*|[.][0-9]+)([eE][-+]?[0-9]+)?$/ || p+0<=0 || p+0>1) exit 1
    print id,3,pos > (dir "/snp.chr.pos")
    print id,p > (dir "/p")
    kept++
  }
  END {if (!kept) exit 1}
' || { echo "Check HDL-C gzip, SNP CHR POS P headers and chromosome 3 rsIDs and probabilities" >&2; exit 1; }
for suffix in snp.chr.pos p; do
    mv "$tmp/$suffix" "HDLC_chr3.magma.input.$suffix.txt"
done

# Correction 2026-12-21 Use named raw P instead of assuming column 11 is minus log10 P.
# Correction 2026-12-21 Read the Catalog HDL-C subset.
