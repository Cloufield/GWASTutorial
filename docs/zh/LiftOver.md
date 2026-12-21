# UCSC LiftOver 工具 {#ucsc-liftover-tool}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../LiftOver/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


UCSC 的 `liftOver` 是一款命令行工具，通过 chain 文件在不同参考基因组组装版本之间转换基因组坐标。

---

**本页目录**

[TOC]

## 在线版 {#online-version}

UCSC 也提供**网页版 liftOver 工具**，无需安装即可快速完成转换。

- **在线 liftOver 工具** https://genome.ucsc.edu/cgi-bin/hgLiftOver
- 上传 BED 文件或直接粘贴坐标。
- 选择源和目标参考基因组组装版本。
- 立即下载结果。

少量坐标转换用在线工具很方便。批量处理和自动化任务建议使用命令行工具。

---


## 安装 {#installation}

从 UCSC 下载 `liftOver` 二进制文件。

- **Linux** http://hgdownload.soe.ucsc.edu/admin/exe/linux.x86_64/liftOver
- **macOS** http://hgdownload.soe.ucsc.edu/admin/exe/macOSX.x86_64/liftOver

为文件添加执行权限。
```bash
chmod +x liftOver
```

---


## 下载 chain 文件 {#download-chain-files}

从 UCSC 下载所需转换方向的 chain 文件（例如 hg19 → hg38）。

```bash
wget http://hgdownload.soe.ucsc.edu/goldenPath/hg19/liftOver/hg19ToHg38.over.chain.gz
```

常用 chain 文件

- `hg19ToHg38.over.chain.gz` (hg19 → hg38)
- `hg38ToHg19.over.chain.gz` (hg38 → hg19)
- `hg18ToHg19.over.chain.gz` (hg18 → hg19)

---


## 基本用法 {#basic-usage}

```bash
liftOver input.bed chain_file.chain.gz output.bed unmapped.bed
```

**参数**

- `input.bed`　BED 格式的输入文件（从 0 开始的半开区间）
- `chain_file.chain.gz`　用于坐标转换的 chain 文件
- `output.bed`　转换成功的坐标
- `unmapped.bed`　转换失败的坐标及失败原因

---


## 输入格式（BED） {#input-format-bed}

BED 格式使用**从 0 开始的半开区间**。

```text
chr1    1000    1001    rs123
chr1    2000    2001    rs456
chr2    5000    5001    rs789
```

各列的含义如下。

1. 染色体名称
2. 起点（从 0 开始）
3. 终点（从 0 开始，不含该位置）
4. 名称或 ID（可选，方便追踪）

!!! warning "坐标系"
    BED 格式**从 0 开始**计数。如果你的坐标**从 1 开始**计数（例如来自 VCF 或汇总统计量文件），请先转换。

    - 从 1 开始的位置 `N` → BED 起点 `N-1`，BED 终点 `N`

---


## 常用选项 {#common-options}

```bash
liftOver -minMatch=0.95 input.bed chain_file.chain.gz output.bed unmapped.bed
```

- `-minMatch=0.95`　区间所需的最低匹配比例（默认 0.95）
- `-multiple`　允许多个映射结果（默认丢弃有歧义的映射）

!!! example "示例"
    将 SNP 的位置从 hg19 转换到 hg38。

    ```bash
    # Create input BED file (0-based)
    cat > snps_hg19.bed << EOF
    chr1    1000000    1000001    rs123
    chr1    2000000    2000001    rs456
    chr2    5000000    5000001    rs789
    EOF

    # Run liftover
    liftOver snps_hg19.bed hg19ToHg38.over.chain.gz snps_hg38.bed snps_unmapped.bed

    # Check results
    echo "Successfully lifted:"
    wc -l snps_hg38.bed

    echo "Failed:"
    wc -l snps_unmapped.bed
    ```

