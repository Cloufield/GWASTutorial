#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-}" in
    ""|--build|--export) ;;
    *) echo "Usage: bash deploy.sh [--export|--build]" >&2; exit 2 ;;
esac
mkdir -p docs
for dir in 43_nonlinear_gwas 57_chrX 00_Introduction 89_programming 38_coordinate_system 37_liftover 36_alleles 28_relatedness 39_overview 29_postgwas 26_normalization 25_singlecell 22_bias 55_measure_of_effect 21_twas 20_power_analysis 17_colocalization 18_Conditioning_analysis 19_ld 76_R_resources 75_R_basics 16_mendelian_randomization 11_meta_analysis 15_winners_curse 71_python_resources 70_python_basics 14_gcta_greml 12_fine_mapping 96_Assignment2 95_Assignment 33_linear_mixed_model 32_whole_genome_regression 34_rare_variant 35_saddlepoint_approximation 98_updatelog 99_About 69_resources 13_heritability 85_job_scheduler 84_ssh 90_Recommended_Reading 01_Dataset 02_Linux_basics 03_Data_formats 04_Data_QC 05_PCA 06_Association_tests 07_Annotation 08_LDSC 09_Gene_based_analysis 10_PRS 40_1000_genome_project 60_awk 61_sed 80_miniconda 81_jupyter_notebook 82_windows_linux_subsystem 83_git_and_github
do
cp ${dir}/README.md docs/${dir}.md
done

cp 31_imputation/Imputation.md docs/Imputation.md
cp 30_phasing/Phasing.md docs/Phasing.md
cp 37_liftover/LiftOver.md docs/LiftOver.md
cp 90_Recommended_Reading/basics.md docs/basics.md
cp 10_PRS/prs_tutorial.ipynb docs/prs_tutorial.ipynb
cp 10_PRS/PRS_evaluation.md docs/PRS_evaluation.md
cp 12_fine_mapping/finemapping_susie.ipynb docs/finemapping_susie.ipynb
cp 16_mendelian_randomization/TwoSampleMR.ipynb docs/TwoSampleMR.ipynb
cp 05_PCA/plot_PCA.ipynb docs/plot_PCA.ipynb
cp 06_Association_tests/Visualization.ipynb docs/Visualization.ipynb
cp README.md docs/index.md
python3 scripts/render_datasets.py
python3 scripts/render_notices.py
# Temporarily disabled: links Key terms to GWAS Dictionary URLs in docs/**/*.md
# python3 .development/dictionary/expand_key_terms.py
python3 .development/scripts/check_crosslinks.py --export-chapter-links || exit 1
python3 scripts/bilingual.py export
if [[ "${1:-}" == --export ]]; then exit 0; fi
python3 .development/scripts/extract_kg.py
python3 .development/scripts/lint_module.py || exit 1
python3 scripts/bilingual.py build
if [[ "${1:-}" != --build ]]; then
    python3 scripts/bilingual.py serve
fi

# Correction
# 2026-12-21 B02 Convert repository directory links to sibling pages after copying the sources.
# Correction 2026-12-21 Include both chapters, stop on errors and support noninteractive export and builds.
# Correction 2026-12-21 Refresh the data reference on export and build.
# Correction 2026-12-21 Export the license and third-party notices.
# Correction 2026-12-21 Build and preview both languages together.
