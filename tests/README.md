# Checking GWASTutorial

Run from the repository root with Python 3.11+, Bash, awk and gzip. Install the [documentation dependencies](../requirements-docs.txt) for the translation tests. For the full suite, activate the existing `gwas-core` environment with PLINK 1.9, PLINK 2, NumPy and SciPy. Without these tools, unittest reports the dependent tests as skipped. CI requires all four. The tests use synthetic inputs and the bundled chapter 01 ZIP. Allow about 300 MB of temporary space. No study data are fetched.

```bash
python3 -m unittest discover -s tests -v
```

[Review tests](test_review.py) cover phasing, coordinate conversion, SMR and exported links. [Release tests](test_release.py) check the sample archive, download failures, BBJ, KoGES, LDSC references, MAGMA formatting, HLA filtering, mQTL inputs and site markup. The HLA test substitutes a stub for LDSC. [Distribution tests](test_licensing.py) verify the license copies and synthetic METAL tables.

- [First GWAS](test_first_gwas.py) creates a temporary panel of 192 fictional people and 1,200 markers with seed 20261221. It runs the unmodified QC, PCA and association wrappers. Checks include missingness, duplicate samples, PC projection, the analysis sample count and a known risk allele. PC signs and exact floating-point values can vary by platform.
- [Statistical tests](test_statistics.py) check IVW and random effects against analytical results and exercise the fine-mapping preparation script with swapped alleles and failed tests.
- [Tutorial checks](test_tutorial.py) validate module dependencies, shell syntax, notebook copies, the first-GWAS links, the visualization input and reading tables. They inspect notebook code without running the cells.

For a quick offline check of the three PLINK scripts alone, run `python3 -m unittest discover -s tests -p test_first_gwas.py -v`. These tests do not run full external studies, external downloads or all third-party tools.

## Continuous integration

[Documentation](../.github/workflows/deploy-docs.yml) provisions tools on the hosted runner, then runs the offline tests on pushes and pull requests. It rebuilds from the chapter sources, checks the generated pages and rejects stale files in `docs/` or `.development/kg/`. Only a passing push to `main` or `master` can publish the checked artifact. CI environment setup requires registry access. The tests themselves can be repeated with an already prepared environment.

## Dataset registry

Edit [datasets.yml](../datasets.yml) to change sources, checksums, versions and chapter links. Keep the file in the JSON subset of YAML 1.2 so the Python 3.10+ preparation scripts can run without extra dependencies. Update the check date and verification status only after checking the new release. Record the published digest separately from whether the file itself passed verification.

Run `python3 scripts/render_datasets.py` to regenerate [Datasets & Reference Panels](../docs/datasets.md). Both `bash deploy.sh --export` and the Pages workflow regenerate this page. Commit the refreshed copy along with the registry. If a study changes, check the chapter-specific sample sizes, derived filenames, example outputs and allele conventions before publishing. The tests compare the generated page with the registry, check bundled files and reject inconsistent study metadata.

## Documentation

Use an isolated Python environment. The [documentation requirements](../requirements-docs.txt) pin the version used by CI. The [development container](../.devcontainer/README.md) also includes JupyterLab.

```bash
python3 -m pip install -r requirements-docs.txt
python3 .development/scripts/check_crosslinks.py
python3 .development/scripts/lint_module.py
python3 scripts/bilingual.py build
python3 .development/scripts/check_site.py site
```

For a second build from chapter sources, use a disposable working copy. The following commands overwrite generated chapter copies under `docs/` and regenerate knowledge graph files under `.development/kg/`.

```bash
bash deploy.sh --build
python3 .development/scripts/check_site.py site
```

