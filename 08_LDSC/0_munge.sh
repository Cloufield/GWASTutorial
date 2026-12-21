#!/bin/bash
# Module: 08_LDSC | Script: 0_munge.sh
# Step: munge

set -euo pipefail
cd "$(dirname "$0")"

bash download_data.sh --offline
LDSC_PATH=~/tools/ldsc
LDSC_RESOURCE=~/tools/ldsc/resource
snplist=${LDSC_RESOURCE}/w_hm3.snplist
[[ -s "$snplist" ]] || { echo "Missing $snplist" >&2; exit 1; }
"${LDSC_PATH}/munge_sumstats.py" \
	--sumstats GCST90018736.HDLC.tsv.gz \
	--merge-alleles "$snplist" \
	--a1 A1 --a2 A2 --frq EAF --signed-sumstats BETA,0 --N-col N \
	--chunksize 500000 \
	--out BBJ_HDLC
"${LDSC_PATH}/munge_sumstats.py" \
        --sumstats GCST90018741.LDLC.tsv.gz \
	--a1 A1 --a2 A2 --frq EAF --signed-sumstats BETA,0 --N-col N \
	--chunksize 500000 \
        --merge-alleles "$snplist" \
        --out BBJ_LDLC

# Correction 2026-12-21 Check both inputs and HapMap3 before munging.
# Correction 2026-12-21 Use Catalog effect alleles and study N.
