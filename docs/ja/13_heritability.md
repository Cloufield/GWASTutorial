---
module_id: 13_heritability
type: concept
title: 遺伝率の考え方
prerequisites: []
related_modules: [08_LDSC, 14_gcta_greml]
concepts:
  - heritability
  - SNP heritability
  - liability threshold model
  - missing heritability
---

# 遺伝率 {#heritability}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../13_heritability/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


遺伝率（heritability）は表現型のばらつきのうち、遺伝的な違いで説明できる割合を表します。

特定の集団と環境で $P=G+E$ から考えます。必要に応じて遺伝子と環境の相互作用を明示的に含めます。

$$
\mathrm{Var}(P)=\mathrm{Var}(G)+\mathrm{Var}(E)+2\mathrm{Cov}(G,E)
$$

二つの分散を単純に足せるのは共分散がゼロのときだけです。

**このページの目次**

[TOC]

---


## 広義の遺伝率 {#broad-sense-heritability}

**広義の遺伝率** $H^2_{broad-sense}$ を次式で定義します。

$$
H^2_{broad-sense} = {Var(G)\over{Var(P)}}
$$

---



## 狭義の遺伝率 {#narrow-sense-heritability}

仮定した集団モデルのもとで、遺伝分散を互いに直交する相加、優性、相互作用の成分に分けられます。潜性遺伝（劣性遺伝）は相加分散と優性分散の両方に寄与し得ます。

狭義の遺伝率は次のように定義します。

$$
h^2_{narrow-sense} = {Var(A)\over{Var(P)}}
$$

---


## SNP 遺伝率 {#snp-heritability}

**SNP 遺伝率**は、ある集団で指定したマーカー集合とモデルが捉える表現型分散の割合です。LD、アレル頻度、表現型の尺度に依存します。

代表的な SNP 遺伝率の推定法を挙げます。

- GCTA-GREML（ゲノムに基づく制限付き最尤法）
- LDSC（LD スコア回帰）

---



## 失われた遺伝率 {#missing-heritability}

**失われた遺伝率**とは、家系研究や双生児研究から推定した遺伝率（狭義の遺伝率 $h^2$）と GWAS で同定した変異で説明できる表現型分散の割合との差です。SNP 遺伝率 $h^2_{SNP}$ と比較する場合は対象とする SNP の範囲にも注意してください。

多くの複雑形質では、GWAS で同定した変異で説明できるのは家系研究から推定した遺伝率の一部です。これを「失われた遺伝率」問題と呼びます。次のような理由が考えられます。

- **希少変異**　通常の GWAS アレイで捉えにくいマイナーアレル頻度の低い変異
- **構造変異**　SNP が十分な目印にならない大きな挿入・欠失など
- **エピスタシス**　標準的な GWAS で検出が難しい遺伝子間相互作用
- **不完全な LD**　原因変異が測定した SNP と強い連鎖不平衡にない場合があります。
- **遺伝率の過大推定**　共有環境の影響で家系に基づく推定が過大になる場合があります。

---


## 易罹患性と閾値モデル {#liability-and-threshold-model}

**易罹患性閾値モデル**は、背後に連続的な**易罹患性（liability）**の分布を仮定して、疾患の有無などの二値形質を扱う考え方です。

モデルでは次のように考えます。

- **易罹患性**は、遺伝や環境による個人の病気へのかかりやすさを表す観測できない連続変数です。
- 通常、集団での易罹患性は正規分布に従うと仮定します。
- **閾値**を超える人は発症し（症例）、下回る人は発症しません（対照）。
- 閾値は集団の有病率から決まります。

このモデルで観測された二値尺度（0/1）の遺伝率を、解釈しやすい連続的な易罹患性尺度に変換できます。有病率の異なる形質間で遺伝率を比べるときに重要です。

<img width="1004" alt="易罹患性閾値モデルの模式図" src="https://user-images.githubusercontent.com/40289485/211184406-be57ac1b-8074-4098-bdff-2eb55dd91b30.png">

---


## 観測尺度と易罹患性尺度の遺伝率 {#observed-scale-heritability-and-liability-scaled-heritability}