Use `bash deploy.sh --export` to regenerate Markdown without building HTML. Run `bash deploy.sh` for a static preview of the [English](http://127.0.0.1:9999/GWASTutorial/), [Chinese](http://127.0.0.1:9999/GWASTutorial/zh/) and [Japanese](http://127.0.0.1:9999/GWASTutorial/ja/) sites. After editing, run `bash deploy.sh --build` in another terminal and refresh the page. A single Zensical invocation builds English only.

## Maintaining the translations

English is the source for both translations. The [exporter](../scripts/bilingual.py) adds ChatGPT attribution, resolves shared assets and assigns the English heading IDs in order. Edit the source files below and regenerate the copies in `docs/zh/` and `docs/ja/`.

| Source | Simplified Chinese | Japanese |
| --- | --- | --- |
| Chapters | [zh/](../zh/) | [ja/](../ja/) |
| Menu labels | [navigation.yml](../zh/navigation.yml) | [navigation.yml](../ja/navigation.yml) |
| Credits, filters and dataset labels | [interface.yml](../zh/interface.yml) | [interface.yml](../ja/interface.yml) |
| Terms | [glossary.yml](../zh/glossary.yml) | [glossary.yml](../ja/glossary.yml) |
| Data reference | [Template](../zh/datasets.md) and [descriptions](../zh/resources.yml) | [Template](../ja/datasets.md) and [descriptions](../ja/resources.yml) |
| Reviewed English revisions | [translation_status.yml](../zh/translation_status.yml) | [translation_status.yml](../ja/translation_status.yml) |
| Initial acceptance report | [Chinese edition](../.development/reports/zh-translation.md) | [Japanese edition](../.development/reports/ja-translation.md) |

1. Match the filename of the exported English chapter. Keep heading levels and order, code, command flags, equations and file paths intact. Use `04_Data_QC.md#sample-script` for sibling chapters and `images/example.png` for shared images. Keep Japanese prose in です・ます style. Check the original if a translator’s note flags a discrepancy.
2. Follow the order in [mkdocs.yml](../mkdocs.yml). For a new chapter add both translations and their labels, then update the coverage count in [test_bilingual.py](test_bilingual.py). Each translated glossary follows the guide. Keep both lists aligned by English term and abbreviation. Each row also needs a localized term and a short definition. Use an empty string for a missing abbreviation. Both data pages share [datasets.yml](../datasets.yml).
3. Run `bash deploy.sh --export`, then `python3 scripts/bilingual.py check`. The check exits nonzero if an exported English SHA-256 differs from either review record. Add `--lang ja` or `--lang zh` to check only one language. Ordinary exports list pending reviews and leave both records unchanged.
4. Compare the changed passages with each translation, including captions, terminology, sample sizes, coordinates and references. Record only the languages and pages actually reviewed. For example, `python3 scripts/bilingual.py approve --lang ja 04_Data_QC.md` records the Japanese review and lists remaining Japanese reviews. The corresponding Chinese command uses `--lang zh`. For compatibility, `approve` without a language selects Chinese. Review records track source revisions and do not certify human review.
5. Run the offline tests, build all three languages and run the site checker above. Check the language menu on a deep link, search for a Japanese term and check the glossary at phone width. Include the sources, review records and refreshed exports in the same change.

## Analysis environments

Choose the applicable environment from the table. On Linux x86-64, create it with `conda env create -f environment.yml`, replacing the filename as needed. Use `conda activate gwas-core` or the matching name. The files specify dependencies. Exact binary builds depend on the platform. Check the versions printed by your binaries. On macOS or Windows use supported native binaries or a Linux environment such as WSL2.

| File | Environment | Quick check |
| --- | --- | --- |
| [environment.yml](../environment.yml) | `gwas-core` for chapter scripts and numerical Python | `plink --version && plink2 --version && python -c "import numpy, pandas, scipy"` |
| [environments/prs.yml](../environments/prs.yml) | `gwas-prs` for Python 3.10 and PRSlink 0.0.1 | `python -c "import prslink, pandas"` |
| [environments/r.yml](../environments/r.yml) | `gwas-r` for R and SuSiE | `Rscript -e 'library(susieR)'` |

For a Jupyter server in another environment, register the PRS kernel while `gwas-prs` is active with `python -m ipykernel install --user --name gwas-prs`. Register the R kernel from `gwas-r` using `Rscript -e 'IRkernel::installspec(user=TRUE, name="gwas-r")'` with Jupyter on PATH.

Install chapter-specific tools separately, including GCTA, MAGMA, SMR, LDSC and its compatible Python interpreter, TwoSampleMR and GWASLab. Check provider terms and required reference releases. Use the Python 3 environment for data preparation before switching to a legacy LDSC environment. Each new download helper accepts `--offline`. The tutorial does not request billed resources automatically.

## Correction

- **2026-12-21** Replaced the obsolete pytest inventory with runnable unittest, build and environment checks.
- **2026-12-21** Added the dataset registry update and verification procedure.
- **2026-12-21** Documented the offline PLINK pipeline, statistical checks, tutorial consistency and deployment gate.
- **2026-12-21** Documented the bilingual preview, translation checks and explicit review records.
- **2026-12-21** Added the Japanese edition, per-language review commands and three-language checks.
