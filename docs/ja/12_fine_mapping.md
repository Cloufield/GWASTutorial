---
module_id: 12_fine_mapping
type: hands_on
title: ファインマッピングの基礎
prerequisites: [06_Association_tests]
produces: [sig_locus_mt.raw, sig_locus_mt.ld, susie_pip.tsv]
primary_script: calculate_ldr.sh
tools: [python3, plink, R, susieR]
concepts:
  - fine-mapping
  - posterior inclusion probability
  - credible set
  - SuSiE
---

# ファインマッピング {#fine-mapping}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../12_fine_mapping/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## はじめに {#introduction}

疾患の GWAS で有意な関連が認められた座位（ゲノム領域）内で、その疾患の原因となる変異を同定するのがファインマッピングの目的です。

GWAS で有意なシグナルを見つけた後、真の原因変異と連鎖不平衡（LD）にあるだけの変異と区別し、原因である可能性が高い変異を絞り込みます。

!!! info "ファインマッピングとは"
    形質と有意に関連するゲノム領域で、原因である可能性が最も高い変異を同定する統計手法です。次の区別に役立ちます。

    - **原因変異**　形質に直接影響する変異
    - **タグ変異**　原因変異と LD にあるためにのみ関連が見られる変異

個人単位のデータでは、通常は次の重回帰モデルを当てはめます。

$$y = Xb + e$$

記号の意味は以下のとおりです。

- $y$ は表現型ベクトルです。
- $X$ は遺伝子型行列です。
- $b = (b_1, …, b_J)^T$ は各変異の遺伝的効果からなるベクトルです。
- $e$ は誤差項です。

ベイズ法では、変異 $j$ の効果がゼロでないこと（原因変異であること）を支持する証拠の強さを表す**事後包含確率（posterior inclusion probability、PIP）**を推定します。

!!! info "PIP（事後包含確率）"
    PIP は観測データのもとで変異が原因である確率です。変異 $j$ を原因変異として含む全モデルの**事後確率**を合計します。

    $$ PIP_j := Pr(b_j \neq 0 | X, y) $$

    - PIP は 0 から 1 の間の値を取ります。
    - 大きいほど原因変異であることを強く支持します。
    - PIP > 0.5 の変異は有力な候補と見なされることがよくあります。

!!! info "ベイズ法と事後確率"
    ベイズ流ファインマッピングでは、ベイズの定理から各モデル（原因変異の組み合わせ）の事後確率を計算します。

    $$ Pr(M_m | O) = \frac{Pr(O | M_m) Pr(M_m)}{\sum_{i=1}^n Pr(O | M_i) Pr(M_i)} $$

    記号の意味は以下のとおりです。

    - $O$ は観測データ（遺伝子型と表現型）です。
    - $M$ はモデル（ここでは原因変異の組み合わせ）です。
    - $Pr(M_m | O)$ はモデル $m$ の**事後確率**（データが与えられたときにモデル $m$ が正しい確率）です。
    - $Pr(O | M_m)$ は**尤度**（モデル $m$ のもとでそのデータが観測される確率）です。
    - $Pr(M_m)$ はモデル $m$ の**事前分布**（モデル $m$ が正しいと事前に考える確率）です。
    - $\sum_{i=1}^n Pr(O | M_i) Pr(M_i)$ は**周辺尤度**（データが観測される確率）、すなわち $Pr(O)$ です。

!!! info "信用集合"
    **信用集合（credible set）**は、確率 $\alpha$ ですべての原因変異を含む最小の変異集合です。

    1 座位に原因変異が一つと仮定すると、次のように計算できます。

    1. 変異を事後確率の高い順に並べます。
    2. 累積和が $\geq \alpha$ になるまで確率を足します。

    通常は **95% 信用集合**（$\alpha = 0.95$）を報告します。モデル上、真の原因変異が集合に含まれる事後確率が 95% 以上という意味です。

    !!! tip "信用集合の解釈"
        - 集合が小さいほどファインマッピングの解像度が高くなります。
        - 原因変異が複数あれば、SuSiE などで複数の信用集合を同定できます。

