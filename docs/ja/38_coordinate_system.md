# ゲノム座標系　0 始まりと 1 始まり {#0-based-vs-1-based-genome-coordinate-systems}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../38_coordinate_system/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


ゲノム座標は**染色体上の位置**を指定します。  
ツールによって表記の規則が異なるため、**位置が 1 塩基ずれる誤り**がよく起こります。

この章では次の点を解説します。

- **0 始まり（0-based）** と **1 始まり（1-based）** の座標の意味  
- それぞれの座標系が使われる場面  
- 2 つの座標系の間で**正しく変換する方法**  

**このページの目次**

[TOC]

---

## ゲノム座標とは {#what-are-genomic-coordinates}

ゲノム座標は通常、次の情報の組み合わせで表します。

- **染色体名**（例　`chr1`、`chr2`、`chrX`）
- **開始位置**（対象領域の始点）
- **終了位置**（対象領域の終点）
- **鎖の向き**（`+` は順鎖、`-` は逆鎖、`.` は向きの指定がない場合）

!!! note "開始座標と終了座標"
    ほとんどのアノテーション形式では、開始座標は対象領域の向きにかかわらず、**参照ゲノム上で番号が最も小さい位置（左端）**を指します。鎖の向きによって次の違いがあります。

    - **順鎖上の領域**では、始点は 5′ 末端、終点は 3′ 末端です。
    - **逆鎖上の領域**では、始点は 3′ 末端（染色体上の左端）、終点は 5′ 末端（右端）です。

---



## 1 始まりの座標（人が読みやすい表記） {#1-based-coordinates-human-friendly}

**定義**

- 最初のヌクレオチドの番号は **1** です。
- **始点と終点の両方を含み**、`[start, end]` と表します。

!!! example "例"
    ```
    chr1:1-10
    ```

    - **1 番目から 10 番目まで**の塩基を含みます。  
    - 長さは **10 塩基**です。

主な形式と使用例

- VCF
- GFF / GTF
- Ensembl
- UCSC のウェブ画面
- **GWAS の要約統計量**

!!! note "GWAS の要約統計量"
    GWAS の要約統計量は通常 **1 始まり**です。1 始まりの VCF や、PGEN、BGEN、BED などの関連形式で管理する遺伝子型データに基づいているためです。


---

## 0 始まりの座標（コンピューターで扱いやすい表記） {#0-based-coordinates-computer-friendly}

**定義**

- 最初のヌクレオチドの番号は **0** です。
- 始点を含み、終点は含みません。`[start, end)` と表します。

!!! example "例"
    ```
    chr1 0 10
    ```

    - **0 番から 9 番まで**の塩基を含みます。1 始まりの 1～10 番に相当します。  
    - 長さは `10 − 0 = 10` 塩基です。

!!! note ""
    **座標系によって表記の慣習も異なります。**

    - **1 始まりの形式**では、通常、コロンとハイフンを使います。`chr1:1-10` は 1 番目から 10 番目までの塩基を表します。
    - **0 始まりの形式**では、UCSC BED 形式のように空白で区切ることがよくあります。`chr1 0 10` は 1 番目から 10 番目までの塩基（0 始まりでの位置 0～9）を表します。

    表記は違っても、上の 2 つの例はゲノム上の同じ 10 塩基の領域を指します。座標を正しく読み取るには、その形式が 0 始まりと 1 始まりのどちらを採用しているか確認しましょう。



主な形式と使用例

- BED（PLINK の bed 形式とは異なります）
- BAM
- UCSC のテーブル
- UCSC の chain ファイル


!!! info "座標の 4 通りの表現"
    座標は **0 始まりまたは 1 始まり**、区間は**半開区間または閉区間**で表現できます。この 2 つを組み合わせると、同じ領域を **4 通り**に表せます。

    | 番号の付け方 | **半開区間** | **閉区間** |
    |---|---------------|------------------|
    | **0 始まり** | 始点 11、終点 17 | 始点 11、終点 16 |
    | **1 始まり** | 始点 12、終点 18 | 始点 12、終点 17 |

    例えば、12 番目のヌクレオチドから始まる 6 塩基の領域を考えます。

    - **0 始まりの半開区間**　`[11, 17)` → 長さ = 17 − 11 = 6
    - **0 始まりの閉区間**　`[11, 16]` → 長さ = 16 − 11 + 1 = 6
    - **1 始まりの半開区間**　`[12, 18)` → 長さ = 18 − 12 = 6
    - **1 始まりの閉区間**　`[12, 17]` → 長さ = 17 − 12 + 1 = 6

    数え方は異なりますが、4 通りとも同じ領域を指します。

---


## **1 始まり**と **0 始まり**の比較 {#comparison-between-1-based-and-0-based}

一般的な 1 始まりと 0 始まりの座標系の主な違いを表にまとめます。

| 比較項目 | **1 始まり** | **0 始まり** |
|--------|-------------|-------------|
| 最初の塩基 | 1 | 0 |
| 区間の種類 | 閉区間 `[start, end]` | 半開区間 `[start, end)` |
| 始点 | 含む | 含む |
| 終点 | 含む | 含まない |
| 長さの計算式 | `end − start + 1` | `end − start` |
| 数え方のイメージ | 塩基を数える | 配列の添字・塩基間の境界 |


