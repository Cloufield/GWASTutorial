---
module_id: 05_PCA
type: hands_on
title: サンプルの主成分分析
prerequisites: [04_Data_QC]
produces:
  - plink_results.eigenvec
  - plink_results.eigenvec.allele
  - plink_results_projected.sscore
primary_script: run_pca.sh
tools: [plink, plink2]
concepts:
  - principal component analysis
  - genetic relationship matrix
  - population stratification
  - linkage disequilibrium
---

# 主成分分析（PCA） {#principal-component-analysis-pca}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../05_PCA/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


PCA の目的は、**分散が最大になる方向を互いに直交するように順に求め**、元のデータと同じ次元か、より低い次元の部分空間にデータを射影することです。

!!! info "PCA の手順"
    <img width="600" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/ee6bccfd-cf65-4126-88b1-047fc835b69b">

!!! example "PCA の簡単な図解"
    
    元のデータ（下の操作可能な図と同じです）
    ```python
    import numpy as np
    np.random.seed(7)
    mean = [0, 0]
    cov = [[6.5, -3.8], [-3.8, 3.5]]
    pts = np.random.multivariate_normal(mean, cov, size=550)
    ```

    赤い矢印が第 1 主成分軸（PC1）、青い矢印が第 2 主成分軸（PC2）を表します。2 軸は直交します。

    次の図は移動や拡大縮小ができます。`05_PCA` フォルダーで `python3 plot_pca_interactive.py` を実行すると再作図できます。

    <iframe src="../assets/plots/05_pca/pca_illustration.html" width="100%" height="500" style="border:0;" title="PCA の図解（PC1 と PC2）"></iframe>

!!! info "主成分の解釈"
    同時分布が多変量正規分布に従う p 個の変数を考えます。**第 1 主成分**は元の変数の線形結合のうち、**最も多くの分散を説明する**変数です。第 2 主成分は第 1 主成分の影響を取り除いた後の分散を最も多く説明します。すべての分散を説明できるまで最大 p 回繰り返せます。

---


**このページの目次**

[TOC]

---


## 遺伝子型の PCA {#genotype-pca}

集団の層別化を補正するために、関連解析ではしばしば遺伝子型の主成分を共変量に加えます。
通常は SNP アレイから得た遺伝子型行列を使います。この PCA で使う共分散行列を**遺伝的関係行列（GRM）**と呼びます。
まず LD プルーニング後のコモン SNP で GRM を推定し、PCA を適用して**固有ベクトル**と**固有値**を求めます。
最後に、固有値の大きい順に上位 $k$ 本の固有ベクトルを使って元の遺伝子型を低次元の特徴空間に射影します（次元削減）。

!!! info "遺伝的関係行列（GRM）"
    <img width="600" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/767d940c-0ade-47b9-b53e-8e55cc3e0591">
    
    引用文献　Yang, J., Lee, S. H., Goddard, M. E., & Visscher, P. M. (2011). GCTA: a tool for genome-wide complex trait analysis. The American Journal of Human Genetics, 88(1), 76-82.
    
PCA には祖先集団の構造のほか、バッチ効果、血縁関係、エラーも表れます。外れ値の原因を調べてから解析に含めるか判断しましょう。対象集団と除外基準を事前に定め、人数を報告し、適切な共変量を用いた層別モデルや統合モデルを比較します。残余交絡や集団の代表性も確認します。

遺伝子型データへの PCA の適用については次の論文をお読みください。
Price, A., Patterson, N., Plenge, R. et al. Principal components analysis corrects for stratification in genome-wide association studies. Nat Genet 38, 904–909 (2006). https://doi.org/10.1038/ng1847 https://www.nature.com/articles/ng1847

関連解析に進む前に PCA の実行方法を学びましょう。

!!! info "遺伝子型 PCA の流れ"
    <img width="600" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/6a5880c7-10bd-4fac-a364-12ab14171f72">

---



## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **データ：遺伝子型（PLINK バイナリ）**（`sample_data.clean`）。[04_Data_QC](04_Data_QC.md) の QC 後のデータです。ゲノムビルドは高 LD 領域リストと合わせます（以下では **hg19/GRCh37**）。
    - **参照情報：高 LD 領域と HLA 領域**（`high-ld-hg19.txt`）。このフォルダーにある BED 形式に準じたリストです。[領域ファイルのダウンロード](#download-bed-like-files-for-high-ld-or-hla-regions)を参照してください。
    - **ソフトウェア：PLINK 1.9**（`plink`）。`--make-set` と `--write-set` で高 LD 領域と HLA 領域の SNP 集合を作ります。
    - **ソフトウェア：PLINK 2**（`plink2`）。LD プルーニング、KING による選別、PCA、射影に使います。[スクリプト例](#sample-script)を参照してください。

    PLINK のインストールと実習データの取得については [04_Data_QC の準備](04_Data_QC.md#preparation)をご覧ください。

---

### 高 LD 領域と HLA 領域の SNP の除外 {#exclude-snps-in-high-ld-or-hla-regions}
PCA の前に、高 LD 領域や HLA 領域にある SNP を遺伝子型データから除きます。

!!! quote "高 LD 領域や HLA 領域を除く理由"
    - Price, A. L., Weale, M. E., Patterson, N., Myers, S. R., Need, A. C., Shianna, K. V., Ge, D., Rotter, J. I., Torres, E., Taylor, K. D., Goldstein, D. B., & Reich, D. (2008). Long-range LD can confound genome scans in admixed populations. American journal of human genetics, 83(1), 132–139. https://doi.org/10.1016/j.ajhg.2008.06.005 

---

### 高 LD 領域と HLA 領域の BED 形式に準じたファイルのダウンロード {#download-bed-like-files-for-high-ld-or-hla-regions}

以下の GRCh37 の領域は `05_PCA/high-ld-hg19.txt` に収録されています。[一括実行スクリプト](#sample-script)はこのファイルを直接読み込みます。

!!! quote "高 LD 領域の出典"
    [https://genome.sph.umich.edu/wiki/Regions_of_high_linkage_disequilibrium_(LD)](https://genome.sph.umich.edu/wiki/Regions_of_high_linkage_disequilibrium_(LD))


!!! info "hg19 の高 LD 領域"
    ```txt title="high-ld-hg19.txt"
    1	48000000	52000000	highld
    2	86000000	100500000	highld
    2	134500000	138000000	highld
    2	183000000	190000000	highld
    3	47500000	50000000	highld
    3	83500000	87000000	highld
    3	89000000	97500000	highld
    5	44500000	50500000	highld
    5	98000000	100500000	highld
    5	129000000	132000000	highld
    5	135500000	138500000	highld
    6	25000000	35000000	highld
    6	57000000	64000000	highld
    6	140000000	142500000	highld
    7	55000000	66000000	highld
    8	7000000	13000000	highld
    8	43000000	50000000	highld
    8	112000000	115000000	highld
    10	37000000	43000000	highld
    11	46000000	57000000	highld
    11	87500000	90500000	highld
    12	33000000	40000000	highld
    12	109500000	112000000	highld
    20	32000000	34500000	highld
    ```

---


### 高 LD 領域と HLA 領域の SNP リストの作成 {#create-a-list-of-snps-in-high-ld-or-hla-regions}

手動で行う場合は、リポジトリのルートから `cd 05_PCA` を 1 回実行します。QC 済みのバイナリデータで `hild.set` を作り、以後のコマンドも同じディレクトリで実行します。

!!! example "同梱の高 LD 領域から SNP を抽出"
    
    ```
    plinkFile="../04_Data_QC/sample_data.clean"
    
    plink \
    	--bfile ${plinkFile} \
    	--make-set high-ld-hg19.txt \
    	--write-set \
    	--out hild
    ```
    
    これで領域内のすべての SNP が hild.set に出力されます。
    
    ```
    $head hild.set
    highld
    1:48000156:C:G
    1:48002096:C:G
    1:48003081:T:C
    1:48004776:C:T
    1:48006500:A:G
    1:48006546:C:T
    1:48008102:T:G
    1:48009994:C:T
    1:48009997:C:A
    ```

以降の解析では `--exclude hild.set` でこれらの SNP を除外できます。

---------

---

## PCA の手順 {#pca-steps}

!!! info "ゲノムデータを使った一般的な PCA の手順"

    1. LD プルーニング (https://www.cog-genomics.org/plink/2.0/ld#indep)
    2. 主成分の計算から近親者を除外（通常は第 2 度まで） (https://www.cog-genomics.org/plink/2.0/distance#king_cutoff)
    3. 血縁のないサンプルと LD プルーニング後の SNP で PCA を実行 (https://www.cog-genomics.org/plink/2.0/strat#pca)
    4. 全サンプルへの射影 (https://www.cog-genomics.org/plink/2.0/score#pca_project)

!!! info "LD プルーニングと PCA の MAF フィルター"
    安定した推定のため、LD プルーニングや PCA には通常 MAF > 0.01 または MAF > 0.05 の変異を使います（`--maf 0.01` または `--maf 0.05`）。

---------

---

## スクリプト例 {#sample-script}

[QC](04_Data_QC.md#sample-script) 後にリポジトリのルートから一括実行します。`05_PCA` にいる場合は、先に `cd ..` でルートに戻ります。

!!! example "全手順の一括実行"
    ```bash
    bash 05_PCA/run_pca.sh
    ```

高 LD 領域の SNP だけを抽出する補助スクリプトは [extract_highld.sh](https://github.com/cloufield/GWASTutorial/blob/main/05_PCA/extract_highld.sh) です。

!!! example "hild.set 作成後に 05_PCA で手動実行する場合"
    ```bash
    plinkFile="../04_Data_QC/sample_data.clean"
    outPrefix="plink_results"
    threadnum=2
    hildset="hild.set" 
    
    # LD-pruning, excluding high-LD and HLA regions
    plink2 \
            --bfile ${plinkFile} \
            --maf 0.01 \
    	    --threads ${threadnum} \
    	    --exclude ${hildset} \
    	    --indep-pairwise 500 50 0.2 \
            --out ${outPrefix}
    
    # Remove related samples using king-cutoff
    plink2 \
            --bfile ${plinkFile} \
    	    --extract ${outPrefix}.prune.in \
            --king-cutoff 0.0884 \
    	    --threads ${threadnum} \
            --out ${outPrefix}
    
    # PCA after pruning and removing related samples
    plink2 \
            --bfile ${plinkFile} \
            --keep ${outPrefix}.king.cutoff.in.id \
    	    --extract ${outPrefix}.prune.in \
            --maf 0.05 \
            --freq counts \
    	    --threads ${threadnum} \
            --seed 12345 \
            --pca approx allele-wts 10 \
            --out ${outPrefix}
    
    # Projection (related and unrelated samples)
    plink2 \
            --bfile ${plinkFile} \
    	    --threads ${threadnum} \
            --read-freq ${outPrefix}.acount \
    	    --score ${outPrefix}.eigenvec.allele 2 6 header-read no-mean-imputation variance-standardize \
            --score-col-nums 7-16 \
            --out ${outPrefix}_projected
    ```
この小規模なパネルでは、KING による選別後に MAF ≥ 0.05 の変異で主成分を求めます。下の古い出力例は異なるマーカー集合を使っています。スコア計算前に `.eigenvec.allele` のヘッダーを確認します（ここでは ID、数えるアレル、PC1～PC10 がそれぞれ第 2、6、7～16 列です）。射影では全員分のスコアを推定します。関連解析の対象は `plink_results.king.cutoff.in.id` で再度絞り込みます。
再実行時のために `run_pca.sh` では `--seed 12345` と 2 スレッドを指定しています。PLINK のバージョン、ログ、射影後の主成分を関連解析の結果と一緒に保存してください。ビルドにより値が多少異なることがあります。

!!! info "`--pca` と `--pca approx`"
    手順 3 の `approx` は、サンプル数が 5,000 を超える解析でのみ推奨されます。実習データは約 500 人ですが、実際にはより大きなデータを扱うことが多いため、コード例に含めています。

手順 3 で `allele-wts 10` を指定すると、アレルごとに 1 行の `.eigenvec.allele` ファイルが追加されます。上位 `10 PCs` はサンプルごとの重みではなく、アレルごとの重みとして出力されます。

得られる `plink_results.eigenvec.allele` とアレル数ファイル `plink_results.acount` を使って全サンプルに射影します。

射影の際は `score ${outPrefix}.eigenvec.allele 2 6` で `ID`（第 2 列）と `A1`（第 6 列）を指定し、`score-col-nums 7-16` で射影する上位 10 主成分を指定します。詳細は https://www.cog-genomics.org/plink/2.0/score#pca_project をご覧ください。

!!! warning "`.eigenvec.allele` ファイルの内容を確認してください"
    最近の plink2 では出力形式が少し変わりました。
    `A1` は第 6 列で、`score-col-nums` には `7-16` を指定します。
    ファイルに合わせてスクリプトの列番号を調整してください。

!!! example "アレルの重みとアレル数のファイル"
    ```txt title="plink_results.eigenvec.allele"
    #CHROM  ID      REF     ALT     PROVISIONAL_REF?        A1      PC1     PC2     PC3     PC4     PC5     PC6     PC7     PC8     PC9     PC10
    1       1:15774:G:A     G       A       Y       G       0.57834 -1.03002        0.744557        -0.161887       0.389223    -0.0514592      0.133195        -0.0336162      -0.846376       0.0542876
    1       1:15774:G:A     G       A       Y       A       -0.57834        1.03002 -0.744557       0.161887        -0.389223   0.0514592       -0.133195       0.0336162       0.846376        -0.0542876
    1       1:15777:A:G     A       G       Y       A       -0.585215       0.401872        -0.393071       -1.79583   0.89579  -0.700882       -0.103729       -0.694495       -0.007313       0.513223
    1       1:15777:A:G     A       G       Y       G       0.585215        -0.401872       0.393071        1.79583 -0.89579    0.700882        0.103729        0.694495        0.007313        -0.513223
    1       1:57292:C:T     C       T       Y       C       -0.123768       0.912046        -0.353606       -0.220148  -0.893017        -0.374505       -0.141002       -0.249335       0.625097        0.206104
    1       1:57292:C:T     C       T       Y       T       0.123768        -0.912046       0.353606        0.220148   0.893017 0.374505        0.141002        0.249335        -0.625097       -0.206104
    1       1:77874:G:A     G       A       Y       G       1.49202 -1.12567        1.19915 0.0755314       0.401134   -0.015842        0.0452086       0.273072        -0.00716098     0.237545
    1       1:77874:G:A     G       A       Y       A       -1.49202        1.12567 -1.19915        -0.0755314      -0.401134   0.015842        -0.0452086      -0.273072       0.00716098      -0.237545
    1       1:87360:C:T     C       T       Y       C       -0.191803       0.600666        -0.513208       -0.0765155 -0.656552        0.0930399       -0.0238774      -0.330449       -0.192037       -0.727729
    ```
    
    ```txt title="plink_results.acount"
    #CHROM  ID      REF     ALT     PROVISIONAL_REF?        ALT_CTS OBS_CT
    1       1:15774:G:A     G       A       Y       28      994
    1       1:15777:A:G     A       G       Y       73      994
    1       1:57292:C:T     C       T       Y       104     988
    1       1:77874:G:A     G       A       Y       19      994
    1       1:87360:C:T     C       T       Y       23      998
    1       1:125271:C:T    C       T       Y       967     996
    1       1:232449:G:A    G       A       Y       185     996
    1       1:533113:A:G    A       G       Y       129     992
    1       1:565697:A:G    A       G       Y       334     996
    ```

最終的に全サンプルの PCA 結果が得られます。

!!! example "全サンプルの PCA 結果"
    ```txt title="plink_results_projected.sscore"
    #FID    IID     ALLELE_CT       NAMED_ALLELE_DOSAGE_SUM PC1_AVG PC2_AVG PC3_AVG PC4_AVG PC5_AVG PC6_AVG PC7_AVG PC8_AVG     PC9_AVG PC10_AVG
    HG00403 HG00403 390256  390256  0.00290265      -0.0248649      0.0100408       0.00957591      0.00694349      -0.00222251 0.0082228       -0.00114937     0.00335249      0.00437471
    HG00404 HG00404 390696  390696  -0.000141221    -0.027965       0.025389        -0.00582538     -0.00274707     0.00658501  0.0113803       0.0077766       0.0159976       0.0178927
    HG00406 HG00406 388524  388524  0.00707397      -0.0315445      -0.00437011     -0.0012621      -0.0114932      -0.00539483 -0.00620153     0.00452379      -0.000870627    -0.00227979
    HG00407 HG00407 388808  388808  0.00683977      -0.025073       -0.00652723     0.00679729      -0.0116 -0.0102328 0.0139572        0.00618677      0.0138063       0.00825269
    HG00409 HG00409 391646  391646  0.000398695     -0.0290334      -0.0189352      -0.00135977     0.0290436       0.00942829  -0.0171194      -0.0129637      0.0253596       0.022907
    HG00410 HG00410 391600  391600  0.00277094      -0.0280021      -0.0209991      -0.00799085     0.0318038       -0.00284209 -0.031517       -0.0010026      0.0132541       0.0357565
    HG00419 HG00419 387118  387118  0.00684154      -0.0326244      0.00237159      0.0167284       -0.0119737      -0.0079637  -0.0144339      0.00712756      0.0114292       0.00404426
    HG00421 HG00421 387720  387720  0.00157095      -0.0338115      -0.00690541     0.0121058       0.00111378      0.00530794  -0.0017545      -0.00121793     0.00393407      0.00414204
    HG00422 HG00422 387466  387466  0.00439167      -0.0332386      0.000741526     0.0124843       -0.00362248     -0.00343393 -0.00735112     0.00944759      -0.0107516      0.00376537
    ```

---

## 出力と確認事項 {#outputs-and-checks}

`run_pca.sh` の実行後、少なくとも次のファイルが得られます。

- `hild.set` は高 LD 領域と HLA 領域の SNP です。プルーニング対象から除きます。
- `plink_results.prune.in` は LD プルーニング後の SNP リストです。
- `plink_results.king.cutoff.in.id` は PCA の計算に用いた血縁のない人のリストです。
- `plink_results.eigenvec`, `plink_results.eigenvec.allele`, `plink_results.acount`
- `plink_results_projected.sscore` は**全サンプル**への射影で得た主成分です（[06_Association_tests](06_Association_tests.md) で使用）。

初めて GWAS を行う方は[関連解析](06_Association_tests.md#sample-script)に進んでください。この実習では QC 済みパネルを直接使うので、フェージングとインピュテーションは任意です。

---

## 主成分の作図 {#plotting-the-pcs}
R や Python で主成分の散布図を描けます。

Python で作図する場合は次を参照してください。
[plot_PCA.ipynb](https://github.com/Cloufield/GWASTutorial/blob/main/05_PCA/plot_PCA.ipynb)

!!! example "1KG EAS の PC1 と PC2 の散布図"

    操作可能な図です。移動・拡大縮小ができ、カーソルを合わせるとサンプル ID を確認できます。[plot_PCA.ipynb](https://github.com/Cloufield/GWASTutorial/blob/main/05_PCA/plot_PCA.ipynb) と同じく、`plink_results_projected.sscore` の射影後の **`PC1_AVG`** と **`PC2_AVG`** に `01_Dataset/integrated_call_samples_v3.20130502.ALL.panel` を結合し、**EAS** のみを **`pop`** で色分けしています。`05_PCA` フォルダーで `python3 plot_pca_interactive.py` を実行して再作図できます。

    <iframe src="../assets/plots/05_pca/pc1_pc2_eas.html" width="100%" height="580" style="border:0;" title="PC1 と PC2（1KG EAS）"></iframe>

    利用できる変異のごく一部しか使っていないため、この図が示す東アジアの集団構造はおおまかなものです。
 
必要な環境

- python>3
- numpy,pandas,seaborn,matplotlib
- plotly（上の操作可能な図を再作成する場合）

---


## PCA-UMAP {#pca-umap}
（任意）

!!! info "UMAP とは"
    **UMAP（Uniform Manifold Approximation and Projection）**は、高次元データの局所構造と全体構造の両方の保持を目指す非線形の次元削減法です。線形射影を求める PCA と異なり、非線形な関係を捉えられるため複雑なデータ構造の可視化に便利です。

主成分に UMAP を適用し、より細かな局所構造を調べることもできます（PCA-UMAP）。

詳細は次をご覧ください。

- https://umap-learn.readthedocs.io/en/latest/index.html

!!! example "集団遺伝学での PCA と PCA-UMAP の例"
    Sakaue, S., Hirata, J., Kanai, M., Suzuki, K., Akiyama, M., Lai Too, C., ... & Okada, Y. (2020). Dimensionality reduction reveals fine-scale structure in the Japanese population with consequences for polygenic risk prediction. Nature communications, 11(1), 1-11.

---


## 重要用語 {#key-terms}

主成分分析（PCA）、主成分、遺伝的関係行列（GRM）、固有ベクトル、固有値、次元削減、集団の層別化、祖先集団、連鎖不平衡（LD）、LD プルーニング、高 LD 領域、HLA、KING の閾値、血縁関係、主成分への射影、アレルの重み、MAF、UMAP

## 参考文献 {#references}

- (**PCA**) Price, A., Patterson, N., Plenge, R. et al. Principal components analysis corrects for stratification in genome-wide association studies. Nat Genet 38, 904–909 (2006). https://doi.org/10.1038/ng1847 https://www.nature.com/articles/ng1847
- (**高 LD 領域を除く理由**) Price, A. L., Weale, M. E., Patterson, N., Myers, S. R., Need, A. C., Shianna, K. V., Ge, D., Rotter, J. I., Torres, E., Taylor, K. D., Goldstein, D. B., & Reich, D. (2008). Long-range LD can confound genome scans in admixed populations. American journal of human genetics, 83(1), 132–139. https://doi.org/10.1016/j.ajhg.2008.06.005 
- (**UMAP**) McInnes, L., Healy, J., & Melville, J. (2018). Umap: Uniform manifold approximation and projection for dimension reduction. arXiv preprint arXiv:1802.03426.
- (**集団遺伝学における UMAP**) Diaz-Papkovich, A., Anderson-Trocmé, L. & Gravel, S. A review of 集団遺伝学における UMAP. J Hum Genet 66, 85–91 (2021). https://doi.org/10.1038/s10038-020-00851-4 https://www.nature.com/articles/s10038-020-00851-4
- (**king-cutoff**) Manichaikul, A., Mychaleckyj, J. C., Rich, S. S., Daly, K., Sale, M., & Chen, W. M. (2010). Robust relationship inference in genome-wide association studies. Bioinformatics, 26(22), 2867-2873.

## 訂正 {#correction}

- **2026-12-21 · A06** 関連解析を KING リストの対象者に限定し、射影を別に説明しました。
- **2026-12-21 · A40** 祖先集団に基づく除外は研究デザインに応じて判断するようにしました。
- **2026-12-21 · B02** ソースとサイトの章間リンクを修正しました。
- **2026-12-21 · A39, A09** LD プルーニングと独立性を区別し、近似 PCA の乱数シードを記録しました。
- **2026-12-21 · B02** リポジトリでは章のディレクトリ、サイトでは各ページにリンクしました。
- **2026-12-21** Markdown のリスト表示を修正しました。
- **2026-12-21** サイトからリポジトリの補助スクリプトにリンクしました。
- **2026-12-21** PCA のパスを統一し、最初の関連解析に必要な手順を明記しました。
