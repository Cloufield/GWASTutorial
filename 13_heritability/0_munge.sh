#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/tools/ldsc:$PATH"
bash download.sh --offline
snplist=~/tools/ldsc/resource/w_hm3.snplist
[[ -s "$snplist" ]] || { echo "Missing $snplist" >&2; exit 1; }
tmp=$(mktemp ./BBJ_RA.XXXXXX)
trap 'rm -f "$tmp"' EXIT
gzip -dc GCST90018690.RA.tsv.gz | awk '
  NR==1 {sub(/^#/, "", $1); for(i=1;i<=NF;i++) col[$i]=i; print; next}
  !($(col["CHR"])==6 && $(col["POS"])>25000000 && $(col["POS"])<34000000) {print; kept++}
  END {if (!kept) exit 1}
' | gzip > "$tmp"
mv "$tmp" BBJ_RA_noHLA.txt.gz

munge_sumstats.py \
	--sumstats ./BBJ_RA_noHLA.txt.gz \
	--a1 A1 --a2 A2 --frq EAF --signed-sumstats BETA,0 --N-col N \
	--merge-alleles "$snplist" \
	--chunksize 500000 \
	--out BBJ_RA

# Correction 2026-12-21 Validate input and filter HLA by named coordinates before publishing.
# Correction 2026-12-21 Use the Catalog RA study total and signed BETA.
# Correction 2026-12-21 Prefer the chapter 08 installation of LDSC.
