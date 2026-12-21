# Phasing (hands-on)

Shell steps live in **three scripts** (run from `30_phasing/`). Narrative and citations: [Phasing.md](Phasing.md).

---


## Scripts

| Script | Purpose |
|--------|---------|
| `prepare.phasing.sh` | `plink2 --ref-from-fa` → `sample_data.clean.alignment` |
| `phasing_eagle2.sh` | JPT / chr22 / MAF subset → Eagle2 → phased VCF.gz |
| `phasing_shapeit2.sh` | Match panel legend positions and alleles, run SHAPEIT2 and export VCF.gz |

**Eagle2** phases the full chr22 subset (`sample_data.chr22.clean`). **SHAPEIT2** uses **`sample_data.chr22.shapeit_ref`** (same samples, SNPs matched against the configured Phase I legend at run time).

---


## Configure

Edit the **`# --- configure ---`** block at the top of each script, or set environment variables when you run it (e.g. `REF_FASTA`, `SHAPEIT2_REFERENCE_DIR`, `EAGLE_GENETIC_MAP`, `CHR`, `MAF_THRESH`).

`SHAPEIT2`, `eagle`, `plink2`, `bgzip`, and `tabix` must be on your `PATH`.

---


## Run

```bash
cd 30_phasing

bash prepare.phasing.sh
bash phasing_eagle2.sh
bash phasing_shapeit2.sh
```

---


## Required upstream data

- `../04_Data_QC/sample_data.clean` (after QC)
- `../01_Dataset/JPT.sample`
- Reference FASTA for `prepare.phasing.sh` (see [Phasing.md](Phasing.md))
- Phase I GRCh37 haplotypes, legend, map and sample file under `SHAPEIT2_REFERENCE_DIR`. The script derives the variant list on each run. Check `shapeit_chr22.refpanel_snps.excluded.tsv` for duplicate positions, missing or repeated study IDs, absent reference sites and allele mismatches.

## Correction

- **2026-12-21 · A27** Derived matched SNVs from the specified SHAPEIT legend.
- **2026-12-21 · A27** Documented the two-sided uniqueness check and exclusion file.