**1 始まりの座標**では<span style="color: #1E90FF; font-weight: bold;">塩基そのもの</span>に、**0 始まりの座標**では<span style="color: #8B0000; font-weight: bold;">塩基と塩基の間（境界）</span>に番号を付けると考えるとわかりやすくなります。

**ポイント**

- 各塩基の両側には境界があります。
- 最初の塩基の前と最後の塩基の後にも境界があります。
- この見方では 0 始まりの区間の終点を含めず、**半開区間** `[start, end)` で表します。

---

### 具体的な配列を使った例 {#representations-with-a-concrete-sequence}

<table style="border-collapse: collapse; font-size: 14px;">
<tr>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"><b>配列</b></td>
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
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"><b>種類</b></td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">境界</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">塩基</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">境界</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">塩基</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">境界</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">塩基</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">境界</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">塩基</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">境界</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #1E90FF; font-weight: bold;">塩基</td>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center; color: #8B0000; font-weight: bold;">境界</td>
</tr>
<tr>
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"><b><span style="color: #1E90FF;">1 始まり</span></b></td>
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
<td style="border: 1px solid #ddd; padding: 4px 8px; text-align: center;"><b><span style="color: #8B0000;">0 始まり</span></b></td>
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

### 同じ配列を使った比較表 {#comparison-table-using-the-same-sequence}

| 種類 | 例 | 1 始まりの表記 | 0 始まりの表記 | 対象塩基 |
|--------------|---------|------------------------|------------------------|----------------|
| 1 塩基 | 3 番目の塩基 | `chr1:3-3` | `chr1 2 3` | G |
| 区間 | 2～4 番目の塩基 | `chr1:2-4` | `chr1 1 4` | T G C |
| SNP | 3 番目の G→A | `chr1:3-3` | `chr1 2 3` | 3 番目 |
| 欠失 | 2～3 番目を削除 | `chr1:2-3` | `chr1 1 3` | TG を除去 |
| 挿入 | 3 番目の直後に T を挿入 | `chr1:3-3` | `chr1 2 3` | G の直後に挿入（ここでは基準となる塩基を指定） |

**ポイント**

- 一般的な **1 始まり**の表記では終点を**含みます**。
- 一般的な **0 始まり**の表記では終点を**含めません**。
- 1 始まりの 1 塩基区間 `N-N` は、0 始まりでは始点と終点の組 `(N-1, N)` に対応します。
- 2 つの座標系は、同じ生物学的位置を異なる数え方で表しています。

---


## 変換規則 {#conversion-rules}

!!! warning "必ず形式の仕様を確認しましょう"
    まずファイル形式の仕様を確認してください。ここで紹介する一般的な変換規則に完全には従わず、ツールや形式に固有の規則や例外がある場合があります。

| 場面 | 1 始まりの表記 | 0 始まりの表記 | 変換規則 | 例（1 始まり → 0 始まり） | 例（0 始まり → 1 始まり） |
|--------|------------------------|------------------------|-----------------|-----------------------------|-----------------------------|
| 1 塩基の位置 | `N` | `N − 1` | `0-based = 1-based − 1`、`1-based = 0-based + 1` | `N=5` → `4` | `4` → `5` |
| 1 塩基の区間 | `[N, N]` | `[N−1, N)` | 始点のみ移動 | `[5,5]` → `[4,5)` | `[4,5)` → `[5,5]` |
| 区間 | `[start, end]` | `[start−1, end)` | 始点から 1 を引き、終点はそのまま | `[2,4]` → `[1,4)` | `[1,4)` → `[2,4]` |
| BED での 1 塩基 | `chr1:N-N` | `chr1 (N−1) N` | 始点のみ移動 | `chr1:101-101` → `chr1 100 101` | `chr1 100 101` → `chr1:101-101` |
| 欠失（長さ L） | `POS..POS+L−1` を削除 | `[POS−1, POS+L−1)` | `start=POS−1`、`end=POS+L−1` | `POS=2,L=2` で 2～3 番目を削除 → `[1,3)` | `[1,3)` → 2～3 番目を削除（`POS=2,L=2`） |
| 挿入（塩基間） | `POS` と `POS+1` の間 | `[POS, POS)` | `start` は同じ、`end` は ±1 | `POS=3` → `[3,3)` | `[3,3)` → `POS=3-4` |

注意点

- ほとんどの区間で**変更するのは始点だけ**です。挿入点は例外で、始点は変わらず、終点が移動します。
- 上の表では、1 始まりの区間は両端を含み、0 始まりの区間は半開区間です。
- BED では挿入位置だけを示すことができ、挿入された配列そのものは表せません。

---


## 参考文献 {#references}

- [UCSC File Format FAQ - BED Format](https://genome.ucsc.edu/FAQ/FAQformat.html#format1)　BED 形式と座標系の詳しい説明です。
- [Biostars: Understanding 0-based vs 1-based coordinates](https://www.biostars.org/p/84686/)　座標系に関するコミュニティでの議論です。
- [UCSC Genome Browser Blog: Coordinate Counting Systems](https://genome-blog.gi.ucsc.edu/blog/2016/12/12/the-ucsc-genome-browser-coordinate-counting-systems/)　UCSC の座標の数え方を解説しています。
- [Plastid Documentation: Coordinate Systems](https://plastid.readthedocs.io/en/latest/concepts/coordinates.html)　ゲノム解析で使う座標系の包括的なガイドです。

## 訂正履歴 {#correction}

- **2026-12-21** リストが正しく表示されるよう Markdown の空行を調整しました。