!!! note "主なファインマッピングツール"

    **領域内の原因変異を一つと仮定する方法**

    - **ABF**（Approximate Bayes Factor、近似ベイズ因子）は原因変異が一つのときの高速な手法です。

    **領域内に複数の原因変異を許す方法**

    - **SuSiE / SuSiE-RSS** は単一効果の和で表すモデルで、個人単位のデータまたは要約統計量を使います。
    - **CAVIAR、CAVIARBF、eCAVIAR** はベイズ法を用います。
    - **FINEMAP** は要約統計量を用いるベイズ法です。

    **少数の大きな効果と多数の微小な効果を仮定する方法**

    - **SuSiE-inf** は SuSiE を混合効果に拡張します。
    - **FINEMAP-inf** は FINEMAP を混合効果に拡張します。

    **祖先集団をまたぐファインマッピング**

    - **SUSIEX** は SuSiE を祖先集団横断解析に拡張します。
    - **MESuSiE**（Multi-ancestry SuSiE）は複数の祖先集団の GWAS 要約統計量から共通および集団特異的な原因シグナルをモデル化します。集団間の LD の違いに対応し、変分推論で大規模計算を可能にします。
    - **MultiSuSiE** は原因変異の効果量が集団ごとに異なり得るよう SuSiE を拡張します。複数の祖先集団を含む大規模データで、計算コストを抑えつつ検出力と解像度を向上させた例があります。

    詳しくは[こちら](https://cloufield.github.io/CTGCatalog/Tools_Fine_mapping_README/)を参照してください。

この実習では **SuSiE** を例に説明します。SuSiE は「Sum of Single Effects」の略です。

---


### SuSiE モデル {#susie-model}

SuSiE の基本は、遺伝的効果のベクトルを単一効果の和に分解することです。

$$b = \sum_{l=1}^L b_l $$

ここでは次のように考えます。

- 各 $b_l = (b_{l1}, …, b_{lJ})^T$ は**単一効果**ベクトルで、ゼロでない要素を一つだけ含みます。
- $L$ は原因変異数の上限です。
- **反復ベイズ逐次選択法（Iterative Bayesian Stepwise Selection、IBSS）**でモデルを当てはめます。

!!! info "なぜ「単一効果の和」なのでしょうか"
    SuSiE はそれぞれが一つの原因変異に対応する単一効果を複数足し合わせて遺伝的効果を表します。これにより次のことができます。

    - 領域内の複数の原因変異を同定する
    - 変異間の LD を考慮する
    - 変異ごとの PIP と各原因シグナルの信用集合を求める

---


### SuSiE-RSS（要約統計量） {#susie-rss-summary-statistics}

SuSiE で要約統計量を使うため、十分統計量を入力とするように IBSS を改変したのが IBSS-ss です。SuSiE-RSS は要約統計量（効果量、標準誤差、LD 行列）から十分統計量を近似し、個人単位のデータなしでファインマッピングを行います。

!!! quote "SuSiE と SuSiE-RSS の文献"
    詳しくは以下を参照してください。

    - **SuSiE（個人単位のデータ）**　 Wang, G., Sarkar, A., Carbonetto, P., & Stephens, M. (2020). A simple new approach to variable selection in regression, with application to genetic fine mapping. *Journal of the Royal Statistical Society: Series B*, 82(5), 1273-1300.

    - **SuSiE-RSS（要約統計量）**　 Zou, Y., Carbonetto, P., Wang, G., & Stephens, M. (2022). Fine-mapping from summary data with the "Sum of Single Effects" model. *PLoS Genetics*, 18(7), e1010299. [論文](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1010299)

---




## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **データ**　`12_fine_mapping` 内の第 06 章の関連解析結果を固定したアーカイブを使います。まず `01_Dataset` で第 01 章の遺伝子型 ZIP を展開します。
    - **出力**　スクリプトで `sig_locus.tsv` と `sig_locus.snplist` を再作成します。
    - **参照データ**　第 01 章のパネルを使い、BIM の A1 と各 ID 内の ALT アレルを一致させます。
    - **ソフトウェア**　Python 3、PLINK 1.9、R、[susieR](https://stephenslab.github.io/susieR/) を使います。

!!! tip "領域の選定"
    通常の手順は次のとおりです。

    - GWAS のリード変異を同定します（例として $p < 5 \times 10^{-8}$ の変異）。
    - 各リード変異の周囲に解析領域（例として ±500 kb または ±1 Mb）を設定します。
    - 領域内の全変異の要約統計量を抽出します。

## サンプルスクリプト {#sample-script}

上記の入力を準備して susieR を導入し、`12_fine_mapping` で以下を実行します。最初のコマンドで領域を再構成して遺伝子型のアレル数を出力し、次のコマンドで符号付き LD を計算して SuSiE-RSS を当てはめます。

```bash
bash calculate_ldr.sh && Rscript run_susie.R
```

### 保存済みの例の再現 {#rebuild-the-frozen-example}

第 06 章の新しい解析とは独立に、このフォルダーの保存済み `1kgeas.B1.glm.firth.gz` を使います。1,128,732 行中 220,793 件の検定が失敗しています。シミュレーションの原因変異 `2:55620927:G:A` も失敗しているため、信用集合が小さくても因果的解釈には限界があります。

`prepare_locus.py` は chr2:55,513,738 からの距離が 500 kb 未満で検定に成功した相加モデルの結果を選び、379 行を第 01 章の展開済み BIM にそろえます。数えるアレルは BIM A1（ALT）です。検定アレルが REF なら Z と対数 OR の符号を反転し、OR は逆数にし、頻度は 1 から元の値を引きます。SE と P は変えません。保存済みの `Z_STAT` は報告時の精度で保持します。ここで [PLINK](https://www.cog-genomics.org/plink/2.0/formats#glm_logistic) が出力するのは Wald の Z です。丸めた OR と SE からの再計算ではわずかな差が出ます。別の検定の P 値から Z を求めないでください。

## LD 行列の計算 {#ld-matrix-calculation}

```bash
cd 12_fine_mapping
bash calculate_ldr.sh
```

スクリプトは表とリストを再作成し、BIM の順序とアレルを確認し、PLINK 1.9 でアレル数を出力します。R では全列の ID とアレルを確認し、欠損したドサージを列平均で補完して符号付き相関を計算します。全ペアに共通の 504 人を使えます。ペアごとに欠損を除くと行列が不定になることがあります。別途出力する `sig_locus_mt_r2.ld` は方向の情報を失うため可視化専用です。

パネルはシミュレーション研究と標本が重なりますが、QC、欠損、共変量調整は一致しません。可能なら研究標本内で同じ条件で計算した LD を使い、PIP の解釈前に LD と要約統計量の不整合を調べます。
## SuSiE-R による要約統計量からのファインマッピング {#fine-mapping-with-summary-statistics-using-susie-r}

---


### インストール {#installation}

!!! example "SuSiE-R パッケージの導入"
    ```r
    # Install from CRAN
    install.packages("susieR")
    
    # Or install from GitHub for latest version
    # install.packages("devtools")
    # devtools::install_github("stephenslab/susieR")
    ```

---


### SuSiE-RSS の実行 {#running-susie-rss}

```bash
Rscript run_susie.R
```

実習では `susie_rss(z = s$Z, R = R, n = median(s$N), L = 10, estimate_residual_variance = FALSE)` を使います。二値形質の解析で観測数は 488～496 の範囲にあり、共通の N を 495 として近似します。スクリプトは両端の値でも再推定し、PIP の変化の絶対値の最大値を報告し、収束を確認して `susie_pip.tsv` を出力します。この感度分析でモデルや LD の不整合は解消できません。

### SuSiE の結果の解釈 {#interpreting-susie-results}

PIP は当てはめたモデルと利用可能な変異のもとでの包含確率です。信用集合は同じシグナルを説明し得る候補の集まりです。純度と LD を確認してください。集合が得られない場合もあり、最も強い関連を示すタグが原因とは限りません。

```r
# In R from 12_fine_mapping
source("run_susie.R")
plot(s$POS, fitted_rss$pip, xlab = "Position on chromosome 2", ylab = "PIP")
```

[ノートブック](../finemapping_susie.ipynb)ではローカルの R と PLINK を Python から呼び、同じ手順を実行します。

---

## 重要用語 {#key-terms}

ファインマッピング、事後包含確率、信用集合、SuSiE、SuSiE-RSS、連鎖不平衡行列

---

## 参考文献 {#references}

---


### SuSiE の手法に関する論文 {#susie-method-papers}

- **SuSiE（個人単位のデータ）**　 Wang, G., Sarkar, A., Carbonetto, P., & Stephens, M. (2020). A simple new approach to variable selection in regression, with application to genetic fine mapping. *Journal of the Royal Statistical Society: Series B*, 82(5), 1273-1300. https://doi.org/10.1111/rssb.12388

- **SuSiE-RSS（要約統計量）**　 Zou, Y., Carbonetto, P., Wang, G., & Stephens, M. (2022). Fine-mapping from summary data with the "Sum of Single Effects" model. *PLoS Genetics*, 18(7), e1010299. https://doi.org/10.1371/journal.pgen.1010299

---


### ファインマッピングの総説 {#fine-mapping-reviews}

- Schaid, D. J., Chen, W., & Larson, N. B. (2018). From genome-wide associations to candidate causal variants by statistical fine-mapping. *Nature Reviews Genetics*, 19(8), 491-504. https://doi.org/10.1038/s41576-018-0016-z

---


### ソフトウェアとツール {#software-and-tools}

- **PLINK**: Purcell, S., Neale, B., Todd-Brown, K., Thomas, L., Ferreira, M. A., Bender, D., ... & Sham, P. C. (2007). PLINK: a tool set for whole-genome association and population-based linkage analyses. *The American Journal of Human Genetics*, 81(3), 559-575. https://doi.org/10.1086/519795

- **SuSiE-R の資料**　[https://stephenslab.github.io/susieR/](https://stephenslab.github.io/susieR/)

- **ファインマッピングツール一覧**　[https://cloufield.github.io/CTGCatalog/Tools_Fine_mapping_README/](https://cloufield.github.io/CTGCatalog/Tools_Fine_mapping_README/)

## 訂正履歴 {#correction}

- **2026-12-21 · A02** 効果、オッズ、頻度、符号付き LD を BIM A1 にそろえました。
- **2026-12-21 · A09** 推定の失敗件数を数え、保存済みデータと新規解析を区別しました。
- **2026-12-21 · A16** 保存済み GWAS から 1 領域を再構成し、マーカーの順序を確認しました。
- **2026-12-21 · A17** SuSiE-RSS でサンプルサイズの中央値と両端の値を比較しました。
- **2026-12-21 · R02, A02** 実行可能な例を復元し、保存済みの Wald 統計量を明記しました。
- **2026-12-21** Markdown でリストが正しく表示されるよう空行を追加しました。
