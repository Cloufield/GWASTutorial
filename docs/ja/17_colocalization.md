---
module_id: 17_colocalization
type: hands_on
title: 共局在解析
prerequisites: [06_Association_tests]
tools: [coloc]
concepts:
  - colocalization
  - posterior probability
  - linkage disequilibrium
---

# 共局在解析 {#colocalization}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../17_colocalization/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


共局在解析では、ゲノム上のある領域で 2 形質が同じ原因変異を共有するかを調べます。特に遺伝子発現やタンパク質量などの分子形質と複雑疾患との関係を理解するのに役立ちます。

---

**このページの目次**

[TOC]

---

## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **ソフトウェア R** と **`coloc`** を使います（下記の SuSiE や COJO を用いる拡張では関連パッケージも必要です）。
    - **データ**　SNP の識別子と効果アレルをそろえた 2 組の領域データを使います。弱い関連も含め、共通の変異を高密度で含めてください。
    - **LD**　SuSiE への拡張には必要ですが、基本の `coloc.abf` では LD なしで周辺効果を使えます。

---

## 単一の原因変異を仮定する Coloc {#coloc-assuming-a-single-causal-variant}

[`Coloc`](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1004383) では各形質の原因変異が 0 個または 1 個と仮定し、同じ原因変異を共有するかを調べます。

!!! note "共局在解析とファインマッピングの違い"
    ファインマッピングは一つの形質内でシグナルの位置を絞ります。共局在解析では形質間で共通のシグナルと別々のシグナルのどちらが支持されるかを比較します。シグナルの共有だけでは媒介関係は証明できません。

---


### 使用するデータ {#datasets-used}

* 推定値を使う場合は `snp`、`beta`、`varbeta = SE^2` をそろえ、`type`（`"cc"` または `"quant"`）を指定します。量的形質では `sdY` またはその推定に必要な MAF と N を指定します。P 値による近似には P、MAF、N が必要で、症例対照研究ではさらに標本中の症例割合 `s` が必要です。
* `coloc.susie` では形質ごとに対応する標本数と符号付き LD でファインマッピングを行います。シグナルの比較前に行名・列名、アレルの向き、SNP の順序を確認し、共有の事前確率を変えて感度分析を行います。

---


### 結果の解釈 {#result-interpretation}

基本的に次の五つの仮説を評価します。

```
## PP.H0.abf PP.H1.abf PP.H2.abf PP.H3.abf PP.H4.abf 
##  1.73e-08  7.16e-07  2.61e-05  8.20e-05  1.00e+00 
## [1] "PP abf for shared variant: 100%"
```

- **$H_0$**　どちらの形質にも領域内に遺伝的な関連がありません。
- **$H_1$**　形質 1 のみ領域内に遺伝的な関連があります。
- **$H_2$**　形質 2 のみ領域内に遺伝的な関連があります。
- **$H_3$**　両形質に関連がありますが、原因変異は異なります。
- **$H_4$**　両形質に関連があり、原因変異を一つ共有します。

`PP.H4.abf` はモデル、領域、データ、事前分布を条件として、一つの原因変異を共有する事後確率です。`coloc::check_dataset` で各入力を検証してください。表示される 100% は丸めた値です。

`H4` を仮定すると 95% 信用集合を作れます。原因変異を共有していても、どの変異かまでは特定できないことがあるためです。

!!! example "95% 信用集合の作成"
    ```R
    o <- order(my.res$results$SNP.PP.H4,decreasing=TRUE)
    cs <- cumsum(my.res$results$SNP.PP.H4[o])
    w <- which(cs > 0.95)[1]
    my.res$results[o,][1:w,]$snp
    ```

---


## 複数の原因変異やシグナルを仮定する Coloc {#coloc-assuming-multiple-causal-variants-or-multiple-signals}

原因変異が一つという仮定が成り立たない場合には、以下の方法で仮定を緩められます。

1. [SuSiE-Coloc](https://chr1swallace.github.io/coloc/articles/a06_SuSiE.html) で**複数の原因変異を仮定**します。
   候補をファインマッピングし、各シグナルを coloc に渡します。

2. [GCTA-COJO-Coloc](https://www.biorxiv.org/content/10.1101/2022.08.08.503158v1.abstract) で**条件付き解析**を行います。
   シグナルを分離してから coloc に渡します。

---


## その他の解析手順 {#other-pipelines}

共局在解析や変異・遺伝子・形質の優先順位付けには他にも多くの方法があります。いくつか例を挙げます。

* [HyPrColoc](https://www.nature.com/articles/s41467-020-20885-8) は共局在解析の仮説に優先順位を付けます。
* [OpenTargets](https://www.nature.com/articles/s41588-021-00945-5) はゲノムデータを体系的に統合して標的を同定します。

---

## 重要用語 {#key-terms}

共局在解析、COLOC、事後確率、信用集合、SuSiE-Coloc、多面発現、eQTL、連鎖不平衡

---

## 参考文献 {#references}

- [Coloc: a package for colocalisation analyses](https://chr1swallace.github.io/coloc/articles/a01_intro.html)
- Giambartolomei, C., Vukcevic, D., Schadt, E. E., Franke, L., Hingorani, A. D., Wallace, C., & Plagnol, V. (2014). Bayesian test for colocalisation between pairs of genetic association studies using summary statistics. *PLoS genetics*, 10(5), e1004383.

## 訂正履歴 {#correction}

- **2026-12-21 · A22** coloc.abf と複数シグナルの解析で LD の要件を分けました。
