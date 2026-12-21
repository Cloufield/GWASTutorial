# Third-party notices

The [MIT License](LICENSE.txt) covers original GWASTutorial code and text to the extent that the contributors hold the rights. Third-party data, software, figures, logos and excerpts retain their own terms. A link, an open download or a successful checksum does not confer permission to redistribute a file.

## Data in this repository

| Material | Attribution and reuse |
| --- | --- |
| 1KG East Asian sample, sample lists and genotype-derived exercises | The 1000 Genomes Project Consortium, [A global reference for human genetic variation](https://doi.org/10.1038/nature15393), Nature (2015). The teaching subset was filtered and converted to PLINK format. Follow the [IGSR data disclaimer](https://www.internationalgenome.org/IGSR_disclaimer/) and the applicable data reuse statement. Cite the underlying dataset and describe any further processing. |
| Simulated traits | The binary traits in chapter 01 are simulations on 1KG genotypes. They do not describe participants' medical histories. The historical T2D simulation used an older set of weights whose redistribution terms have not been established. The tutorial retains the simulated phenotype and omits the parameter table. |
| Chapter 11 METAL exercise | The three bundled cohort tables are fictional teaching data created for GWASTutorial. They contain no study results. The [METAL authors' glucose example](https://github.com/statgen/METAL/tree/ab5d19155aa72cef5ca5d2876aea0dd6b9fcba0d/examples/GlucoseExample) is available separately from the authors. |

## Summary statistics and reference data

The preparation scripts download external files to the user's machine. Check the provider's terms for the exact release and intended use before sharing any downloaded files or derivatives.

| Resource | Source and terms |
| --- | --- |
| BioBank Japan summary statistics | [Sakaue, Kanai et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/34594039/). The GWAS Catalog records for [HDL-C](https://www.ebi.ac.uk/gwas/studies/GCST90018736), [LDL-C](https://www.ebi.ac.uk/gwas/studies/GCST90018741), [T2D](https://www.ebi.ac.uk/gwas/studies/GCST90018706) and [RA](https://www.ebi.ac.uk/gwas/studies/GCST90018690) list [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). See the [Catalog citation guide](https://www.ebi.ac.uk/gwas/docs/citation/). The tutorial matches GRCh37 positions and alleles and filters to the analysis panel. These terms apply to those four releases only. |
| KoGES BMI | [Nam et al.](https://pubmed.ncbi.nlm.nih.gov/36777999/) and [KoGES PheWeb](https://koges.leelabsg.org/pheno/KoGES_BMI). Check the provider's terms for reuse. |
| LDSC and HapMap3 | Steven Gazal's [S-LDSC reference files](https://doi.org/10.5281/zenodo.10515792) and Oliver Pain's [HapMap3 SNP-list](https://doi.org/10.5281/zenodo.7773502) list [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). When sharing covered material, credit the creators listed in the records, link the source and license, and identify changes. The separate [GWASLab position map](https://github.com/Cloufield/gwaslab/tree/ef4508d9a3f22b811f771db7ce4d6ef7ccb49a62/src/gwaslab/data/hapmap3_SNPs) supplies rsIDs. Broad requester-pays files have separate access and billing arrangements. |
| MAGMA, MSigDB and other annotations | Obtain [MAGMA gene locations and LD panels](https://github.com/cadeleeuw/MAGMA) directly from the authors. The old chapter 19 copy is omitted. Review the release-specific terms for [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb/), [NCBI](https://www.ncbi.nlm.nih.gov/home/about/policies/), [Ensembl](https://www.ensembl.org/info/about/legal/disclaimer.html) and [GENCODE](https://www.gencodegenes.org/). |
| Molecular QTL and other reference files | Consult [GTEx](https://gtexportal.org/home/downloads), [FUSION](https://gusevlab.org/projects/fusion/), [SMR](https://yanglab.westlake.edu.cn/software/smr/), [IGSR](https://www.internationalgenome.org/data/) and [UCSC](https://genome.ucsc.edu/license/) for the specific file or tool. Access restrictions may differ across releases. |

## Software and illustrations

- Tools described in the chapters remain subject to their own licenses. Install them from their respective providers. In particular, see the [MAGMA authors' version-specific distribution conditions](https://github.com/cadeleeuw/MAGMA) and the [METAL project](https://github.com/statgen/METAL).
- The documentation uses [Zensical](https://github.com/zensical/zensical), [MathJax](https://github.com/mathjax/MathJax), [Tablesort](https://github.com/tristen/tablesort) and [Plotly.js](https://github.com/plotly/plotly.js). Retain any applicable notices when redistributing their code or a built site.
- The chapter 08 Miami plot was generated with GWASLab using the two BBJ lipid studies above. The chapter 57 PAR diagram illustrates assembly-specific coordinates. Where a figure, screenshot or excerpt comes from another source, consult its original credit and terms before reusing it. Contact the maintainers if a credit is missing or unclear.

## Correction

- **2026-12-21** Documented data provenance, the scope of the tutorial license and the replacement of historical example files.