二値形質では尺度が問題になります。

!!! quote "二値形質における尺度の問題"

    - 量的形質では測定の尺度と遺伝率を表す尺度が同じです。
    - 疾患では表現型（症例・対照）を 0–1 で測定しますが、遺伝率は易罹患性の尺度で表すと解釈しやすくなります。
    - 参考文献　Lee, S. H., Wray, N. R., Goddard, M. E., & Visscher, P. M. (2011). Estimating missing heritability for disease from genome-wide association studies. The American Journal of Human Genetics, 88(3), 294-305.

変換式（Lee ら 2011 年の式 23）

$$
h^2_{liability-scale} = h^2_{observed-scale} * {{K(1-K)}\over{Z^2}} *  {{K(1-K)}\over{P(1-P)}}
$$

- $K$ は集団の有病率です。
- $P$ は標本中の症例割合です。
- $Z$ は閾値 T での標準正規分布の確率密度です。`scipy.stats.norm.pdf(T, loc=0, scale=1)`
- $T$ は閾値で、`scipy.stats.norm.ppf(1 - K, loc=0, scale=1)` または `scipy.stats.norm.isf(K)` です。

---

### 関節リウマチ（RA）の例（任意） {#optional-ra-example}

`13_heritability/` で `bash download.sh` を実行します。[共有キャッシュ](datasets.md#gwas-summary-statistics)がある場合は `bash download.sh --offline` を使います。スクリプトは [GCST90018690](https://www.ebi.ac.uk/gwas/studies/GCST90018690) から `GCST90018690.RA.tsv.gz` を準備します。症例 5,348 人、対照 173,268 人（N = 178,616）の研究です。標本抽出の補正にはこの症例割合を使い、集団の有病率には外部推定値を用います。

[LDSC の参照データ](08_LDSC.md#download-reference-files)を準備し、LDSC 環境を有効にする前に `export PREP_PYTHON="$(command -v python3)"` を設定して `bash 0_munge.sh && bash 1_ldsc_h2.sh` を実行します。両スクリプトとも先に `~/tools/ldsc/`、続いて `PATH` を探します。補助スクリプトは照合済みの HapMap3 サブセットから第 6 染色体の 25 Mb 超、34 Mb 未満の位置を除きます。

## 重要用語 {#key-terms}

遺伝率、広義の遺伝率、狭義の遺伝率、SNP 遺伝率、失われた遺伝率、易罹患性尺度の遺伝率、観測尺度の遺伝率

---

## 参考文献 {#references}

- (Blog by Neale Lab) http://www.nealelab.is/blog/2017/9/13/heritability-101-what-is-heritability
- Manolio, T. A., Collins, F. S., Cox, N. J., Goldstein, D. B., Hindorff, L. A., Hunter, D. J., ... & Visscher, P. M. (2009). Finding the missing heritability of complex diseases. Nature, 461(7265), 747-753.
- Visscher, P. M., Hill, W. G., & Wray, N. R. (2008). Heritability in the genomics era—concepts and misconceptions. Nature reviews genetics, 9(4), 255-266.
- Yang, J., Zeng, J., Goddard, M. E., Wray, N. R., & Visscher, P. M. (2017). Concepts, estimation and interpretation of SNP-based heritability. Nature genetics, 49(9), 1304-1310.
- Witte, J. S., Visscher, P. M., & Wray, N. R. (2014). The contribution of genetic variants to disease depends on the ruler. Nature Reviews Genetics, 15(11), 765-776.

## 訂正履歴 {#correction}

- **2026-12-21 · A45** 共分散項を復元し、分散成分を定義しました。
- **2026-12-21** Markdown でリストを正しく表示するため空行を追加しました。
- **2026-12-21** RA の入力と HLA フィルターを記載しました。
- **2026-12-21** 目次と直前の文を分離しました。
- **2026-12-21** Catalog のリリースに合わせ、RA のアクセッション番号、研究規模、症例割合を更新しました。
- **2026-12-21** 第 08 章と同じ LDSC 環境を使うようにしました。
- **2026-12-21** 共通のデータ一覧にリンクしました。