!!! example "简单示例　转换 BIM 文件中的 chr1 坐标"
    下面演示如何从 PLINK BIM 文件提取 1 号染色体的位置，再从 hg19 转换到 hg38。

    ```bash
    # Extract chr1 positions from BIM file and convert to BED format
    # BIM format: chr variant_id genetic_distance position(1-based) allele1 allele2
    # BED format: chr start(0-based) end(0-based) variant_id

    awk '$1==1 {print "chr1\t" ($4-1) "\t" $4 "\t" $2}' \
        01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim \
        > chr1_hg19.bed

    # Run liftover
    liftOver chr1_hg19.bed hg19ToHg38.over.chain.gz chr1_hg38.bed chr1_unmapped.bed

    # Check results
    echo "Total input positions:"
    wc -l chr1_hg19.bed

    echo "Successfully lifted:"
    wc -l chr1_hg38.bed

    echo "Failed:"
    wc -l chr1_unmapped.bed

    # View first few successfully lifted positions
    echo "First 5 lifted positions:"
    head -5 chr1_hg38.bed
    ```

    ```
    ==========================================
    Liftover Example: chr1 from BIM file
    ==========================================

    Step 1: Extracting chr1 positions from BIM file...
      Input: ../01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
      Converting 1-based BIM coordinates to 0-based BED format...
      Extracted 97655 chr1 positions
      Output: chr1_hg19.bed

    Step 2: Running liftover (hg19 → hg38)...
      Chain file: hg19ToHg38.over.chain.gz
      This may take a few minutes...
    Reading liftover chains
    Mapping coordinates
      Liftover completed

    Step 3: Results summary
    ==========================================
    Total input positions:    97655
    Successfully lifted:      97526
    Success rate:             99.87%
    Failed:                   258

    First 5 failed positions:
      #Deleted in new
      chr1  1590525 1590526 1:1590526:G:C
      #Deleted in new
      chr1  1590574 1590575 1:1590575:G:A
      #Deleted in new
    ==========================================

    Step 4: Example lifted positions (first 5):
      Format: chr start(0-based) end(0-based) variant_id
      chr1  14929   14930   1:14930:A:G
      chr1  15773   15774   1:15774:G:A
      chr1  15776   15777   1:15777:A:G
      chr1  57291   57292   1:57292:C:T
      chr1  77873   77874   1:77874:G:A

    Output files:
      Input BED (hg19):     chr1_hg19.bed
      Output BED (hg38):    chr1_hg38.bed
      Unmapped positions:   chr1_unmapped.bed
    ```

    **要点**

    - BIM 文件采用**从 1 开始的坐标**，因此将起点减 1 转换到从 0 开始的 BED 格式。
    - BED 终点为 `position`（对于单碱基变异，等于起点加 1）。
    - 将第 2 列的变异 ID 保留在 BED 文件中以便追踪。

    完整的转换脚本见 `liftover_chr1_example.sh`。

---


## 输出文件 {#output-files}

- **`output.bed`**　包含在目标组装版本上成功映射的坐标。
- **`unmapped.bed`**　包含未能映射的坐标及原因，例如“No chain found”（未找到比对链）或“Multiple mappings”（多个映射结果）。

---


## 实用建议 {#tips}

- 务必查看 `unmapped.bed` 文件，找出转换失败的位置及原因。
- 对于汇总统计量，在坐标转换前先将从 1 开始的位置转换为从 0 开始的 BED 格式。
- 坐标转换后，如果下游分析需要，再转换回从 1 开始计数。
- 由于组装版本间的差异（着丝粒、空缺、重复序列），部分位置可能转换失败，这属于正常情况。

---


## 参考文献 {#references}

- [UCSC LiftOver 工具](https://genome.ucsc.edu/cgi-bin/hgLiftOver)　用于在不同基因组组装版本之间转换坐标。
- UCSC liftOver 工具的**下载和文档**  
  http://hgdownload.soe.ucsc.edu/admin/exe/
- UCSC 基因组浏览器的 **liftOver 工具**  
  https://genome.ucsc.edu/cgi-bin/hgLiftOver

## 更正记录 {#correction}

- **2026-12-21** 补充空行，确保 Markdown 正确渲染列表。
