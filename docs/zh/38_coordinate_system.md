# 基因组坐标系　从 0 开始还是从 1 开始？ {#0-based-vs-1-based-genome-coordinate-systems}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../38_coordinate_system/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


基因组坐标用来指定**染色体上的位置**。  
不同工具采用的约定不同，因此很容易出现**坐标偏差一位**的错误。

本指南介绍以下内容。

- **从 0 开始（0-based）**和**从 1 开始（1-based）**的坐标各是什么意思  
- 两种坐标系分别用在哪里  
- 如何在两者之间**准确转换**  

**本页目录**

[TOC]

---

## 什么是基因组坐标？ {#what-are-genomic-coordinates}

一组基因组坐标通常由以下信息组成。

- **染色体名称**（如 `chr1`、`chr2`、`chrX`）
- **起始位置**（特征的起点）
- **终止位置**（特征的终点）
- **链方向**（`+` 表示正链，`-` 表示负链，`.` 表示不区分链方向的特征）

!!! note "起止坐标"
    在绝大多数注释格式中，**起始坐标指按参考基因组方向编号最小（最靠左）的位置**，与特征本身的方向无关。具体来说有两种情况。

    - **正链上的特征**　起点是 5′ 端，终点是 3′ 端。
    - **负链上的特征**　起点实际上是 3′ 端（染色体上靠左的一端），终点是 5′ 端（染色体上靠右的一端）。

---



## 从 1 开始的坐标（便于阅读） {#1-based-coordinates-human-friendly}

**定义**

- 第一个核苷酸的编号为 **1**。
- **包含起点和终点**，记作 `[start, end]`。

!!! example "示例"
    ```
    chr1:1-10
    ```

    - 包含第 **1 至 10** 个碱基。  
    - 长度为 **10 个碱基**。

常见格式和使用场景

- VCF
- GFF / GTF
- Ensembl
- UCSC 网页界面
- **GWAS 汇总统计量**

!!! note "GWAS 汇总统计量"
    GWAS 汇总统计量通常使用**从 1 开始的坐标**，因为它们源于 VCF 文件（使用从 1 开始的坐标）或 PGEN、BGEN、BED 等相关格式中存储的基因型数据。


---

## 从 0 开始的坐标（便于计算机处理） {#0-based-coordinates-computer-friendly}

**定义**

- 第一个核苷酸的编号为 **0**。
- 包含起点，不包含终点，记作 `[start, end)`。

!!! example "示例"
    ```
    chr1 0 10
    ```

    - 包含编号 **0 至 9** 的碱基，对应从 1 开始计数的第 1 至 10 个碱基。  
    - 长度为 `10 − 0 = 10`。

!!! note ""
    **不同坐标系常用的书写形式也不同。**

    - **从 1 开始的格式**通常用冒号和连字符表示。例如，`chr1:1-10` 表示第 1 至 10 个碱基。
    - **从 0 开始的格式**常用空白字符分隔各字段（如 UCSC BED 格式）。例如，`chr1 0 10` 表示第 1 至 10 个碱基，即从 0 开始计数的 0 至 9 号位置。

    上面两个例子写法不同，但描述的是同一个长 10 个碱基的基因组区域。读懂坐标的关键是确定该格式采用哪种坐标系，即从 0 还是从 1 开始计数。



常见格式和使用场景

- BED（注意与 PLINK 的 bed 格式区分）
- BAM
- UCSC 数据表
- UCSC chain 文件


!!! info "坐标的四种表示方式"
    坐标可以**从 0 或从 1 开始编号**，区间则可以是**半开区间或闭区间**。两者组合，同一基因组特征有**四种表示方式**。

    | 编号方式 | **半开区间** | **闭区间** |
    |---|---------------|------------------|
    | **从 0 开始** | 起点 11，终点 17 | 起点 11，终点 16 |
    | **从 1 开始** | 起点 12，终点 18 | 起点 12，终点 17 |

    例如，某特征从第 12 个核苷酸开始，长度为 6 个碱基。

    - **从 0 开始的半开区间**　`[11, 17)` → 长度 = 17 - 11 = 6
    - **从 0 开始的闭区间**　`[11, 16]` → 长度 = 16 - 11 + 1 = 6
    - **从 1 开始的半开区间**　`[12, 18)` → 长度 = 18 - 12 = 6
    - **从 1 开始的闭区间**　`[12, 17]` → 长度 = 17 - 12 + 1 = 6

    四种表示描述的是同一生物学特征，区别仅在于计数约定。

---


## 两种常用坐标系的比较 {#comparison-between-1-based-and-0-based}

下表总结从 1 开始和从 0 开始的两种常用坐标系的主要区别。

| 比较项 | **从 1 开始** | **从 0 开始** |
|--------|-------------|-------------|
| 第一个碱基 | 1 | 0 |
| 区间类型 | 闭区间 `[start, end]` | 半开区间 `[start, end)` |
| 包含起点 | 是 | 是 |
| 包含终点 | 是 | 否 |
| 长度公式 | `end − start + 1` | `end − start` |
| 直观理解 | 给碱基编号 | 数组索引或碱基间隙 |


可以把**从 1 开始的坐标**理解为给<span style="color: #1E90FF; font-weight: bold;">核苷酸本身</span>编号，把**从 0 开始的坐标**理解为给<span style="color: #8B0000; font-weight: bold;">核苷酸之间的位置（间隙）</span>编号。

