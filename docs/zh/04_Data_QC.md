---
module_id: 04_Data_QC
type: hands_on
title: 基因型数据质控
prerequisites: [01_Dataset, 03_Data_formats]
produces: [sample_data.clean]
primary_script: run_QC.sh
tools: [plink, plink2]
concepts:
  - quality control
  - minor allele frequency
  - Hardy-Weinberg equilibrium
  - linkage disequilibrium
---

# PLINK 基础 {#plink-basics}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../04_Data_QC/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


本章介绍如何用 PLINK 对基因型数据进行质量控制（quality control，QC）。PLINK 是复杂性状基因组学中最常用的软件之一。感谢 [PLINK 1.9](https://www.cog-genomics.org/plink/1.9/credits) 和 [PLINK 2](https://www.cog-genomics.org/plink/2.0/credits) 的开发者！

---


**本页目录**

[TOC]

---


## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **软件：PLINK 1.9**（`plink`）和 **PLINK 2**（`plink2`）。安装后将两者加入 `PATH`（见 [PLINK 1.9 和 2 的安装](#plink-192-installation)）。
    - **数据：教程基因型数据（PLINK 二进制格式）**。约 100 万个变异、504 个东亚（EAS）样本。用 [01_Dataset](01_Dataset.md) 中的 `download_sampledata.sh` 获取（见[下载基因型数据](#download-genotype-data)）。

---


### 安装 PLINK 1.9 和 PLINK 2 {#plink-192-installation}

如果 [gwas-core](80_miniconda.md#first-gwas) 环境中已有 `plink` 和 `plink2`，可直接[准备样本数据](#download-genotype-data)。否则请按以下步骤手动安装。

先创建几个目录来存放所需工具。


!!! example "创建目录"
    ```bash
    cd ~
    mkdir tools
    cd tools
    mkdir bin
    mkdir plink
    mkdir plink2
    ```
    <img width="937" alt="image" src="https://user-images.githubusercontent.com/40289485/160745597-c6f4204a-d786-4af1-9041-f1531cbbe584.png">

各工具可下载到相应的目录中。

`bin` 目录用于存放指向各工具可执行文件的符号链接。

这样便于管理路径和工具，只需把 `bin` 目录加入环境变量 PATH。

---

### 下载并解压 PLINK 1.9 和 PLINK 2 {#download-plink19-and-plink2-and-then-unzip}
打开 PLINK 网站下载软件。这里两个版本都会用到。

从以下网页分别下载 PLINK 1.9 和 PLINK 2，放入对应目录。

- PLINK1.9 : [https://www.cog-genomics.org/plink/](https://www.cog-genomics.org/plink/)
- PLINK2 : [https://www.cog-genomics.org/plink/2.0/](https://www.cog-genomics.org/plink/2.0/)

!!! info
    使用 Mac 或 Windows 时，请下载对应版本。本教程使用 Linux 系统和 Linux 版 PLINK。

在 PLINK 网站找到合适的版本，右键复制链接地址。

!!! example "下载 PLINK 2（Linux AVX2 AMD）"
    ```bash
    cd ~/tools/plink2
    wget https://s3.amazonaws.com/plink2-assets/alpha5/plink2_linux_amd_avx2_20231212.zip
    unzip plink2_linux_amd_avx2_20231212.zip
    ```
用同样的方法下载 PLINK 1.9。

!!! example "下载 PLINK 1.9（Linux 64 位）"
    ```bash
    cd ~/tools/plink
    wget https://s3.amazonaws.com/plink1-assets/plink_linux_x86_64_20231211.zip
    unzip plink_linux_x86_64_20231211.zip
    ```

!!! tip "PLINK 1.9 和 PLINK 2 的主要区别"

    **性能和文件格式**

    - PLINK 2 速度更快、内存占用更小，在大型数据集上尤为明显。
    - 除了传统的 `.bed/.bim/.fam` 格式，PLINK 2 还支持新格式（`.pgen`、`.pvar`、`.psam`）。
    - PLINK 2 原生支持多等位变异。

    **等位基因的定义**

    - PLINK 1.9 根据数据集中的频率区分**主要和次要等位基因**（A1/A2）。
    - PLINK 2 根据参考基因组区分**参考和替代等位基因**（REF/ALT）。
    - 因此，PLINK 1.9 的次要等位基因频率（MAF）范围为 [0, 0.5]，PLINK 2 的 ALT 频率范围为 [0, 1]。

    **命令语法**

    - 多数基本命令相似，但 PLINK 2 更新了部分操作的语法。
    - PLINK 2 和 PLINK 1.9 一样用 `--bfile` 指定二进制文件，也支持用 `--pfile` 指定 pgen 格式。

    **功能**

    - PLINK 2 提供 KING-robust 亲缘系数估计方法，受群体结构影响较小。
    - 两个版本支持的部分高级功能可能有所不同。
    - 标准质控流程仍广泛使用 PLINK 1.9，相关文档也很详尽。

    **如何选择版本**

    - 要兼容现有流程并充分利用已有文档，可用 PLINK 1.9。
    - 要快速处理大规模数据或分析多等位变异，可用 PLINK 2。

---

### 创建符号链接 {#create-symbolic-links}

下载并解压后，为 PLINK 二进制文件创建符号链接，将链接放到 `~/tools/bin/` 下。

!!! example "创建符号链接"
    ```bash
    cd ~
    ln -s ~/tools/plink2/plink2 ~/tools/bin/plink2
    ln -s ~/tools/plink/plink ~/tools/bin/plink
    ```

---

### 设置环境变量 PATH {#add-paths-to-the-environment-path}

将 `~/tools/bin/` 加入环境变量 PATH。

!!! example

    ```bash
    export PATH=$PATH:~/tools/bin/
    ```
    该命令只在当前 shell 中添加路径。

    重启终端后设置会失效。可将其写入 Bash 配置文件，运行以下命令。

    ```
    echo "export PATH=$PATH:~/tools/bin/" >> ~/.bashrc
    ```

    这会在 `.bashrc` 末尾添加一行命令，每次启动新的 Bash shell 都会执行。

设置完成后，检查 PLINK 是否安装成功。

!!! example "检查 PLINK 是否安装成功"

    ```bash
    plink
    PLINK v1.90b7.2 64-bit (11 Dec 2023)           www.cog-genomics.org/plink/1.9/
    (C) 2005-2023 Shaun Purcell, Christopher Chang   GNU General Public License v3

    plink <input flag(s)...> [command flag(s)...] [other flag(s)...]
    plink --help [flag name(s)...]

    Commands include --make-bed, --recode, --flip-scan, --merge-list,
    --write-snplist, --list-duplicate-vars, --freqx, --missing, --test-mishap,
    --hardy, --mendel, --ibc, --impute-sex, --indep-pairphase, --r2, --show-tags,
    --blocks, --distance, --genome, --homozyg, --make-rel, --make-grm-gz,
    --rel-cutoff, --cluster, --pca, --neighbour, --ibs-test, --regress-distance,
    --model, --bd, --gxe, --logistic, --dosage, --lasso, --test-missing,
    --make-perm-pheno, --tdt, --qfam, --annotate, --clump, --gene-report,
    --meta-analysis, --epistasis, --fast-epistasis, and --score.

    "plink --help | more" describes all functions (warning: long).
    ```

    ```bash
    plink2
    PLINK v2.00a5.9LM AVX2 AMD (12 Dec 2023)       www.cog-genomics.org/plink/2.0/
    (C) 2005-2023 Shaun Purcell, Christopher Chang   GNU General Public License v3

    plink2 <input flag(s)...> [command flag(s)...] [other flag(s)...]
    plink2 --help [flag name(s)...]

    Commands include --rm-dup list, --make-bpgen, --export, --freq, --geno-counts,
    --sample-counts, --missing, --hardy, --het, --fst, --indep-pairwise, --ld,
    --sample-diff, --make-king, --king-cutoff, --pmerge, --pgen-diff,
    --write-samples, --write-snplist, --make-grm-list, --pca, --glm, --adjust-file,
    --gwas-ssf, --clump, --score, --variant-score, --genotyping-rate, --pgen-info,
    --validate, and --zst-decompress.

    "plink2 --help | more" describes all functions.
    ```

到这里，PLINK 1.9 和 PLINK 2 就都安装好了。

---

### 下载基因型数据 {#download-genotype-data}

[第 01 章](01_Dataset.md) 的 ZIP 压缩包包含千人基因组计划第三阶段的 504 个东亚样本和约 120 万个变异。质控前，在仓库根目录校验并解压本地副本。若已在第 01 章完成，可直接查看[完整质控脚本](#sample-script)。

!!! example "准备样本数据"

    ```bash
    bash 01_Dataset/download_sampledata.sh --offline
    ```

    将得到以下三个 PLINK 文件。

    ```
    -rw-r--r-- 1 yunye yunye 149M Dec 26 13:25 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bed
    -rw-r--r-- 1 yunye yunye  40M Dec 26 13:25 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
    -rw-r--r-- 1 yunye yunye  13K Dec 26 13:25 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.fam
    ```

    查看 bim 文件

    ```bash
    head 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
    1       1:14930:A:G     0       14930   G       A
    1       1:15774:G:A     0       15774   A       G
    1       1:15777:A:G     0       15777   G       A
    1       1:57292:C:T     0       57292   T       C
    1       1:77874:G:A     0       77874   A       G
    1       1:87360:C:T     0       87360   T       C
    1       1:92917:T:A     0       92917   A       T
    1       1:104186:T:C    0       104186  T       C
    1       1:125271:C:T    0       125271  C       T
    1       1:232449:G:A    0       232449  A       G
    ```

    查看 fam 文件
    ```bash
    head 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.fam
    HG00403 HG00403 0 0 0 -9
    HG00404 HG00404 0 0 0 -9
    HG00406 HG00406 0 0 0 -9
    HG00407 HG00407 0 0 0 -9
    HG00409 HG00409 0 0 0 -9
    HG00410 HG00410 0 0 0 -9
    HG00419 HG00419 0 0 0 -9
    HG00421 HG00421 0 0 0 -9
    HG00422 HG00422 0 0 0 -9
    HG00428 HG00428 0 0 0 -9
    ```

---


## PLINK 教程 {#plink-tutorial}

如需手动运行示例，请从仓库根目录按下方命令进入 `04_Data_QC` 一次，后续操作均在此目录执行。也可直接运行[完整脚本](#sample-script)。

详情见 [PLINK 1.9](https://www.cog-genomics.org/plink/1.9/) 和 [PLINK 2](https://www.cog-genomics.org/plink/2.0/) 官网。

本教程将介绍以下功能。

1. 计算缺失率和检出率
2. 计算等位基因频率
3. 进行哈迪–温伯格平衡精确检验
4. 应用过滤条件
5. 进行连锁不平衡剪枝
6. 计算近交系数 F
7. 筛选样本与单核苷酸多态性（SNP）位点（extract/exclude/keep/remove）
8. 估计 IBD / PI_HAT
9. 计算连锁不平衡
10. 管理数据（make-bed/recode）

本章所有示例代码和结果都在 `./04_Data_QC` 中。

---

### 质控步骤汇总 {#qc-step-summary}

!!! info "质控步骤汇总"
    |质控步骤|PLINK 选项|常用排除阈值|
    |-|-|-|
    |SNP 缺失率| `--geno`、`--missing` | 缺失率 > 0.01（0.02 或 0.05） |
    |样本缺失率| `--mind`、`--missing` | 缺失率 > 0.01（0.02 或 0.05） |
    |次要等位基因频率| `--freq`、`--maf` |maf < 0.01|
    |样本亲缘关系| `--genome` |pi_hat > 0.2，用于排除二级亲属|
    |哈迪–温伯格平衡| `--hwe`、`--hardy`|hwe < 1e-6|
    |近交系数 F|`--het`|偏离均值超过 3 个标准差|

先计算模拟数据的一些基本统计量。

---

### 缺失率与检出率 {#missing-rate-call-rate}

首先了解数据缺失率。通常要同时查看样本和 SNP 的缺失率，才能选择阈值并剔除低质量样本和 SNP。(https://www.cog-genomics.org/plink/1.9/basic_stats#missing)

- **样本缺失率**指某个个体在全部 SNP 中缺失的基因型比例。
- **SNP 缺失率**指某个 SNP 在全部样本中缺失的基因型比例。

!!! info "缺失率与检出率"

    假设共有 N 个样本，每个样本有 M 个 SNP。

    对于样本 $j$

    $$Sample\ Missing\ Rate_{j} = {{N_{missing\ SNPs\ for\ j}}\over{M}} = 1 - Call\ Rate_{sample, j}$$

    对于 SNP $i$

    $$SNP\ Missing\ Rate_{i} = {{N_{missing\ samples\ at\ i}}\over{N}} = 1 - Call\ Rate_{SNP, i}$$

输入为 PLINK 的 bed/bim/fam 文件。三者通常共用前缀，只需将此前缀传给 `--bfile` 选项。

---

### PLINK 语法 {#plink-syntax}

!!! info "PLINK 语法"
    ![示意图](https://user-images.githubusercontent.com/40289485/161413684-a128b87f-fb79-4b13-a7b5-acfa997c4421.png)

用 `--missing` 指示 PLINK 计算 `--bfile` 所指定数据集中的缺失率。

!!! example "计算缺失率"

    ```bash
    cd 04_Data_QC
    genotypeFile="../01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing" #!!! Please add your own path here.  "1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing" is the prefix of PLINK bed file. 
    
    plink \
    	--bfile ${genotypeFile} \
    	--missing \
    	--out plink_results
    ```
    记得为 `${genotypeFile}` 赋值。

这段代码生成 `plink_results.imiss` 和 `plink_results.lmiss` 两个文件，分别记录样本和 SNP 的缺失率。

查看 `.imiss` 文件，最后一列就是各样本的缺失率。我们选取的千人基因组计划原始数据中没有缺失的 SNP。为方便教学，我们随机将部分基因型设为缺失。

```bash
# missing rate for each sample
head plink_results.imiss
    FID       IID MISS_PHENO   N_MISS   N_GENO   F_MISS
HG00403   HG00403          Y    10020  1235116 0.008113
HG00404   HG00404          Y     9192  1235116 0.007442
HG00406   HG00406          Y    15751  1235116  0.01275
HG00407   HG00407          Y    14653  1235116  0.01186
HG00409   HG00409          Y     5667  1235116 0.004588
HG00410   HG00410          Y     6066  1235116 0.004911
HG00419   HG00419          Y    20000  1235116  0.01619
HG00421   HG00421          Y    17542  1235116   0.0142
HG00422   HG00422          Y    18608  1235116  0.01507
```

```bash
# missing rate for each SNP
head plink_results.lmiss
 CHR              SNP   N_MISS   N_GENO   F_MISS
   1      1:14930:A:G        2      504 0.003968
   1      1:15774:G:A        3      504 0.005952
   1      1:15777:A:G        3      504 0.005952
   1      1:57292:C:T        6      504   0.0119
   1      1:77874:G:A        3      504 0.005952
   1      1:87360:C:T        1      504 0.001984
   1      1:92917:T:A        7      504  0.01389
   1     1:104186:T:C        3      504 0.005952
   1     1:125271:C:T        2      504 0.003968

```

!!! example "样本缺失率与 SNP 缺失率的分布"

    注意，本例按每个个体的正态分布模拟缺失值。

    交互图可平移、缩放，悬停查看计数。上图为样本缺失率，下图为 SNP 缺失率。先运行 `plink --missing`，再在本目录下用 `python3 plot_missing_rate_interactive.py` 重新绘图。若已有相应的 PLINK 输出，同一脚本还会生成 [F_het 图](#inbreeding-f-coefficient) 和 [LD r² 热图](#ld-calculation)。

    <iframe src="../assets/plots/04_data_qc/missing_rate_distributions.html" width="100%" height="740" style="border:0;" title="样本及 SNP 缺失率分布"></iframe>


表头含义见 [PLINK 文档](https://www.cog-genomics.org/plink/1.9/formats)。

---

### 等位基因频率 {#allele-frequency}

等位基因在特定群体中的频率是 SNP 的重要统计量。许多下游分析都以等位基因频率差异为基础。

通常可根据次要等位基因频率（minor allele frequency，MAF）将变异分为三类。

1. **常见变异**：MAF>=0.05
2. **低频变异**：0.01<=MAF<0.05
3. **罕见变异**：MAF<0.01

!!! info "如何计算次要等位基因频率（MAF）"

    假设某 SNP 的参考等位基因（REF）为 A，替代等位基因（ALT）为 B，可能的基因型有 AA、AB 和 BB。在含 N 个样本（2N 个等位基因）的群体中，$N = N_{AA} + N_{AB} + N_{BB}$。

    - A 等位基因数为 $N_A = 2 \times N_{AA} + N_{AB}$
    - B 等位基因数为 $N_B = 2 \times N_{BB} + N_{AB}$

    因此可算出等位基因频率。

    - 参考等位基因频率为 $AF_{REF}= {{N_A}\over{N_A + N_B}}$
    - 替代等位基因频率为 $AF_{ALT}= {{N_B}\over{N_A + N_B}}$

    该 SNP 在此群体中的 MAF 定义如下。

    $MAF = min( AF_{REF}, AF_{ALT} )$

根据下游分析的目的，可以选择不同的变异集合。例如，主成分分析（PCA）可以只使用常见变异，基因水平检验可以只使用罕见变异。

用 PLINK 1.9 即可计算输入数据中各变异的 MAF。

!!! example "用 PLINK 1.9 计算各变异的 MAF"
    ```bash
    plink \
    	--bfile ${genotypeFile} \
    	--freq \
    	--out plink_results
    ```

    ```bash
    # results from plink1.9
    head plink_results.frq
    CHR              SNP   A1   A2          MAF  NCHROBS
    1      1:14930:A:G    G    A       0.4133     1004
    1      1:15774:G:A    A    G      0.02794     1002
    1      1:15777:A:G    G    A      0.07385     1002
    1      1:57292:C:T    T    C       0.1054      996
    1      1:77874:G:A    A    G      0.01996     1002
    1      1:87360:C:T    T    C      0.02286     1006
    1      1:92917:T:A    A    T     0.003018      994
    1     1:104186:T:C    T    C        0.499     1002
    1     1:125271:C:T    C    T      0.03088     1004
    ```

接下来，用 PLINK 2 运行相同选项，比较结果。

!!! example "用 PLINK 2 计算各变异的替代等位基因频率"
    ```bash
    plink2 \
            --bfile ${genotypeFile} \
            --freq \
            --out plink_results
    ```

    ```bash
    # results from plink2
    head plink_results.afreq
    #CHROM  ID      REF     ALT     PROVISIONAL_REF?        ALT_FREQS       OBS_CT
    1       1:14930:A:G     A       G       Y       0.413347        1004
    1       1:15774:G:A     G       A       Y       0.0279441       1002
    1       1:15777:A:G     A       G       Y       0.0738523       1002
    1       1:57292:C:T     C       T       Y       0.105422        996
    1       1:77874:G:A     G       A       Y       0.0199601       1002
    1       1:87360:C:T     C       T       Y       0.0228628       1006
    1       1:92917:T:A     T       A       Y       0.00301811      994
    1       1:104186:T:C    T       C       Y       0.500998        1002
    1       1:125271:C:T    C       T       Y       0.969124        1004
    ```

这里要注意概念上的区别。

PLINK 1.9 使用次要（A1）和主要（A2）等位基因的概念，PLINK 2 则使用参考（REF）和替代（ALT）等位基因的概念。

- **主要／次要**：在给定群体中，主要等位基因的频率最高，次要等位基因的频率较低（多等位变异取第二高）。因此，同一 SNP 在不同群体中的主要和次要等位基因可能不同。MAF 的范围为 [0,0.5]。
- **参考／替代**：参考等位基因（REF）由参考基因组决定，其余为替代等位基因（ALT）。对同一变异使用同一参考基因组时，不同群体的 REF 和 ALT 一致。参考等位基因在不同群体中可能是主要或次要等位基因。替代等位基因同理，因此其频率范围为 [0,1]。

---

### 哈迪–温伯格平衡精确检验 {#hardy-weinberg-equilibrium-exact-test}

SNP 质控除缺失率外，还需检查位点是否符合哈迪–温伯格平衡（Hardy-Weinberg equilibrium，HWE）。

`--hardy` 对每个变异做 HWE 精确检验。P 值偏小通常提示基因分型错误，也可能表明该变异受到自然选择。

以下命令对所有 SNP 计算 HWE 精确检验统计量。 (https://www.cog-genomics.org/plink/1.9/basic_stats#hardy)

!!! info
    假设有 N 个无亲缘关系的样本（2N 个等位基因）。
    在 HWE 下，给定等位基因计数，N 个样本中恰有 $n_{AB}$ 个样本的基因型为 AB 的**精确概率**如下。

    $$P(N_{AB} = n_{AB} | N, n_A) = {{2^{n_{AB}}}N!\over{n_{AA}!n_{AB}!n_{BB}!}} \times {{n_A!n_B!}\over{(2N)!}} $$

    计算 HWE 精确检验的 P 值时，将概率不高于实际观测构型概率的所有构型的概率相加。

    $$P_{HWE} = \sum_{n^{*}_AB} I[P(N_{AB} = n_{AB} | N, n_A) \geqq P(N_{AB} = n^{*}_{AB} | N, n_A)] \times P(N_{AB} = n^{*}_{AB} | N, n_A)$$

    $I(x)$ 是示性函数。若 x 为真，$I(x) = 1$，否则 $I(x) = 0$。

    参考文献：Wigginton, J. E., Cutler, D. J., & Abecasis, G. R. (2005). A note on exact tests of Hardy-Weinberg equilibrium. The American Journal of Human Genetics, 76(5), 887-893. [链接](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1199378/)

!!! example "用 Python 对单个 SNP 做 HWE 精确检验"

    此 Python 代码改写自 [Jeremy McRae 的实现](https://github.com/jeremymcrae/snphwe/blob/master/src/snp_hwe.cpp)。原始文献为 Wigginton, JE, Cutler, DJ, and Abecasis, GR (2005) A Note on Exact Tests of Hardy-Weinberg Equilibrium. AJHG 76: 887-893
    ```python
    def snphwe(obs_hets: int, obs_hom1: int, obs_hom2: int) -> float:
        """Return a two-sided HWE exact P value from nonnegative call counts."""
        if min(obs_hets, obs_hom1, obs_hom2) < 0 or obs_hets + obs_hom1 + obs_hom2 == 0:
            raise ValueError("Supply nonnegative counts and at least one call")
        obs_minor_homs = min(obs_hom1, obs_hom2)
        obs_major_homs = max(obs_hom1, obs_hom2)

        rare = 2 * obs_minor_homs + obs_hets
        genotypes = obs_hets + obs_major_homs + obs_minor_homs

        probs = [0.0 for i in range(rare +1)]

        mid = rare * (2 * genotypes - rare) // (2 * genotypes)
        if mid % 2 != rare%2:
            mid += 1

        probs[mid] = 1.0
        sum_p = 1 #probs[mid]

        curr_homr = (rare - mid) // 2
        curr_homc = genotypes - mid - curr_homr

        for curr_hets in range(mid, 1, -2):
            probs[curr_hets - 2] = probs[curr_hets] * curr_hets * (curr_hets - 1.0)/ (4.0 * (curr_homr + 1.0) * (curr_homc + 1.0))
            sum_p+= probs[curr_hets - 2]
            curr_homr += 1
            curr_homc += 1

        curr_homr = (rare - mid) // 2
        curr_homc = genotypes - mid - curr_homr

        for curr_hets in range(mid, rare-1, 2):
            probs[curr_hets + 2] = probs[curr_hets] * 4.0 * curr_homr * curr_homc/ ((curr_hets + 2.0) * (curr_hets + 1.0))
            sum_p += probs[curr_hets + 2]
            curr_homr -= 1
            curr_homc -= 1

        target = probs[obs_hets]
        p_hwe = 0.0
        for p in probs:
            if p <= target :
                p_hwe += p / sum_p

        return min(p_hwe,1)

    if __name__ == '__main__':
        # 1:14930:A:G has 502 called genotypes (4 GG, 407 GA, 91 AA).
        print(snphwe(407, 4, 91))  # approximately 4.864e-61
    ```


!!! example "用 PLINK 做 HWE 精确检验"
    ```bash
    plink \
    	--bfile ${genotypeFile} \
    	--hardy \
    	--out plink_results
    ```
    ```bash
    head plink_results.hwe
        CHR              SNP     TEST   A1   A2                 GENO   O(HET)   E(HET)            P
    1      1:14930:A:G  ALL(NP)    G    A             4/407/91   0.8108    0.485    4.864e-61
    1      1:15774:G:A  ALL(NP)    A    G             0/28/473  0.05589  0.05433            1
    1      1:15777:A:G  ALL(NP)    G    A             1/72/428   0.1437   0.1368       0.5053
    1      1:57292:C:T  ALL(NP)    T    C             3/99/396   0.1988   0.1886       0.3393
    1      1:77874:G:A  ALL(NP)    A    G             0/20/481  0.03992  0.03912            1
    1      1:87360:C:T  ALL(NP)    T    C             0/23/480  0.04573  0.04468            1
    1      1:92917:T:A  ALL(NP)    A    T              0/3/494 0.006036 0.006018            1
    1     1:104186:T:C  ALL(NP)    T    C            74/352/75   0.7026      0.5    6.418e-20
    1     1:125271:C:T  ALL(NP)    C    T             1/29/472  0.05777  0.05985       0.3798
    ```

---

### 应用过滤条件 {#applying-filters}

前面用 PLINK 计算了基本统计量。某些分析只需剔除低质量样本或 SNP，无需输出每个样本和 SNP 的统计量。

例如，可以采用以下过滤条件。

- `--maf 0.01` 排除 maf<0.01 的 SNP。
- `--geno 0.02` 排除缺失率超过 0.02 的变异。
- `--mind 0.02` 排除缺失率超过 0.02 的样本。
- `--hwe 1e-6` 排除 HWE 精确检验 P 值低于指定阈值的变异。注意，处理病例对照数据时，通常忽略病例及表型缺失的样本。 (见 https://www.cog-genomics.org/plink/1.9/filter#hwe)

下一个 LD 剪枝示例将使用这些条件。

---

### 连锁不平衡剪枝 {#ld-pruning}

SNP 间常存在较强的连锁不平衡（linkage disequilibrium，LD）。有些分析无需全部 SNP，去除冗余位点可避免遗传参数估计偏倚。例如，估计亲缘关系时只使用 LD 剪枝后保留的 SNP。

`--indep-pairwise 50 5 0.2` 可降低局部两两 LD，但保留下来的 SNP 仍可能相关。

!!! info "`--indep-pairwise x y z` 的含义"

    - 取包含 `x` 个 SNP 的窗口。
    - 在窗口内对基因型相关系数平方 $r^2 > z$ 的 SNP 对进行剪枝。
    - 窗口向前移动 `y` 个 SNP，重复上述过程。

    详见 https://www.cog-genomics.org/plink/1.9/ld#indep

结合刚才介绍的过滤条件，运行以下命令。

!!! example
    ```bash
    plink \
    	--bfile ${genotypeFile} \
    	--maf 0.01 \
    	--geno 0.02 \
    	--mind 0.02 \
    	--hwe 1e-6 \
    	--indep-pairwise 50 5 0.2 \
    	--out plink_results
    ```
    命令生成 `plink_results.prune.in` 和 `plink_results.prune.out` 两个文件。
    `plink_results.prune.in` 是后续分析使用的 LD 剪枝后 SNP 集合。

    可在 PLINK 日志中查看各过滤条件剔除了多少变异。
    ```
    Total genotyping rate in remaining samples is 0.993916.
    108837 variants removed due to missing genotype data (--geno).
    --hwe: 9754 variants removed due to Hardy-Weinberg exact test.
    87149 variants removed due to minor allele threshold(s)
    (--maf/--max-maf/--mac/--max-mac).
    1029376 variants and 501 people pass filters and QC.
    ```

    查看剪枝后保留的 SNP 文件，每行只有一个 SNP ID。

    ```bash
    head plink_results.prune.in
    1:15774:G:A
    1:15777:A:G
    1:77874:G:A
    1:87360:C:T
    1:125271:C:T
    1:232449:G:A
    1:533113:A:G
    1:565697:A:G
    1:566933:A:G
    1:567092:T:C
    ```

---

### 近交系数 F {#inbreeding-f-coefficient}

接下来，根据样本杂合度检查近交系数 F (https://www.cog-genomics.org/plink/1.9/basic_stats#ibc)

英文说明中的 `-het` 指下方命令使用的 --het（注意两个短横线）。该选项计算每个样本常染色体纯合基因型的观测数和期望数。杂合度异常高或低可能提示样本污染，通常需要剔除相应个体。

!!! info "PLINK 如何计算近交系数 F"

    $$F = {{O(HOM) - E(HOM)}\over{ M - E(HOM)}}$$

    - $E(HOM)$ 表示纯合基因型期望数。
    - $O(HOM)$ 表示纯合基因型观测数。
    - M 表示 SNP 数。

    F 偏高可能提示近交程度较高。

    F 偏低可能提示样本 DNA 受到污染。

!!! warning "这些计算未考虑 LD，因此需预先进行 LD 剪枝。"

!!! example "计算近交系数 F"

    ```bash
    plink \
    	--bfile ${genotypeFile} \
        --extract plink_results.prune.in \
    	--het \
    	--out plink_results
    ```

    查看输出

    ```bash
    head plink_results.het
        FID       IID       O(HOM)       E(HOM)        N(NM)            F
    HG00403   HG00403       180222    1.796e+05       217363      0.01698
    HG00404   HG00404       180127    1.797e+05       217553      0.01023
    HG00406   HG00406       178891    1.789e+05       216533   -0.0001138
    HG00407   HG00407       178992     1.79e+05       216677   -0.0008034
    HG00409   HG00409       179918    1.801e+05       218045    -0.006049
    HG00410   HG00410       179782    1.801e+05       218028    -0.009268
    HG00419   HG00419       178362    1.783e+05       215849     0.001315
    HG00421   HG00421       178222    1.785e+05       216110    -0.008288
    HG00422   HG00422       178316    1.784e+05       215938      -0.0022
    ```

常见做法是剔除 F 偏离均值超过 3 个标准差（SD）的样本。部分研究采用固定阈值，如 ±0.15 或 ±0.2。

!!! warning "计算 F 通常只使用 [LD 剪枝后保留的 SNP](#ld-pruning)。"

可以绘制 F 的分布图。

!!! example "样本数据中 $F_{het}$ 的分布"

    交互式直方图支持平移、缩放和悬停查看计数。虚线表示下文采用的 ±0.1 阈值。先运行 `plink --het`，再在本目录下用 `python3 plot_missing_rate_interactive.py` 重新绘图。

    <iframe src="../assets/plots/04_data_qc/f_het_distribution.html" width="100%" height="540" style="border:0;" title="近交系数 F 分布"></iframe>


为简便起见，这里将 $F_{het}$ 的阈值设为 ±0.1。

!!! example "用 awk 列出 F 值异常的个体"
    ```
    # only one sample
    awk 'NR>1 && $6>0.1 || $6<-0.1 {print $1,$2}' plink_results.het > high_het.sample
    ```

---

### 筛选样本和 SNP（extract/exclude/keep/remove） {#sample-snp-filtering-extractexcludekeepremove}
有时只需分析原始数据中的一部分样本或 SNP。
用 `--extract` 或 `--exclude` 选取或排除 SNP，用 `--keep` 或 `--remove` 选取或排除样本。

`--keep` 或 `--remove` 的输入是含有样本 FID 和 IID 的文件名。
`--extract` 或 `--exclude` 的输入是 SNP 列表文件名。

```bash
head plink_results.prune.in
1:15774:G:A
1:15777:A:G
1:77874:G:A
1:87360:C:T
1:125271:C:T
1:232449:G:A
1:533113:A:G
1:565697:A:G
1:566933:A:G
1:567092:T:C
```

---

### IBD、PI_HAT 与亲缘系数 {#ibd-pi_hat-kinship-coefficient}

亲缘关系质控以**同祖同源（identity by descent，IBD）**为基础。**PLINK 1** 用 **`--genome`** 输出的 **PI_HAT** 描述样本对的关系。**PLINK 2** 则主要使用 **KING-robust 亲缘系数**（`--make-king`），并用 **`--king-cutoff`** 筛除近亲，详见[样本距离和亲缘关系矩阵](https://www.cog-genomics.org/plink/2.0/distance)。

!!! note "IBS 与 IBD 的区别"

    *状态相同*（identity by state，IBS）指两个等位基因在某标记上*看起来相同*（核苷酸相同），可能源于共同祖先，也可能只是因为该等位基因在群体中很常见。*同祖同源*（IBD）则指两者来自共同祖先的*同一个等位基因拷贝*，反映谱系上的亲缘关系。

!!! note "亲缘系数（φ）、关系系数（r）、PI_HAT 与近交系数（f）"

    这些指标涉及的**个体**和**随机抽取的对象**不同。

    | 指标 | 符号 | 对象 | 含义 |
    |----------|--------|-----|------------------|
    | **亲缘系数**（Malécot） | φ | **两个**个体 *A*、*B* | 在同一常染色体位点，分别从 *A*、*B* 随机抽取一个等位基因，两者**同祖同源**的概率。下表 **KING kinship** 列使用这一尺度（重复样本**约为 0.5**）。 |
    | **关系系数** | *r* | **两个**个体 | 一个个体的分离遗传物质中，预期与另一个体同祖同源的**比例**。对**非近交**个体对，**r = 2φ**。例如，亲子或同胞的 **r ≈ 0.5**、**φ ≈ 0.25**，堂表兄弟姐妹的 **r ≈ 0.125**、**φ ≈ 0.0625**。 |
    | **PI_HAT**（PLINK 1 `--genome`） | *π̂* | **两个**个体 | 由 `--genome` 计算 **P(Z1)/2 + P(Z2)**。在理想非近交谱系中，**PI_HAT ≈ *r***，对应下表 **PI_HAT** 列。 |
    | **近交系数** | *f*、*F* | **一个**个体 | 某个位点的**两个等位基因**彼此**同祖同源**的概率（谱系上的同祖纯合）。父母无亲缘关系且均非近交时 **f = 0**。近亲婚配增大 *f*，如堂表兄弟姐妹所生子女常有 **f ≈ 1/16**。近交会改变部分个体对的 *r* / φ，许多 GWAS 流程假设 **f ≈ 0**。 |

!!! note "谱系期望值（常染色体，无近交）"

    以下是理想**非近交**个体对的期望值。实际 GWAS 的估计值在这些数值附近波动。

    | 关系 | 亲属级别 | PI_HAT | KING 亲缘系数 |
    |--------------|--------|--------|--------------|
    | 无亲缘关系 | — | 0 | 0 |
    | 亲子 | 一级 | 0.5 | 0.25 |
    | 同父同母的兄弟姐妹 | 一级 | 0.5 | 0.25 |
    | 同父异母或同母异父的兄弟姐妹 | 二级 | 0.25 | 0.125 |
    | 祖孙 | 二级 | 0.25 | 0.125 |
    | 叔伯姑舅姨与侄甥辈 | 二级 | 0.25 | 0.125 |
    | 堂表兄弟姐妹 | 三级 | 0.125 | 0.0625 |
    | 同卵（MZ）双胞胎或重复 DNA 样本 | — | 1 | 0.5 |

**如何读这两列**　**KING 亲缘系数**用 Malécot 的 **φ** 尺度表示，重复样本为 **0.5**，亲属级别每增加一级数值减半。由于 **PI_HAT ≈ *r*** 且 **r = 2φ**，在理想情况下 **PI_HAT ≈ 2 × KING 亲缘系数**。实际 SNP 估计值不会完全吻合。


---

#### PLINK 1 的 `--genome` 与 PI_HAT {#plink-1-genome-and-pi_hat}

**PI_HAT** 估计两个个体同祖同源的**等位基因比例**（0–1），计算式为 **`P(Z1)/2 + P(Z2)`**（Z0、Z1、Z2 见 `.genome`）。无亲缘关系的个体对接近 0。质控时可据此发现隐性亲缘关系。

!!! info "PLINK 如何估计 IBD"

    IBS 共享的先验概率可建模如下。

    $$P(I=i) = \sum^{z=i}_{z=0}P(I=i|Z=z)P(Z=z)$$

    - I 表示 IBS 状态（I = 0、1 或 2）。
    - Z 表示 IBD 状态（Z = 0、1 或 2）。
    - $P(I|Z)$ 是等位基因频率的函数。PLINK 对所有 SNP 取平均，得到 $P(I|Z)$ 的期望值。

    因此，同祖同源的等位基因比例（$\hat{\pi}$）可估计如下。

    $$\hat{\pi} = {{P(Z=1)}\over{2}} + P(Z=2)$$

`--genome` 综合全基因组 IBS 和等位基因频率（仅凭 IBS 不能确定 IBD）。强 LD 可能造成偏倚，**应先进行 LD 剪枝**。用 **`--extract`** 指定剪枝后保留的 SNP 列表。

!!! example "估计 IBD（PLINK 1 `--genome`）"
    ```bash
    plink \
        --bfile ${genotypeFile} \
    	--extract plink_results.prune.in \
        --genome \
        --out plink_results
    ```

    各列的完整定义见 PLINK 的 IBD 文档 https://www.cog-genomics.org/plink/1.9/ibd
    ```bash
    head plink_results.genome
        FID1     IID1     FID2     IID2 RT    EZ      Z0      Z1      Z2  PI_HAT PHE       DST     PPC   RATIO
    HG00403  HG00403  HG00404  HG00404 UN    NA  1.0000  0.0000  0.0000  0.0000  -1  0.858562  0.3679  1.9774
    HG00403  HG00403  HG00406  HG00406 UN    NA  0.9805  0.0044  0.0151  0.0173  -1  0.858324  0.8183  2.0625
    HG00403  HG00403  HG00407  HG00407 UN    NA  0.9790  0.0000  0.0210  0.0210  -1  0.857794  0.8034  2.0587
    HG00403  HG00403  HG00409  HG00409 UN    NA  0.9912  0.0000  0.0088  0.0088  -1  0.857024  0.2637  1.9578
    HG00403  HG00403  HG00410  HG00410 UN    NA  0.9699  0.0235  0.0066  0.0184  -1  0.858194  0.6889  2.0335
    HG00403  HG00403  HG00419  HG00419 UN    NA  1.0000  0.0000  0.0000  0.0000  -1  0.857643  0.8597  2.0745
    HG00403  HG00403  HG00421  HG00421 UN    NA  0.9773  0.0218  0.0010  0.0118  -1  0.857276  0.2186  1.9484
    HG00403  HG00403  HG00422  HG00422 UN    NA  0.9880  0.0000  0.0120  0.0120  -1  0.857224  0.8277  2.0652
    HG00403  HG00403  HG00428  HG00428 UN    NA  0.9801  0.0069  0.0130  0.0164  -1  0.858162  0.9812  2.1471
    ```

---

#### PLINK 2 的 KING 亲缘系数与 `--king-cutoff` {#plink-2-king-kinship-and-king-cutoff}

**PLINK 2** 未重新实现 **`--genome`**。它支持 **`--make-rel`** 等遗传关系矩阵（GRM）输出，也提供 **KING-robust** 的 **`--make-king`** 和 **`--make-king-table`**（通常用于替代 **`--genome`**），还可用 **`--king-cutoff`** 筛除近亲。详见[距离矩阵](https://www.cog-genomics.org/plink/2.0/distance)。

与单纯基于 IBS 的亲缘关系估计相比，**KING-robust** 估计量（Manichaikul 等，2010）**对群体分层较不敏感**，这对多祖源队列尤为重要。PLINK 2 据此筛除近亲。完整选项见 [KING-robust 亲缘系数（`--make-king`）](https://www.cog-genomics.org/plink/2.0/distance#make_king)。

!!! info "KING-robust 亲缘系数估计量"

    Manichaikul, A., Mychaleckyj, J. C., Rich, S. S., Daly, K., Sale, M., & Chen, W. M. (2010). Robust relationship inference in genome-wide association studies. Bioinformatics, 26(22), 2867-2873.

**`--king-cutoff`** 使用上述谱系期望值中的 **KING 亲缘系数**尺度（**φ**）。给定阈值 *t*，从**亲缘系数 > *t* 的每对样本中剔除一个样本**（用贪心算法近似求解[最大独立集](https://en.wikipedia.org/wiki/Independent_set_%28graph_theory%29)）。单独使用时，指定 **`--out king_pruned`** 将输出 **`king_pruned.king.cutoff.in.id`**（保留）和 **`king_pruned.king.cutoff.out.id`**（剔除）等样本列表。若要尝试多个阈值，可输入预先计算的 **`--make-king`** 二进制文件前缀，或用 **`--king-cutoff-table`** 读取 **`--make-king-table`** 产生的 **`.kin0`** 文件，无需重新计算所有样本对。详见 [`--king-cutoff`](https://www.cog-genomics.org/plink/2.0/distance#king_cutoff)。

!!! example "用 PLINK 2 的 `--king-cutoff` 筛除近亲"
    ```bash
    plink2 \
        --bfile ${genotypeFile} \
        --king-cutoff 0.0884 \
        --out king_pruned
    # king_pruned.king.cutoff.in.id  → samples to keep
    # king_pruned.king.cutoff.out.id → samples removed
    ```

!!! example "选择 `--king-cutoff` 时常用的 KING 阈值"

    先指定允许的最大亲缘系数，再**筛除近亲**，确保**保留的任意样本对**均不超过该值（**`--king-cutoff`** 从每个超阈值的样本对中剔除一个）。下列阈值近似等于相邻两级亲缘系数期望值乘积的平方根。*t* **越小**，筛选**越严格**。仍需考虑噪声和群体结构。

    | KING 超过下列值时筛除 | 相邻期望值的乘积（再开平方） | 通常排除的关系（含更近亲属） | 约对应 PI_HAT* |
    |-------------------|------------|----------------------------------------------------------------|-----------|
    | ~0.354 | 0.5 × 0.25 | 重复样本或同卵双胞胎 | ~0.708 |
    | ~0.177 | 0.25 × 0.125 | 一级及以内 | ~0.354 |
    | ~0.0884 | 0.125 × 0.0625 | 二级及以内 | ~0.177 |
    | ~0.0442 | 0.0625 × 0.03125 | 三级及以内（如堂表兄弟姐妹） | ~0.088 |

    \*仅以谱系期望值示意 **2 × KING** 的换算，实际 `--genome` 与 KING 的结果会有差异。

教程数据中的样本彼此无亲缘关系，此处无需移除样本。请务必检查自己的数据。

---

### 计算 LD {#ld-calculation}

还可用现有数据估计一对 SNP 之间的 LD。

!!! info "详见 [LD 专题](19_ld.md)。"

PLINK 的 `--chr` 选项用于指定要分析的染色体。
要计算 22 号染色体上 SNP 间的 LD r²，运行以下命令。

!!! example "计算 22 号染色体上 SNP 间的 LD r²"

    ```bash
    plink \
    	    --bfile ${genotypeFile} \
            --chr 22 \
            --r2 \
            --out plink_results
    ```

    ```bash
    head plink_results.ld
     CHR_A         BP_A             SNP_A  CHR_B         BP_B             SNP_B           R2
    22     16069141   22:16069141:C:G     22     16071624   22:16071624:A:G     0.771226
    22     16069784   22:16069784:A:T     22     16149743   22:16149743:T:A     0.217197
    22     16069784   22:16069784:A:T     22     16150589   22:16150589:C:A     0.224992
    22     16069784   22:16069784:A:T     22     16159060   22:16159060:G:A       0.2289
    22     16149743   22:16149743:T:A     22     16150589   22:16150589:C:A     0.965109
    22     16149743   22:16149743:T:A     22     16152606   22:16152606:T:C     0.692157
    22     16149743   22:16149743:T:A     22     16159060   22:16159060:G:A     0.721796
    22     16149743   22:16149743:T:A     22     16193549   22:16193549:C:T     0.336477
    22     16149743   22:16149743:T:A     22     16212542   22:16212542:C:T     0.442424
    ```

!!! example "LD r² 热图（按基因组位置排列的前 10 个 SNP）"

    PLINK 1.9 的 `--r2` 默认窗口有限（10 个变异、1,000 kb），报告阈值为 0.2。该图选用输出中出现的前十个位置。此示例的 45 个不同配对中有 24 对未报告，空白并不等于 LD 为零。若区间较小，可对选定标记用 `--r2 square` 查看所有配对。

    <iframe src="../assets/plots/04_data_qc/ld_r2_first10_heatmap.html" width="100%" height="660" style="border:0;" title="前十个 SNP 的 LD r² 热图"></iframe>

---

### 数据管理（make-bed/recode） {#data-management-make-bedrecode}

目前使用的输入为二进制格式，有时也需要文本格式。

!!! info Format conversion
    ![示意图](https://user-images.githubusercontent.com/40289485/161413659-a489b508-63c7-4166-9f5c-25a1a125109a.png)

运行以下命令转换格式。

!!! example "转换 PLINK 格式"

    ```bash
    #extract the 1000 samples with the pruned SNPs, and make a bed file.
    plink \
    	--bfile ${genotypeFile} \
    	--extract plink_results.prune.in \
    	--make-bed \
    	--out plink_1000_pruned
    
    #convert the bed/bim/fam to ped/map
    plink \
            --bfile plink_1000_pruned \
            --recode \
            --out plink_1000_pruned
    ```

---


## 应用全部过滤条件得到质控后的数据集 {#apply-all-the-filters-to-obtain-a-clean-dataset}

应用这些过滤条件并排除 $F_{het}$ 偏高的样本，得到供后续使用的数据集。

```bash
plink \
        --bfile ${genotypeFile} \
        --maf 0.01 \
        --geno 0.02 \
        --mind 0.02 \
        --hwe 1e-6 \
        --remove high_het.sample \
        --keep-allele-order \
        --make-bed \
        --out sample_data.clean
```

```
1224104 variants and 500 people pass filters and QC.
```

```
-rw-r--r--  1 yunye yunye 146M Dec 26 15:40 sample_data.clean.bed
-rw-r--r--  1 yunye yunye  39M Dec 26 15:40 sample_data.clean.bim
-rw-r--r--  1 yunye yunye  13K Dec 26 15:40 sample_data.clean.fam
```

---

## 示例脚本 {#sample-script}

在仓库根目录运行下方命令，确保 PLINK 1.9 和 PLINK 2 均在 `PATH` 中。如当前位于 `04_Data_QC`，先用 `cd ..` 返回根目录。

!!! example "运行完整流程"
    ```bash
    bash 04_Data_QC/run_QC.sh
    ```

脚本依次执行本章步骤，包括基本统计、LD 剪枝、杂合度计算、IBD 和 LD 示例以及最终过滤，结果写入 `sample_data.clean.{bed,bim,fam}`。

---

## 输出及核对 {#outputs-and-checks}

- `04_Data_QC/sample_data.clean.{bed,bim,fam}` 是 [PCA](05_PCA.md#sample-script) 所需的三个文件。
- `high_het.sample` 记录因杂合度异常而剔除的样本。
- 中间文件 `plink_results.*` 包含 MAF、缺失率、HWE 和剪枝列表。

---

## 本教程未涵盖的其他常用质控步骤 {#other-common-qc-steps-not-included-in-this-tutorial}

- check-sex 将输入数据记录的性别与根据 X 染色体近交系数推断的性别进行比较。 [https://www.cog-genomics.org/plink/1.9/basic_stats#check_sex](https://www.cog-genomics.org/plink/1.9/basic_stats#check_sex)
- 病例对照非随机缺失检验在每个变异处，对病例和对照的缺失基因型计数做 Fisher 精确检验，以检测两组基因型数据间的平台或批次差异。 [https://www.cog-genomics.org/plink/1.9/assoc#test_missing](https://www.cog-genomics.org/plink/1.9/assoc#test_missing)

---


## 关键术语 {#key-terms}

质量控制、检出率、HWE、MAF、基因型缺失率、样本缺失率、杂合度、LD 剪枝、IBD、PI_HAT、亲缘系数

---


## 练习 {#exercise}
- [x] 参照本章逐条输入命令。
  - [x] 计算模拟数据的基本统计量。
  - [x] 理解各质控步骤的含义。

- [x] 用 Python 或 R 将质控结果可视化。
  - [x] 绘制 MAF 分布直方图。
  - [x] 绘制杂合度分布直方图。
  - [x] 尝试简要解释观察结果。

---


## 补充资源 {#additional-resources}
- Marees, A. T., de Kluiver, H., Stringer, S., Vorspan, F., Curis, E., Marie‐Claire, C., & Derks, E. M. (2018). A tutorial on conducting genome‐wide association studies: Quality control and statistical analysis. International journal of methods in psychiatric research, 27(2), e1608.

---


## 参考文献 {#references}
- Purcell, S., Neale, B., Todd-Brown, K., Thomas, L., Ferreira, M. A., Bender, D., ... & Sham, P. C. (2007). PLINK: a tool set for whole-genome association and population-based linkage analyses. The American journal of human genetics, 81(3), 559-575.
- Chang, C. C., Chow, C. C., Tellier, L. C., Vattikuti, S., Purcell, S. M., & Lee, J. J. (2015). Second-generation PLINK: rising to the challenge of larger and richer datasets. Gigascience, 4(1), s13742-015.
- Manichaikul, A., Mychaleckyj, J. C., Rich, S. S., Daly, K., Sale, M., & Chen, W. M. (2010). Robust relationship inference in genome-wide association studies. Bioinformatics, 26(22), 2867-2873.

## 更正 {#correction}

- **2026-12-21 · A01** 更正 BED 位对和首个 SNP 的基因型计数。
- **2026-12-21 · A05** 修复缩进，拒绝空值或负数基因型计数。
- **2026-12-21 · A39** 说明剪枝、报告过滤条件和缺失的 LD 配对。
- **2026-12-21 · B02** 修复源文件和站点的跨章导航。
- **2026-12-21 · A39** 统一用“LD 剪枝后保留”描述保留的集合。
- **2026-12-21 · B02** 仓库使用章节目录，导出站点使用页面链接。
- **2026-12-21** 增加间距以正确显示 Markdown 列表。
- **2026-12-21** 使用第 01 章已验证的压缩包进行质控。
- **2026-12-21** 统一质控命令和样本准备的工作目录，均从仓库根目录开始。
