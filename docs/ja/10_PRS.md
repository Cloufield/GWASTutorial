---
module_id: 10_PRS
type: hands_on
title: PRS の基礎
prerequisites: [04_Data_QC, 06_Association_tests]
produces: [1kgeas.clumped]
primary_script: clumping.sh
tools: [plink, plink2, python]
concepts:
  - polygenic risk score
  - clumping and thresholding
---

# ポリジェニックリスクスコア {#polygenic-risk-scores}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../10_PRS/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## 定義 {#definition}

**ポリジェニックリスクスコア（PRS）**は**ポリジェニックスコア（PGS）**や**遺伝的リスクスコア（GRS）**とも呼ばれます。特定の疾患・形質に対する遺伝的変異の効果をまとめた値で、関連アレル数の重み付き和です。

個人 j の PRS は次式で求めます。

$$PRS_j = \sum_{i=1}^{M} x_{i,j}\beta_i$$

- $\beta_i$ は変異 $i$ の効果量です。
- $x_{i,j}$ は個人 $j$ の変異 $i$ における効果アレル数です。
- $M$ は変異数です。

---


## PRS 解析の流れ {#prs-analysis-workflow}

1. ベースデータから **PRS モデルを構築**します。
2. **検証**によって最適なパラメータを選びます。
3. 独立集団で**評価**します。

---


## 手法 {#methods}

|分類|説明|代表的な手法|
|-|-|-|
|P 値に閾値を設定| P + T |C+T、PRSice|
|効果量の縮小推定| ゲノム全体の PRS モデル |LDpred、PRS-CS|

ここでは実習データによる PRS モデルの構築を簡単に紹介し、続いて PGS Catalog からモデルを取得して実習用の遺伝子型に適用する方法を示します。

---

## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **遺伝子型データ（PLINK バイナリ）**　[04_Data_QC/sample_data.clean](04_Data_QC.md) を使います。
    - **重み**　クランピングとスコア計算に `extract.sh` で準備する BBJ の 2 型糖尿病（T2D）データを使います。別途、第 06 章の例で LD クランピングを説明します。
    - **ソフトウェア**　クランピングは PLINK 1.9、スコア計算と PCA は PLINK 2、抽出は Python 3.10 以上で行います。
    - **参照先 PGS Catalog**（任意）　[PLINK を用いた PRS の計算](#calculate-prs-using-plink)に公開スコアを使えます。

---

## サンプルスクリプト {#sample-script}

!!! example "C+T の補助スクリプトを実行"
    ```bash
    cd 10_PRS
    bash extract.sh && bash clumping.sh
    ```

先に `../04_Data_QC/sample_data.clean.bim` を準備します。補助スクリプトは [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706) から BBJ T2D データ（症例 45,383 人、対照 132,032 人）を取得します。[共有キャッシュ](datasets.md#gwas-summary-statistics)があれば `bash extract.sh --offline` を実行します。

GRCh37 の座標とアレルのペアを QC 済みパネルと照合し、パネルの ID を用いて `GCST90018706.T2D.tsv.gz` を出力します。Catalog では `BETA` と `AF_Allele2` の効果アレルはともに `Allele2` です。計算前に一致数とアレル頻度を確認してください。リリースを変えたらクランピングとスコア計算をやり直します。同梱のシミュレーション表現型に変更はありません。

---

## PLINK を用いた C+T/P+T {#ctpt-using-plink}

P+T は Pruning + Thresholding の略で、Clumping and Thresholding（C+T）とも呼ばれます。簡単で分かりやすい PRS モデルの構築法です。

!!! info "クランピング"

    クランピングとは P 値に基づく LD プルーニングです。同じ領域に強い LD を示す有意な関連が複数あるときに、変異を選ぶ方法です。

    PLINK のクランピングには重要なパラメータが三つあります。

    - clump-p1 0.0001       # インデックス SNP の有意水準
    - clump-r2 0.10         # クランピングの LD 閾値
    - clump-kb 250          # クランピングの物理距離の閾値

以下は第 06 章の関連解析結果を使う例で、`1kg_eas.clumped` を出力します。BBJ スコアの場合は `clumping.sh` が `t2d_plink_reduced.txt` に `--clump-p1 1 --clump-r2 0.1 --clump-kb 250` を指定し、`1kgeas.clumped` を出力します。P 値の範囲を広げることで複数の閾値を評価できます。

!!! example "PLINK による第 06 章の結果のクランピング"

    ```
    #!/bin/bash
    
    plinkFile=../04_Data_QC/sample_data.clean
    sumStats=../06_Association_tests/1kgeas.B1.glm.firth
    
    plink \
        --bfile ${plinkFile} \
        --clump-p1 0.0001 \
        --clump-r2 0.1 \
        --clump-kb 250 \
        --clump ${sumStats} \
        --clump-snp-field ID \
        --clump-field P \
        --out 1kg_eas
    ```

    出力ログ
    ```
    --clump: 40 clumps formed from 307 top variants.
    ```

    ヘッダーと最初の SNP のまとまり（clump）だけを確認します。

    ```
    head -n 2 1kg_eas.clumped
      CHR    F              SNP         BP        P    TOTAL   NSIG    S05    S01   S001  S0001    SP2
    2    1   2:55513738:C:T   55513738   1.69e-15       52      0      3      1      6     42 2:55305475:A:T(1),2:55338196:T:C(1),2:55347135:G:A(1),2:55351853:A:G(1),2:55363460:G:A(1),2:55395372:A:G(1),2:55395578:G:A(1),2:55395807:C:T(1),2:55405847:C:A(1),2:55408556:C:A(1),2:55410835:C:T(1),2:55413644:C:G(1),2:55435439:C:T(1),2:55449464:T:C(1),2:55469819:A:T(1),2:55492154:G:A(1),2:55500529:A:G(1),2:55502651:A:G(1),2:55508333:G:C(1),2:55563020:A:G(1),2:55572944:T:C(1),2:55585915:A:G(1),2:55599810:C:T(1),2:55605943:A:G(1),2:55611766:T:C(1),2:55612986:G:C(1),2:55619923:C:T(1),2:55622624:G:A(1),2:55624520:C:T(1),2:55628936:G:C(1),2:55638830:T:C(1),2:55639023:A:T(1),2:55639980:C:T(1),2:55640649:G:A(1),2:55641045:G:A(1),2:55642887:C:T(1),2:55647729:A:G(1),2:55650512:G:A(1),2:55659155:A:G(1),2:55665620:A:G(1),2:55667476:G:T(1),2:55670729:A:G(1),2:55676257:C:T(1),2:55685927:C:A(1),2:55689569:A:T(1),2:55689913:T:C(1),2:55693097:C:G(1),2:55707583:T:C(1),2:55720135:C:G(1)
    ```

---


## PRS-CS による効果量の縮小推定 {#beta-shrinkage-using-prs-cs}

$$ \beta_j | \Phi_j \sim N(0,\phi\Phi_j) ,  \Phi_j \sim g $$

参考文献　Ge, T., Chen, C. Y., Ni, Y., Feng, Y. C. A., & Smoller, J. W. (2019). Polygenic prediction via Bayesian regression and continuous shrinkage priors. Nature communications, 10(1), 1-10.

---


## パラメータの調整 {#parameter-tuning}

|手法|説明|
|-|-|
|交差検証|10 分割交差検証を行います。通常は大規模な遺伝子型データが必要です。|
|独立集団|同じ祖先集団から得た独立の標本で検証します。|
|疑似検証|ベース GWAS の要約統計量だけで最適な縮小パラメータ一つを推定できる手法もあります。|

---


## PGS Catalog {#pgs-catalog}

GWAS Catalog と同様に、PGS Catalog から公開済みの PRS モデルをダウンロードできます。

URL　http://www.pgscatalog.org/

<img width="800" alt="PGS Catalog の画面例" src="https://user-images.githubusercontent.com/40289485/213737219-efe31848-ab72-4962-9045-2203a0733728.png">

参考文献　Lambert, S. A., Gil, L., Jupp, S., Ritchie, S. C., Xu, Y., Buniello, A., ... & Inouye, M. (2021). The Polygenic Score Catalog as an open database for reproducibility and systematic evaluation. Nature Genetics, 53(4), 420-425.

---


## PLINK を用いた PRS の計算 {#calculate-prs-using-plink}

```
plink --score <score_filename> [variant ID col.] [allele col.] [score col.] ['header']
```

- `<score_filename>` はスコアファイルです。
- `[variant ID col.]` は変異 ID の列番号です。
- `[allele col.]` は効果アレルの列番号です。
- `[score col.]` は効果量の列番号です。
- `['header']` で先頭のヘッダー行を飛ばします。

`plink --score` の詳細は[こちら](https://www.cog-genomics.org/plink/1.9/score)を参照してください。

!!! example
    ```
    # genotype data
    plinkFile=../04_Data_QC/sample_data.clean
    # summary statistics for scoring
    sumStats=./t2d_plink_reduced.txt
    # SNPs after clumping
    awk 'NR>1 && NF>=3{print $3}' 1kgeas.clumped >  1kgeas.valid.snp
    
    plink \
        --bfile ${plinkFile} \
        --score ${sumStats} 1 2 3 header \
        --extract 1kgeas.valid.snp \
        --out 1kgeas
    ```


P 値で閾値を設定するには、範囲ファイルと P 値ファイルを作成します。

使用するオプションは次のとおりです。
```
--q-score-range <range file> <data file> [variant ID col.] [data col.] ['header']
```

!!! example
    ```
    # SNP - P value file for thresholding
    awk 'NR>1 {print $1,$4}' ${sumStats} > SNP.pvalue
    
    # create a range file with 3 columns: range label, p-value lower bound, p-value upper bound
    cat > range_list << EOF
    pT0.001 0 0.001
    pT0.05 0 0.05
    pT0.1 0 0.1
    pT0.2 0 0.2
    pT0.3 0 0.3
    pT0.4 0 0.4
    pT0.5 0 0.5
    EOF
    ```

    次に P 値の範囲を指定してスコアを求めます。

    ```
    plink2 \
        --bfile ${plinkFile} \
        --score ${sumStats} 1 2 3 header cols=nallele,scoreavgs,denom,scoresums \
        --q-score-range range_list SNP.pvalue \
        --extract 1kgeas.valid.snp \
        --out 1kgeas
    ```

    以下のファイルが出力されます。
    ```
    1kgeas.pT0.001.sscore
    1kgeas.pT0.05.sscore
    1kgeas.pT0.1.sscore
    1kgeas.pT0.2.sscore
    1kgeas.pT0.3.sscore
    1kgeas.pT0.4.sscore
    1kgeas.pT0.5.sscore
    ```

    GCST90018706 の例ではクランピング後、閾値 0.1 で 31,324 変異が残りました。第 04 章の QC 済みパネルの先頭 3 人のスコアを示します。

    ```bash
    head -n 4 1kgeas.pT0.1.sscore
    ```

    ```text
    #IID  ALLELE_CT  DENOM  SCORE1_AVG  SCORE1_SUM
    HG00403  62100  62648  0.000202324  12.6752
    HG00404  62182  62648  0.000253166  15.8604
    HG00406  61840  62648  9.02421e-05  5.65349
    ```

### スコアの評価 {#evaluating-the-scores}

PLINK 2 の `.sscore` ファイルには `10_PRS` から `prs_tutorial.ipynb` を使います。ラベルは `range_list` に由来し、0.001 から始まります。例では `SCORE1_AVG`（合計を対応するアレル数で割った値）を使うので、合計との比較前に分母を確認します。以前の `.profile` 実習では PLINK 1 のスコアと専用の入力を使います。以前の解析対象はそれぞれ 498 人中 199 人、502 人中 200 人が症例でした。欠損のない対象者を毎回数え直してください。

`prslink==0.0.1` を導入した Python 3.10 カーネルを使います。IID のみで結合するため、各ファイルで IID の重複と欠損がないことを確認します。家系間で IID が重複する場合は、先に共通の FID/IID 対応表を使ってください。確認表の各行にはその時点までの全入力に共通する ID 数が示されます。最終解析では欠損値と無効な症例コードも除きます。PRSlink 0.0.1 は浮動小数点のアウトカムを量的形質と扱うため、0/1 に変換したアウトカムは整数で保持します。TYPE=B、N、N_CASE を確認します。以前のノートブック（`docs/prs_evaluation.ipynb`）では、同一標本で形式だけを変えて比較するためのプロファイル再作成も示します。

<span id="the-simulated-t2d-population-prevalence-is-k-04-report-the-observed-case-fraction-separately-scores-and-thresholds-are-compared-in-the-same-simulated-sample-here-select-thresholds-in-validation-data-and-evaluate-a-fixed-model-in-independent-individuals-or-use-nested-resampling-record-exclusions-at-each-merge-both-simulation-and-scoring-involve-t2d-summary-effects-verify-the-two-weight-sources-and-check-discovery-overlap-and-evaluate-calibration-as-well-as-discrimination"></span>
シミュレーションでの T2D の集団有病率は K = 0.4 です。標本中の症例割合は別に報告します。ここでは同じ模擬標本内でスコアと閾値を比較しています。実際は検証データで閾値を選んで固定したモデルを独立標本で評価するか、入れ子型の再標本化を用います。結合のたびに除外例を記録します。シミュレーションとスコア計算の両方で T2D の効果推定値を使うため、各重みの出所と発見研究との重複を確認し、識別能と較正の両方を評価してください。

---


## PRS のメタスコア法 {#meta-scoring-methods-for-prs}

近年、複数の形質からメタスコア法で作った PRS が単一形質による PRS を上回り得ることが示されました。
Inouye らはこの手法を初めて使い、複数の PRS から冠動脈疾患（CAD）の PRS モデルを構築しました。

!!! note "メタスコアによる PRS 構築の利点"

    - マーカーの網羅性の向上
    - 遺伝子型判定やインピュテーションの不確実性の低減
    - 効果量の推定精度の向上

    参考文献　Inouye, M., Abraham, G., Nelson, C. P., Wood, A. M., Sweeting, M. J., Dudbridge, F., ... & UK Biobank CardioMetabolic Consortium CHD Working Group. (2018). Genomic risk prediction of coronary artery disease in 480,000 adults: implications for primary prevention. Journal of the American College of Cardiology, 72(16), 1883-1893.

!!! info "Elastic net"
    Elastic net は相関の強い変数がある場合によく使う変数選択法です。例えば関連のある疾患の PRS 同士は強く相関しがちです。線形回帰やロジスティック回帰の当てはめで L1 と L2 の罰則を加えます（正則化）。

    $$\hat\beta=\arg\min_{\beta}\left(\|y-X\beta\|_2^2+\lambda_2\|\beta\|_2^2+\lambda_1\|\beta\|_1\right)$$

    切片に罰則は付けません。二値アウトカムには適切な負の対数尤度を使います。
    検証後、遺伝相関のある他の疾患の個別の PRS から次のように PRS を作成できます。  

    $$PRS_{meta} = {w_1}PRS_{Trait1} + {w_2}PRS_{Trait2} + {w_3}PRS_{Trait3} + ... $$

    例　Abraham, G., Malik, R., Yonova-Doing, E., Salim, A., Wang, T., Danesh, J., ... & Dichgans, M. (2019). Genomic risk score offers predictive performance comparable to clinical risk factors for ischaemic stroke. Nature communications, 10(1), 1-10.

---



## 重要用語 {#key-terms}

ポリジェニックリスクスコア、ポリジェニックスコア、クランピングと閾値設定、LDpred、PRS-CS、PGS Catalog

---

## 参考文献 {#references}

- **PLINK** : Purcell, Shaun, et al. "PLINK: a tool set for whole-genome association and population-based linkage analyses." The American journal of human genetics 81.3 (2007): 559-575.
- **PGS Catalog** : Lambert, Samuel A., et al. "The Polygenic Score Catalog as an open database for reproducibility and systematic evaluation." Nature Genetics 53.4 (2021): 420-425.
- **PRS-CS** : Ge, Tian, et al. "Polygenic prediction via Bayesian regression and continuous shrinkage priors." Nature communications 10.1 (2019): 1-10.
- **PRS の実習**　 Choi, Shing Wan, Timothy Shin-Heng Mak, and Paul F. O’Reilly. "Tutorial: a guide to performing polygenic risk score analyses." Nature protocols 15.9 (2020): 2759-2772.
- **metaGRS 1**: Inouye, M., Abraham, G., Nelson, C. P., Wood, A. M., Sweeting, M. J., Dudbridge, F., ... & UK Biobank CardioMetabolic Consortium CHD Working Group. (2018). Genomic risk prediction of coronary artery disease in 480,000 adults: implications for primary prevention. Journal of the American College of Cardiology, 72(16), 1883-1893.
- **metaGRS 2**: Abraham, G., Malik, R., Yonova-Doing, E., Salim, A., Wang, T., Danesh, J., ... & Dichgans, M. (2019). Genomic risk score offers predictive performance comparable to clinical risk factors for ischaemic stroke. Nature communications, 10(1), 1-10.

## 訂正履歴 {#correction}

- **2026-12-21 · A12** シミュレーションで有病率を 0.4 と設定し、欠損のない対象者を別に数えました。
- **2026-12-21 · A13** PLINK 2 のスコア計算と旧プロファイルを分け、ファイル名の競合を回避しました。
- **2026-12-21 · A14** 標本内評価であることを明記し、独立した評価を求めるようにしました。
- **2026-12-21 · A43** マーカーの添字と Elastic net のノルムを修正しました。
- **2026-12-21 · B02** ソースファイルとサイトで章間のリンクを修正しました。
- **2026-12-21 · B02** リポジトリでは各章のディレクトリにリンクし、サイトへの出力時にページへのリンクに変換します。
- **2026-12-21 · A13** 動作を確認した PRSlink のインターフェースとファイルごとの標本確認方法を記載しました。
- **2026-12-21** クランピング前に BBJ のリリース、列名、アレルの符号化を確認します。
- **2026-12-21** 説明文を目次から外し、元のリンクを維持しました。
- **2026-12-21** 計算前に Catalog の T2D 重みを QC 済みパネルと照合しました。
- **2026-12-21** 二つのクランピング例を区別し、GCST90018706 で PLINK 2 スコアを更新しました。
- **2026-12-21** 共通のデータ一覧にリンクしました。