**要点**

- 每个碱基两侧各有一个间隙。
- 第一个碱基前和最后一个碱基后也各有一个间隙。
- 以此理解，从 0 开始的区间不包含终点，写成**半开区间** `[start, end)`。

---

### 用一段具体序列说明 {#representations-with-a-concrete-sequence}

<table style="border-collapse: collapse; font-size: 14px;">
<tr>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"><b>序列</b></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: black; font-weight: bold;">A</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: black; font-weight: bold;">T</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: black; font-weight: bold;">G</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: black; font-weight: bold;">C</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: black; font-weight: bold;">A</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
</tr>
<tr>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"><b>类型</b></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">间隙</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">碱基</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">间隙</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">碱基</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">间隙</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">碱基</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">间隙</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">碱基</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">间隙</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">碱基</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">间隙</td>
</tr>
<tr>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"><b><span style="color: #1E90FF;">1-based</span></b></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">1</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">2</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">3</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">4</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">5</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
</tr>
<tr>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"><b><span style="color: #8B0000;">0-based</span></b></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">0</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">1</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">2</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">3</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">4</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">5</td>
</tr>
</table>


---

### 同一段序列的坐标对照表 {#comparison-table-using-the-same-sequence}

| 特征类型 | 示例 | 从 1 开始的表示 | 从 0 开始的表示 | 所选碱基 |
|--------------|---------|------------------------|------------------------|----------------|
| 单个核苷酸 | 第 3 个碱基 | `chr1:3-3` | `chr1 2 3` | G |
| 区间 | 第 2 至 4 个碱基 | `chr1:2-4` | `chr1 1 4` | T G C |
| SNP | 第 3 位 G→A | `chr1:3-3` | `chr1 2 3` | 第 3 位 |
| 缺失 | 删除第 2 至 3 位 | `chr1:2-3` | `chr1 1 3` | 去掉 TG |
| 插入 | 在第 3 位后插入 T | `chr1:3-3` | `chr1 2 3` | 在 G 后插入（此行标出锚定碱基） |

**要点**

- 常用的**从 1 开始**的坐标**包含**终止位置。
- 常用的**从 0 开始**的坐标**不包含**终止位置。
- 从 1 开始的单碱基区间 `N-N` 在从 0 开始的表示中，起止坐标为 `(N-1, N)`。
- 两种系统用不同的计数约定描述同一生物学位置。

---


## 转换规则 {#conversion-rules}

!!! warning "务必核对格式文档"
    请先查阅格式说明。部分格式可能不完全遵循这些转换规则，不同工具和文件格式也可能有自己的约定或例外，与下列通用规则有所不同。

| 场景 | 从 1 开始的表示 | 从 0 开始的表示 | 转换规则 | 示例（1-based → 0-based） | 示例（0-based → 1-based） |
|--------|------------------------|------------------------|-----------------|-----------------------------|-----------------------------|
| 单个碱基 | `N` | `N − 1` | `0-based = 1-based − 1`，`1-based = 0-based + 1` | `N=5` → `4` | `4` → `5` |
| 单碱基区间 | `[N, N]` | `[N−1, N)` | 只调整起点 | `[5,5]` → `[4,5)` | `[4,5)` → `[5,5]` |
| 区间 | `[start, end]` | `[start−1, end)` | 起点减 1，终点不变 | `[2,4]` → `[1,4)` | `[1,4)` → `[2,4]` |
| BED 单碱基 | `chr1:N-N` | `chr1 (N−1) N` | 只调整起点 | `chr1:101-101` → `chr1 100 101` | `chr1 100 101` → `chr1:101-101` |
| 缺失（长度 L） | 删除 `POS..POS+L−1` | `[POS−1, POS+L−1)` | `start=POS−1`，`end=POS+L−1` | `POS=2,L=2` 删除第 2–3 位 → `[1,3)` | `[1,3)` → 删除第 2–3 位（`POS=2,L=2`） |
| 插入（碱基之间） | 位于 `POS` 与 `POS+1` 之间 | `[POS, POS)` | `start` 不变，`end` ± 1 | `POS=3` → `[3,3)` | `[3,3)` → `POS=3-4` |

注意事项

- 大多数区间**只需调整起点**。插入点是例外，起点不变，终点移动。
- 上述从 1 开始的区间包含两端，从 0 开始的区间为半开区间。
- 对于插入，BED 只能标记插入位置，无法表示插入的序列。

---


## 参考文献 {#references}

- [UCSC 文件格式常见问题之 BED 格式](https://genome.ucsc.edu/FAQ/FAQformat.html#format1)　详细介绍 BED 格式和坐标系。
- [Biostars 关于从 0 和从 1 开始的坐标的讨论](https://www.biostars.org/p/84686/)　社区对坐标系的讨论。
- [UCSC 基因组浏览器博客的坐标计数系统介绍](https://genome-blog.gi.ucsc.edu/blog/2016/12/12/the-ucsc-genome-browser-coordinate-counting-systems/)　解释 UCSC 使用的坐标计数系统。
- [Plastid 文档的坐标系章节](https://plastid.readthedocs.io/en/latest/concepts/coordinates.html)　全面介绍基因组学中的坐标系。

## 更正记录 {#correction}

- **2026-12-21** 补充空行，确保 Markdown 正确渲染列表。
