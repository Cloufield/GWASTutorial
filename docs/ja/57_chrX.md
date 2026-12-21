# chrX、chrY、chrMT {#chrx-chry-and-chrmt}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../57_chrX/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


性染色体は**性別やゲノム領域によって倍数性が異なる**ため、GWAS では特別な扱いが必要です。ここでは PLINK と regenie を使う解析を中心に、染色体の表記、偽常染色体領域（PAR）、性別の確認、アレルドサージの尺度を整理します。

---


**このページの目次**

[TOC]

---



## PAR と非 PAR {#par-and-non-par}

---


### PAR とは {#what-is-par}

**偽常染色体領域（pseudoautosomal regions、PAR）** は **X 染色体と Y 染色体** に共通する相同領域です。

- 減数分裂時に組換えが起きます。
- 常染色体と同様の挙動を示します。
- **男性でも女性でも二倍体です。**

**非 PAR 領域**

- X 染色体または Y 染色体に固有の領域です。
- **性別によって倍数性が異なります。**

![X 染色体と Y 染色体の偽常染色体領域](../images/chrXY_PAR_regions.png)

<span id="the-figure-uses-grch38-assembly-specific-par-intervals-on-chry-are-100012781479-and-5688790357217415-on-grch38-and-100012649520-and-5903405059363566-on-grch37-1-based-inclusive-centromeres-are-schematic"></span>
図は GRCh38 に基づいています。Y 染色体の [PAR の座標はアセンブリによって異なり](https://support.illumina.com.cn/content/dam/illumina-support/documents/documentation/software_documentation/wgs/fasttrack-whole-genome-sequencing-services-guide-15040892-01.pdf#page=28)、GRCh38 では 10,001–2,781,479 と 56,887,903–57,217,415、GRCh37 では 10,001–2,649,520 と 59,034,050–59,363,566 です（1 始まり、両端を含む）。セントロメアの位置は模式的に示しています。

---

### ゲノム座標 {#genomic-coordinates}

#### hg19 {#hg19}

| 領域 | 座標 |
|------|------------|
| PAR1 | chrX: 60,001 – 2,699,520 |
| PAR2 | chrX: 154,931,044 – 155,260,560 |

#### hg38 {#hg38}

| 領域 | 座標 |
|------|------------|
| PAR1 | chrX: 10,001 – 2,781,479 |
| PAR2 | chrX: 155,701,383 – 156,030,895 |

X 染色体上の **PAR1 と PAR2 を除くすべての領域** が **非 PAR 領域**です。

---

### 解析上の扱い {#practical-implications}

| 領域 | 男性の倍数性 | 女性の倍数性 | 扱い |
|------|-------------|---------------|----------|
| PAR | 2 | 2 | 常染色体と同様 |
| chrX の非 PAR | 1 | 2 | 性別に応じて扱う |
| chrY の非 PAR | 1 | 0 | Y 染色体を持つ参加者を解析 |
| chrMT | 可変 | 可変 | 個別の対応が必要 |

---

### PLINK 2 での PAR の分割と結合 {#splitting-and-merging-par-in-plink-2}

PLINK 2 では PAR を **PAR1** と **PAR2** の染色体コードで表します（PLINK 1.x では `XY`）。`--split-par` を使うと、X 染色体上で PAR に含まれる変異を切り分けられます。

```bash
# Using build code (recommended)
plink2 --bfile data --split-par hg38 --make-bed --out data_split

# Or specify boundaries manually
plink2 --bfile data --split-par 2781479 155701383 --make-bed --out data_split
```

**対応するゲノムビルドのコード**

| ビルド | PAR1 終了位置 | PAR2 開始位置 |
|-------|----------|------------|
| b36 / hg18 | 2,709,521 | 154,584,237 |
| b37 / hg19 | 2,699,520 | 154,931,044 |
| b38 / hg38 | 2,781,479 | 155,701,383 |
| chm13 | 2,394,410 | 153,925,835 |

**関連コマンド**

| コマンド | 説明 |
|---------|-------------|
| `--split-par <build>` | chrX を PAR1、PAR2、非 PAR に分割 |
| `--merge-par` | PAR1 と PAR2 を chrX に再結合 |
| `--merge-x` | PLINK 1.x の `XY` コードを `X` に戻す（`--sort-vars` と併用） |

参考　[PLINK 2.0 --split-par](https://www.cog-genomics.org/plink/2.0/data#split_par)

---

## 染色体コード {#chromosome-encoding}

性染色体とミトコンドリア DNA を表す**染色体番号は規格によって異なります**。<br>
**GWAS 要約統計量の規約**と **PLINK 内部の染色体番号**は*一致しない*ため、区別する必要があります。

| 染色体・領域 | GWAS-SSF | PLINK 1.9 |
|---------------------|----------|-----------|
| X（非 PAR） | 23 | 23 または X |
| Y | 24 | 24 または Y |
| PAR（X/Y の相同領域） | 23 または 24 | 25 または XY |
| MT | 25 | 26 または MT |

---


### コードの意味 {#explanation}

- **GWAS-SSF**
  - `chromosome` フィールドには**整数**を指定します。
  - 以下の固定の番号を使います。
    - X = 23
    - Y = 24
    - MT = 25
  - GWAS-SSF に **XY/PAR 専用の染色体コードはありません**。
  - 要約統計量を出力するときは、必ずこの規約に従って番号を指定してください。

- **PLINK 1.9**
  - **文字列ラベル**（`X`、`Y`、`XY`、`MT`）と**数値コード**の両方に対応しています。
  - 数値コードは常染色体の種類の数（`n`）によって決まります。
    - ヒトでは `n = 22` です。
    - したがって、次のようになります。
      - X = 22 + 1 = 23
      - Y = 22 + 2 = 24
      - XY (PAR) = 22 + 3 = 25
      - MT = 22 + 4 = 26
  - `XY` は**偽常染色体領域（PAR）**を表し、PLINK では常染色体と同様に扱います。

⚠️ PLINK と GWAS-SSF では **MT の数値コードが異なります**。PLINK ファイルの染色体番号を GWAS の要約統計量に**確認せずに転記しないでください**。

---

### 推奨する方法 {#recommended-practice}

- **PLINK のコマンド**では、意味がわかりやすく、異なる環境でも使いやすい**文字列での染色体指定**（`X`、`Y`、`XY`、`MT`）を優先します。
- **GWAS の要約統計量**では、必ず **GWAS-SSF 規格の数値コード**に変換します。
- chrX を PAR と非 PAR に分けるときは、**XY/PAR の変異**を明示的に区別します。

---

### PLINK の実行例 {#plink-example}

```bash
plink --bfile data --chr 1-22,X,Y,XY,MT --make-bed --out data_selected
```

このコマンドでは、次の染色体と領域を選びます。

- 常染色体（1～22）
- X 染色体の非 PAR 領域（`X`）
- Y 染色体（`Y`）
- 偽常染色体領域（`XY`）
- ミトコンドリア DNA（`MT`）

---



## X 染色体の近交係数による性別の確認 {#check-sex-by-x-chromosome-inbreeding-coefficients}

遺伝的な性別の推定には、通常 **X 染色体のヘテロ接合度**を使います。

---


### plink --check-sex {#plink-check-sex}

plink --bfile data --check-sex

- **X 染色体の近交係数（F）**を計算します。

典型的には次の傾向が見られます。

- XY の男性では、X 染色体の非 PAR 領域がヘミ接合でヘテロ接合がほとんどないため、F は 1 に近くなります。
- XX の女性では、通常の二倍体のヘテロ接合度を示すため、F は 0 に近くなります。


実際のデータでは、必ずしも「男性は 1、女性は 0」とはなりません。

- 通常は閾値を用いて判定します。例えば PLINK では 0.8 前後と 0.2 前後が既定の閾値としてよく使われます。正確な既定値はバージョンやオプションによって異なります。
- ジェノタイピングの誤り、低いコール率、異数性（XXY、XO）、性染色体のモザイク、集団構造、X 染色体の特異なヘテロ接合度などにより値がずれることがあります。

---

### plink --impute-sex {#plink-impute-sex}

PLINK 1.9 では、対象のゲノムビルドに合わせて PAR を分離し、LD プルーニングを行った X 染色体の非 PAR 領域の適切なマーカーを使います。まず性別の確認結果を調べ、記録と推定が一致しない例を検討します。確認後、推定した性別コードを新しいファイルセットに保存するには、以下を実行します。

```bash
plink --bfile data --check-sex --out review
# After review
plink --bfile data --impute-sex --make-bed --out data_inferred
```

元のメタデータは残し、新しい `.fam` のうち判定が曖昧なサンプルを確認してください。

---

## GWAS におけるアレルドサージの尺度の変換 {#dosage-rescaling-for-gwas}

---


### 基本的な疑問 {#core-question}

X 染色体のアレルドサージは **0～1** と **0～2** のどちらで表せばよいでしょうか。

**答え**　PLINK 形式では、男性の一倍体の領域についても、遺伝子型を **0～2 の尺度**で保存します。

---

### PLINK の符号化規則 {#plink-encoding-rules}

`.bed` と `.pgen` ファイルでは、**一倍体の遺伝子型を 0 または 2 で表します**。

| サンプル | 実際の倍数性 | 保存される値 |
|------|-------------|---------------|
| 女性（XX） | 二倍体 | 0、1、2 |
| 男性（X） | 一倍体 | 0 または 2 |

!!! quote
    https://groups.google.com/g/plink2-users/c/hPCgYtpCy0M/m/xwZifVK5AQAJ?pli=1




# 参考文献 {#reference}

- **GWAS-SSF (GWAS Summary Statistics Format)**: [https://github.com/EBISPOT/gwas-summary-statistics-standard](https://github.com/EBISPOT/gwas-summary-statistics-standard)
- **PLINK 1.9 --check-sex**: [https://www.cog-genomics.org/plink/1.9/basic_stats#check_sex](https://www.cog-genomics.org/plink/1.9/basic_stats#check_sex)
- **PLINK 2.0 --check-sex**: [https://www.cog-genomics.org/plink/2.0/basic_stats#check_sex](https://www.cog-genomics.org/plink/2.0/basic_stats#check_sex)
- **UCSC chrX**: [https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=chrX](https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=chrX)
- **UCSC chrY**: [https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=chrY](https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=chrY)
- **Ensembl Human chrX**: [https://www.ensembl.org/Homo_sapiens/Location/Chromosome?r=X](https://www.ensembl.org/Homo_sapiens/Location/Chromosome?r=X)
- **Ensembl Human chrY**: [https://www.ensembl.org/Homo_sapiens/Location/Chromosome?r=Y](https://www.ensembl.org/Homo_sapiens/Location/Chromosome?r=Y)

## 訂正履歴 {#correction}

- **2026-12-21 · A61** 確認手順と PLINK 1.9 の明示的な出力操作を追加しました。
- **2026-12-21 · A62** バーと接続線にビルドごとの Y 染色体の PAR 座標を使用しました。
- **2026-12-21 · R03** 選択した染色体を別のバイナリファイルセットに書き出すようにしました。
- **2026-12-21** この章をサイトに追加し、PAR の図を確認しました。
- **2026-12-21** PAR と非 PAR のリストを導入文から分けました。
- **2026-12-21** 説明文を目次から外し、元のリンクを維持しました。
