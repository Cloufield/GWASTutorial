# Miniconda {#miniconda}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../80_miniconda/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


Conda 是一个开源的软件包和环境管理系统。

用它管理 Python 软件包十分方便。

# 下载 {#download}

!!! warning
    Conda 用于管理软件包和环境。Miniconda 和 Anaconda Distribution 是两种不同的安装程序。软件包、渠道和仓库服务的使用条款可能各不相同。请根据实际用途查阅[现行条款](https://www.anaconda.com/legal/terms/terms-of-service)以及所在机构签订的协议。

请参照以下安装说明。
https://docs.anaconda.com/miniconda/install/#quick-command-line-install

以 Linux x86-64 为例，先选定一个新的安装路径，再下载安装程序。

```
# Download the installer separately from the installation directory
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O ~/miniconda.sh
```

# 安装 {#install}

运行安装程序前，请将文件的校验值与发布方提供的值进行比对。以下示例假定你在 Linux x86-64 上首次安装 Miniconda，并使用 Bash。批量安装模式不会自动初始化 shell。

```bash
bash ~/miniconda.sh -b -p ~/miniconda3
source ~/miniconda3/etc/profile.d/conda.sh
conda activate base
# Optional for future Bash sessions
conda init bash
```



一切顺利的话，命令提示符前会出现 `(base)`，表示当前处于基础环境。
```
(base) [heyunye@gc019 ~]$
```

# 为新环境选择软件包渠道 {#select-a-channel-for-a-new-environment}

```bash
conda create --override-channels -c conda-forge -n gwas python notebook jupyterlab ipykernel
conda activate gwas
```

# Conda 用户指南 {#conda-user-guide}

关于 Conda 的用法，请参阅以下入门指南。
https://docs.conda.io/projects/conda/en/latest/user-guide/getting-started.html

## 第一次 GWAS {#first-gwas}

安装好 Conda 和 Git 后，如果还没有教程的本地副本，请先[克隆教程仓库](83_git_and_github.md#clone-a-repository)。进入 `GWASTutorial` 目录，确认其中有 `environment.yml`。这就是仓库根目录。

核心环境包含 PLINK 1.9 和 PLINK 2。请检查你的操作系统和 CPU 是否有对应的软件包。如果缺少可用的二进制文件，可以改用受支持的 Linux 环境，或另行安装对应的二进制文件。

```bash
conda env create --file environment.yml
conda activate gwas-core
plink --version
plink2 --version
```

处理[示例数据](01_Dataset.md#download)、进行质量控制（QC）、主成分分析（PCA）和关联检验时，请保持 `gwas-core` 处于激活状态。每次打开新的 shell 都要重新运行 `conda activate gwas-core`。完成后运行 `conda deactivate` 退出环境。

## 可选环境 {#optional-environments}

按需创建可选环境即可。R 环境包含 SuSiE。请按照孟德尔随机化（MR）一章的说明另行安装 TwoSampleMR。多基因风险评分（PRS）笔记本使用 Python 3.10 内核。

```bash
conda env create --file environments/prs.yml
conda env create --file environments/r.yml
```

以下示例演示如何创建和使用单独的练习环境。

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

## 更正记录 {#correction}

- **2026-12-21 · A64** 区分安装程序、仓库使用条款和内核安装步骤。
- **2026-12-21** 说明如何使用随附的环境文件创建并激活环境。
- **2026-12-21** 明确首次 GWAS 期间应持续激活核心环境，并将可选环境单列。
