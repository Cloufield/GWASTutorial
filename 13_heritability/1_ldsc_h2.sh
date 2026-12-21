#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/tools/ldsc:$PATH"

ldsc.py \
  --h2 BBJ_RA.sumstats.gz \
  --ref-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --w-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --out BBJ_RA

# Correction 2026-12-21 Run in the chapter directory and stop on analysis errors.
# Correction 2026-12-21 Prefer the chapter 08 installation of LDSC.
