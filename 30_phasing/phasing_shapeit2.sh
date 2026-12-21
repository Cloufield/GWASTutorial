#!/usr/bin/env bash
# Reference-based SHAPEIT2 phasing. Expects sample_data.clean.alignment from prepare.phasing.sh. Run from 30_phasing/.
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# --- configure (override with env vars if needed) ---
CHR="${CHR:-22}"
MAF_THRESH="${MAF_THRESH:-0.05}"
ALIGNED_BFILE="./sample_data.clean.alignment"
SUBSET_PREFIX="./sample_data.chr${CHR}.clean"
SHAPEIT_STUDY_PREFIX="./sample_data.chr${CHR}.shapeit_ref"
SHAPEIT_REF_EXTRACT_SNPS="./shapeit_chr${CHR}.refpanel_snps.txt"
JPT_SAMPLE="../01_Dataset/JPT.sample"
cd "$SCRIPT_DIR"

SHAPEIT2_REFERENCE_DIR="${SHAPEIT2_REFERENCE_DIR:-${HOME}/tools/shapeit2/shapeit.v2.904.3.10.0-693.11.6.el7.x86_64/reference/ALL.integrated_phase1_SHAPEIT_16-06-14.nomono}"
SHAPEIT2_GENETIC_MAP="${SHAPEIT2_REFERENCE_DIR}/genetic_map_chr${CHR}_combined_b37.txt"
SHAPEIT2_REFHAP_GZ="${SHAPEIT2_REFERENCE_DIR}/ALL.chr${CHR}.integrated_phase1_v3.20101123.snps_indels_svs.genotypes.nomono.haplotypes.gz"
SHAPEIT2_REFLEGEND_GZ="${SHAPEIT2_REFERENCE_DIR}/ALL.chr${CHR}.integrated_phase1_v3.20101123.snps_indels_svs.genotypes.nomono.legend.gz"
SHAPEIT2_REFSAMPLE="${SHAPEIT2_REFERENCE_DIR}/ALL.integrated_phase1_v3.20101123.snps_indels_svs.genotypes.sample"
OUT_PREFIX_SHAPEIT="./1KG.JPT.chr${CHR}.phased.shapeit2.reference_based"

plink2 \
	--bfile "${ALIGNED_BFILE}" \
	--keep "${JPT_SAMPLE}" \
	--maf "${MAF_THRESH}" \
	--chr "${CHR}" \
	--make-bed \
	--out "${SUBSET_PREFIX}"

[[ -s "$SHAPEIT2_REFLEGEND_GZ" ]] || { echo "Missing reference legend" >&2; exit 1; }
excluded="${SHAPEIT_REF_EXTRACT_SNPS%.txt}.excluded.tsv"
gzip -dc "$SHAPEIT2_REFLEGEND_GZ" | awk -v chr="$CHR" -v excluded="$excluded" '
function pair(a,b) { return a < b ? a ":" b : b ":" a }
BEGIN { print "ID\tPOS\tREASON" > excluded }
FILENAME=="-" {
    if (FNR==1) {
        if (tolower($2)!="position" || tolower($3)!="a0" || tolower($4)!="a1") exit 2
        next
    }
    if ($2~/^[0-9]+$/) {
        count[$2]++
        if ($3~/^[ACGT]$/ && $4~/^[ACGT]$/ && $3!=$4) allele[$2]=pair($3,$4)
    }
    next
}
$1==chr {
    id[++n]=$2
    pos[n]=$4
    snv[n]=pair($5,$6)
    copies[$2]++
    sites[$4]++
}
END {
    for (i=1; i<=n; i++) {
        x=id[i]; p=pos[i]
        if (x=="." || copies[x]!=1) reason="missing_or_repeated_study_id"
        else if (sites[p]!=1) reason="repeated_study_position"
        else if (count[p]!=1) reason="missing_or_repeated_reference_position"
        else if (allele[p]!=snv[i]) reason="not_matching_snv"
        else { print x; continue }
        print x "\t" p "\t" reason > excluded
    }
}
' - "$SUBSET_PREFIX.bim" > "$SHAPEIT_REF_EXTRACT_SNPS"
[[ -s "$SHAPEIT_REF_EXTRACT_SNPS" ]] || { echo "No matching SNVs" >&2; exit 1; }

plink2 \
	--bfile "${SUBSET_PREFIX}" \
	--extract "${SHAPEIT_REF_EXTRACT_SNPS}" \
	--make-bed \
	--out "${SHAPEIT_STUDY_PREFIX}"

out="${OUT_PREFIX_SHAPEIT}"
outputhaps="${out}.haps"
outputsample="${out}.sample"
outputlog="${out}"
outputlogcheck="${out}.check"

shapeit -check \
	-B "${SHAPEIT_STUDY_PREFIX}" \
	-M "${SHAPEIT2_GENETIC_MAP}" \
	--input-ref "${SHAPEIT2_REFHAP_GZ}" "${SHAPEIT2_REFLEGEND_GZ}" "${SHAPEIT2_REFSAMPLE}" \
	--output-log "${outputlogcheck}"

excludesnp="${outputlogcheck}.snp.strand.exclude"
echo "EAS" > "${SCRIPT_DIR}/group.list"
includegrp="${SCRIPT_DIR}/group.list"

shapeit --input-bed "${SHAPEIT_STUDY_PREFIX}" \
	--input-map "${SHAPEIT2_GENETIC_MAP}" \
	--input-ref "${SHAPEIT2_REFHAP_GZ}" "${SHAPEIT2_REFLEGEND_GZ}" "${SHAPEIT2_REFSAMPLE}" \
	--output-max "${outputhaps}" "${outputsample}" \
	--output-log "${outputlog}" \
	--exclude-snp "${excludesnp}" \
	--thread 1 \
	--include-grp "${includegrp}" \
	--seed 123 \
	--states 200 \
	--window 2

outputvcf="${out}.vcf"
shapeit \
	-convert \
	--input-haps "${outputhaps}" "${outputsample}" \
	--output-vcf "${outputvcf}"

bgzip -f "${outputvcf}"
tabix -p vcf "${outputvcf}.gz"

# Correction
# 2026-12-21 A27 Derived matched SNVs from the specified SHAPEIT legend.
# 2026-12-21 A27 Require unique study IDs and positions and a single matching reference SNV. Log exclusions.
