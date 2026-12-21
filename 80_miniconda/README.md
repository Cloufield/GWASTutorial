# Miniconda

Conda is an open-source package and environment management system.

It is a very handy tool when you need to manage python packages.

# Download

!!! warning
    Conda manages packages and environments. Miniconda and Anaconda Distribution are different installers. Packages, channels and repository services can have different terms. Check the [current terms](https://www.anaconda.com/legal/terms/terms-of-service) and your institution’s agreements for the intended use.

Follow the instructions on:
https://docs.anaconda.com/miniconda/install/#quick-command-line-install

For example, on Linux x86-64, choose a new installation prefix and download the installer.

```
# Download the installer separately from the installation directory
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O ~/miniconda.sh
```

# Install

Verify the installer checksum against the publisher's release before running it. This example assumes a fresh Linux x86-64 installation and Bash. The batch installer does not initialize the shell.

```bash
bash ~/miniconda.sh -b -p ~/miniconda3
source ~/miniconda3/etc/profile.d/conda.sh
conda activate base
# Optional for future Bash sessions
conda init bash
```



If everything goes well, then you can see the `(base)` before the prompt, which indicate the base environment:
```
(base) [heyunye@gc019 ~]$
```

# Select a channel for a new environment

```bash
conda create --override-channels -c conda-forge -n gwas python notebook jupyterlab ipykernel
conda activate gwas
```

# Conda User guide

For how to use conda, please check :
https://docs.conda.io/projects/conda/en/latest/user-guide/getting-started.html

## First GWAS

With Conda and Git installed, [clone the tutorial](../83_git_and_github/#clone-a-repository) if needed. Open the `GWASTutorial` directory that contains `environment.yml`. This is the repository root.

The core environment includes PLINK 1.9 and PLINK 2. Check package availability for your operating system and CPU. If a binary is unavailable, use a supported Linux environment or install the corresponding binary separately.

```bash
conda env create --file environment.yml
conda activate gwas-core
plink --version
plink2 --version
```

Keep `gwas-core` active for [sample data](../01_Dataset/#download), QC, PCA and association testing. In a new shell, run `conda activate gwas-core` again. Use `conda deactivate` when you finish.

## Optional environments

Create only the optional environments you need. The R environment covers SuSiE. Install TwoSampleMR separately as described in the MR chapter. The PRS notebook uses a Python 3.10 kernel.

```bash
conda env create --file environments/prs.yml
conda env create --file environments/r.yml
```

Other examples for a separate practice environment

```bash
#create a new python 3.9 virtual environment with the name "mypython39"
conda create -n mypython39 python=3.9

# activate the practice environment
conda activate mypython39
conda install pandas==1.5.2

# change back to base environment
conda deactivate

# list all packages in your current environment
conda list

# list all your current environments
conda env list
```

## Correction

- **2026-12-21 · A64** Separated installers, repository terms and kernel installation.
- **2026-12-21** Linked creation and activation commands to the supplied environment files.
- **2026-12-21** Kept the core environment active during the first GWAS and separated optional environments.
