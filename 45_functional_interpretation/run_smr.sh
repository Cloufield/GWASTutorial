#!/bin/bash
# =============================================================================
# SMR analysis: T2D (BBJ) GWAS x EAS mQTL (Hatton et al. 2024)
#
# Input:
#   - GWAS: T2D BBJ summary statistics (GWAS Catalog GCST90018706)
#   - mQTL: Hatton et al. (2024) blood mQTL in BESD format (EAS)
#   - LD ref: 1KG EAS (01_Dataset/)
# =============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WORK_DIR="${SCRIPT_DIR}"
LD_REF_ORIG="${SCRIPT_DIR}/../01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing"
LD_REF="${WORK_DIR}/1KG_EAS_rsid"

GWAS_MA="${WORK_DIR}/t2d_bbj.ma"
OUTPUT="${WORK_DIR}/t2d_smr_mqtl"

helper="$SCRIPT_DIR/smr_inputs.py"

prepare="$SCRIPT_DIR/../scripts/prepare_data.py"
T2D_GZ="$WORK_DIR/GCST90018706.T2D.tsv.gz"
for ext in bed bim fam; do
    [[ -s "$LD_REF_ORIG.$ext" ]] || { echo "Prepare 01_Dataset first" >&2; exit 1; }
done
(cd "$WORK_DIR" && python3 "$prepare" smr "$@")
MQTL_PREFIX=$(cd "$WORK_DIR" && python3 "$prepare" mqtl "$@")
echo ">>> mQTL BESD prefix: ${MQTL_PREFIX}"

# Rebuild all derived inputs together. Preserve the BED row order and allele coding.
python3 "$helper" prepare "$MQTL_PREFIX.esi" "$LD_REF_ORIG.bim" "$T2D_GZ" \
    "$LD_REF.bim" "$GWAS_MA"
cp "$LD_REF_ORIG.bed" "$LD_REF.bed"
cp "$LD_REF_ORIG.fam" "$LD_REF.fam"

# -----------------------------------------------------------------------------
# Step 6: Run SMR & HEIDI analysis with EAS mQTL
# -----------------------------------------------------------------------------
echo "==========================================================================="
echo "T2D (EAS) x EAS mQTL (Hatton et al. 2024)"
echo "All datasets are ancestry-matched (East Asian)."
echo "==========================================================================="

echo ">>> Running SMR & HEIDI analysis (mQTL)..."
smr \
    --bfile "${LD_REF}" \
    --gwas-summary "${GWAS_MA}" \
    --beqtl-summary "${MQTL_PREFIX}" \
    --maf 0.01 \
    --diff-freq 0.2 \
    --thread-num 4 \
    --out "${OUTPUT}"

echo ""
echo ">>> mQTL SMR analysis complete. Results: ${OUTPUT}.smr"

python3 "$helper" filter "$OUTPUT.smr" "$OUTPUT.filtered.smr"

# Correction
# 2026-12-21 A03 Validated both P values and separated unevaluable probes.
# 2026-12-21 A58 Matched unique SNV allele pairs across ESI, GWAS and BIM.

# Correction 2026-12-21 Validate BBJ and one complete mQTL input set before SMR.
# Correction 2026-12-21 Match Catalog T2D to the original 1KG BIM independently of PRS.
