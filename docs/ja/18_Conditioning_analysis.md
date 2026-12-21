---
module_id: 18_Conditioning_analysis
type: hands_on
title: 条件付き解析
prerequisites: [06_Association_tests]
tools: [plink2, gcta]
concepts:
  - conditional analysis
  - GCTA-COJO
  - independent signals
---

# 条件付き解析 {#conditioning-analysis}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../18_Conditioning_analysis/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


一つの領域に複数の関連シグナルが存在することがあります。特に領域プロットで複雑な LD 構造が見える場合に注意します。
条件付き解析では、一つのシグナルを条件にすることで独立したシグナルを分離します。

---

**このページの目次**

[TOC]

---

## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **ソフトウェア PLINK 2**（`plink2`）でドサージや遺伝子型を出力し、リード変異を共変量にします（[リード変異を共変量に加える](#adding-the-lead-variant-to-the-covariates)）。
    - **ソフトウェア GCTA**　**COJO** を使い、**要約統計量**と外部の **LD** から段階的に条件付き解析を行います（[GCTA-COJO](#gcta-cojo)）。
    - **データ**　手順に応じて個人単位の遺伝子型・表現型、**または** GWAS 要約統計量と LD 参照パネルを使います。

---

## 統計モデル {#statistical-model}

標準的な GWAS では表現型 $Y$ を次のようにモデル化します。

$$ Y = \mu + \beta_1 G_1 + \epsilon $$

$G_1$ は対象変異の遺伝子型、$\beta_1$ はその効果量、$\epsilon$ は誤差項です。

リード変異 $G_2$ を条件とするときは、回帰モデルに共変量として加えます。

$$ Y = \mu + \beta_1 G_1 + \beta_2 G_2 + \epsilon $$

これにより $G_2$ の効果を調整しながら $G_1$ と $Y$ の関連を検定できます。$G_2$ による効果を取り除くことで独立した関連シグナルが見えてきます。

条件付き解析の方法には次のようなものがあります。

- リード変異を段階的に共変量に加え、関連検定を繰り返します。
- [GWAS 要約統計量による条件付き・同時関連解析（GCTA-COJO）](https://www.nature.com/articles/ng.2213)を使います。

---


## リード変異を共変量に加える {#adding-the-lead-variant-to-the-covariates}

まず各人の遺伝子型（ドサージ）をテキストファイルに抽出し、共変量に加えます。

```sh
plink2 \
  --pfile chr1.dose.Rsq0.3 vzs \
  --extract chr1.list \
  --threads 1 \
  --export A \
  --out genotype/chr1
```

出力形式は [Export non-PLINK 2 fileset](https://www.cog-genomics.org/plink/2.0/data#export) を参照してください。

各 `.raw` の列名からカウント対象のアレルを確認します。PLINK 2 の `--export A` は通常 REF を数えます。暫定的な REF の割り当てを確認し、別のアレルを指定するには `--export-allele` を使います。二倍体の 2 アレル変異で切片のあるモデルでは $g$ を $2-g$ に置き換えると係数の符号と切片が変わりますが、調整の結果は同じです。

一意の FID と IID の組で結合し、両側で未一致の ID を確認して解析順に戻し、欠損ドサージの扱いを決めます。ファイル間で並び順が同じと仮定しないでください。欠損のない対象者数を確認し、同じ標本で周辺モデルを再推定します。

!!! note
    条件付き解析のオプションを備えた関連解析ソフトウェアもあります。PLINK では `--condition <variant ID> ` に変異 ID のリストを指定するだけで条件付き解析が行えます。

---


## GCTA-COJO {#gcta-cojo}

元の遺伝子型や表現型が使えない場合は、GCTA-COJO で要約統計量と外部 LD 参照パネルを使って解析できます。

`cojo-top-SNPs 10` は段階的にモデルを選択し、独立した関連を示す SNP を 10 個選びます（有意でない SNP も含みます）。

```
gcta \
  --bfile chr1 \
  --chr 1 \
  --maf 0.001 \
  --cojo-file chr1_cojo.input \
  --cojo-top-SNPs 10 \
  --extract-region-bp 1 152383617 5000 \
  --out chr1_cojo.output
```

!!! note
    `bfile` で LD を計算します。[血縁関係のない 4000 人超](https://yanglab.westlake.edu.cn/software/gcta/#COJO)が推奨されます。GCTA は確定した遺伝子型（ハードコール）から LD を推定します。

入力ファイルの形式 `less chr1_cojo.input`
```
ID      ALLELE1 ALLELE0 A1FREQ  BETA    SE      P       N
chr1:11171:CCTTG:C      C       CCTTG   0.0831407       -0.0459889      0.0710074       0.5172  180590
chr1:13024:G:A  A       G       1.63957e-05     -3.2714 3.26302 0.3161  180590
```
ここでは `A1` が効果アレルです。

次に `--cojo-cond` を使い、上で選んだ変異を条件とする新しい要約統計量を作成できます。

---



## 条件付き解析とファインマッピングの違い {#conditional-analysis-vs-fine-mapping}

どちらも領域内の関連シグナルを詳しく調べますが、問いと方法が異なります。

| 項目 | 条件付き解析 | ファインマッピング |
|--------|---------------------|--------------|
| **主な目的** | 領域内の**独立した関連シグナル**の同定 | 領域内の**原因変異**の同定 |
| **問い** | リード変異を調整しても独立したシグナルが複数ありますか？ | どの変異が原因である可能性が高いですか？ |
| **手法** | 回帰分析で変異を共変量に加え、残りの関連を検定 | ベイズ法で事後包含確率（PIP）を推定 |
| **出力** | 独立した関連の P 値 | 原因変異の PIP と信用集合 |
| **焦点** | **シグナルの分離**。独立したシグナルと相関したシグナルを区別 | **原因の推定**。原因変異と LD にあるタグ変異を区別 |
| **用途** | 独立したすべての関連シグナルを見つけたいとき | 最も有力な原因変異を特定したいとき |

!!! tip "相補的な利用"
    - まず**条件付き解析**で領域内の独立したシグナル数を調べることがよくあります。
    - 次に各独立シグナルに**ファインマッピング**を適用し、原因変異を探索します。
    - 両者を組み合わせると領域の遺伝的構造を総合的に理解できます。

---

## 重要用語 {#key-terms}

条件付き解析、GCTA-COJO、独立シグナル、ファインマッピング、リード変異、連鎖不平衡

---

## 参考文献 {#references}

- https://www.cog-genomics.org/plink/1.9/assoc
- Yang, J., Ferreira, T., Morris, A. P., Medland, S. E., Genetic Investigation of ANthropometric Traits (GIANT) Consortium, DIAbetes Genetics Replication And Meta-analysis (DIAGRAM) Consortium, ... & Visscher, P. M. (2012). Conditional and joint multiple-SNP analysis of GWAS summary statistics identifies additional variants influencing complex traits. Nature genetics, 44(4), 369-375.

## 訂正履歴 {#correction}

- **2026-12-21 · A23** カウント対象アレルを確認し、ID に基づく標本の結合を必須にしました。
