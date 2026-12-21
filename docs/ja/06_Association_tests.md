---
module_id: 06_Association_tests
type: hands_on
title: PLINK による関連検定
prerequisites: [04_Data_QC, 05_PCA, 01_Dataset]
produces: [1kgeas.B1.glm.firth]
primary_script: run_association_test.sh
tools: [plink2]
concepts:
  - genome-wide association study
  - logistic regression
  - genomic control
---

# 関連検定 {#association-test}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../06_Association_tests/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## 概要 {#overview}

<img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/1e4ab229-6f5a-44a0-9850-81244944b969">

---


## 遺伝モデル {#genetic-models}

表現型と遺伝子型の関連を検定するには、遺伝モデルに応じて遺伝子型を分類します。

基本的な遺伝モデルは 3 種類です。

- 相加モデル（ADD）
- 顕性モデル（DOM）
- 潜性モデル（REC）

!!! info "3 つの遺伝モデル"
    参照アレルが A、代替アレルが G の二アレル SNP を考えます。
    
    遺伝子型は AA、AG、GG の 3 通りです。
    
    下表は線形回帰やロジスティック回帰による関連検定で、各モデルが遺伝子型をどのように符号化するかを示しています。
    
    |遺伝モデル|AA|AG|GG|
    |-|-|-|-|
    |相加モデル|0|1|2|
    |顕性モデル|0|1|1|
    |潜性モデル|0|0|1|

!!! info "分割表とノンパラメトリック検定"
    簡単な関連検定には 2×2 または 2×3 の分割表を使えます。顕性モデルと潜性モデルでは 2×2 表でカイ二乗検定、相加モデルでは 2×3 表で Cochran–Armitage 傾向検定を行います。ただし、これらの分割表に基づく検定では、性別や年齢などの共変量による偏りを調整できません。
    
    <img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/f2b0f941-9405-4ebe-8e89-aef608eb9bb1">

---


## 関連検定の基礎 {#association-testing-basics}

量的形質では、次のような線形回帰モデルで関連を検定できます。

$$ 
y = G\beta_G + X\beta_X + e
$$

- $G$ は遺伝子型行列です。
- $\beta_G$ は変異の効果量です。
- $X$ と $\beta_X$ はそれぞれ共変量とその効果です。
- $e$ は誤差項です。

!!! info "線形回帰の解釈"
    <img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/d5092f82-c5b5-4f08-873e-c2942955e634">


二値形質では $Y_i \mid G_i,X_i \sim \mathrm{Bernoulli}(p_i)$ とし、次のように表します。

$$
\log\frac{p_i}{1-p_i}=\alpha+G_i\beta_G+X_i^\top\beta_X.
$$

条件付き分散は $p_i(1-p_i)$ です。数えるアレルが 1 つ増えるごとに、条件付きオッズは $\exp(\beta_G)$ 倍になります。

!!! info "線形回帰とロジスティック回帰"
    <img width="900" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/1b902ad6-db06-44f7-9215-43b13a1a4fea">

---


## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **データ：遺伝子型（PLINK バイナリ）**（`sample_data.clean`）。[04_Data_QC](04_Data_QC.md) で作成します。
    - **データ：表現型**（`01_Dataset/1kgeas_binary.txt`）。`FID`、`IID` と形質の列 `B1` を使います。[01_Dataset](01_Dataset.md) を参照してください。
    - **データ：共変量**（`05_PCA/plink_results_projected.sscore`）。[05_PCA](05_PCA.md) で射影した主成分です。
    - **ソフトウェア：PLINK 2**（`plink2`）。`--glm` で関連を検定します。[04_Data_QC の準備](04_Data_QC.md#preparation)に従ってインストールします。

!!! example "表現型ファイルと共変量ファイル"

    シミュレーションした二値形質の表現型ファイルです。表現型名は B1 で、1 が対照、2 が症例を表します。
    
    ```txt title="1kgeas_binary.txt"
    FID IID B1
    HG00403 HG00403 1
    HG00404 HG00404 2
    HG00406 HG00406 1
    HG00407 HG00407 1
    HG00409 HG00409 2
    HG00410 HG00410 2
    HG00419 HG00419 1
    HG00421 HG00421 1
    HG00422 HG00422 1
    ```
    射影後のスコア（過去の出力の抜粋）です。PC1_AVG から PC5_AVG までを列名で選択します。
    
    ```txt title="plink_results_projected.sscore"
    #FID    IID     ALLELE_CT       NAMED_ALLELE_DOSAGE_SUM PC1_AVG PC2_AVG PC3_AVG PC4_AVG PC5_AVG PC6_AVG PC7_AVG PC8_AVG PC9_AVG  PC10_AVG
    HG00403 HG00403 390256  390256  0.00290265      -0.0248649      -0.0100407      0.00957595      0.00694056      0.00222996      0.00823028      0.00116497      -0.00334937     0.00434627
    HG00404 HG00404 390696  390696  -0.000141221    -0.027965       -0.025389       -0.00582553     -0.00274711     -0.00657958     0.0113769       -0.00778919     -0.0159685      0.0180678
    HG00406 HG00406 388524  388524  0.00707397      -0.0315445      0.00437013      -0.00126195     -0.0114938      0.00538932      -0.00619657     -0.00454686     0.000969112     -0.00217617
    HG00407 HG00407 388808  388808  0.00683977      -0.025073       0.00652723      0.00679731      -0.0116001      0.0102403       0.0139674       -0.00621948     -0.013797       0.00827744
    HG00409 HG00409 391646  391646  0.000398695     -0.0290334      0.0189352       -0.00135996     0.0290464       -0.00941851     -0.0171911      0.01293 -0.0252628      0.0230819
    HG00410 HG00410 391600  391600  0.00277094      -0.0280021      0.0209991       -0.00799089     0.0318043       0.00283456      -0.0315157      0.000978664     -0.0133768      0.0356721
    HG00419 HG00419 387118  387118  0.00684154      -0.0326244      -0.00237159     0.0167284       -0.0119684      0.00795149      -0.0144241      -0.00716183     -0.0115059      0.0038652
    HG00421 HG00421 387720  387720  0.00157095      -0.0338115      0.00690542      0.0121058       0.00111448      -0.00531714     -0.00175494     0.00118513      -0.00391494     0.00414682
    HG00422 HG00422 387466  387466  0.00439167      -0.0332386      -0.000741482    0.0124843       -0.00362885     0.00342491      -0.0073205      -0.00939123     0.010718        0.00360906
    ```

---

## スクリプト例 {#sample-script}

[PCA](05_PCA.md#sample-script) 後にリポジトリのルートからスクリプトを一括実行します。手動の場合は、先に `06_Association_tests` に移動します。

!!! example "全手順の一括実行"
    ```bash
    bash 06_Association_tests/run_association_test.sh
    ```

報告された `ERRCODE` の件数を確認してから、[可視化](Visualization.md#preparation)で `06_Association_tests/1kgeas.B1.glm.firth` を開いてください。

!!! example "06_Association_tests で手動実行する場合"
    ```bash
    REPO_ROOT="$(cd .. && pwd)"
    genotypeFile="${REPO_ROOT}/04_Data_QC/sample_data.clean"
    phenotypeFile="${REPO_ROOT}/01_Dataset/1kgeas_binary.txt"
    covariateFile="${REPO_ROOT}/05_PCA/plink_results_projected.sscore"
    covariateNames=PC1_AVG,PC2_AVG,PC3_AVG,PC4_AVG,PC5_AVG
    printf "Covariates: %s\n" "$covariateNames"
    colName="B1"
    threadnum=2

    # Step: glm_binary
    plink2 \
        --bfile "${genotypeFile}" \
        --pheno "${phenotypeFile}" \
        --pheno-name "${colName}" \
        --maf 0.01 \
        --covar "${covariateFile}" \
        --covar-name "${covariateNames}" \
        --keep "${REPO_ROOT}/05_PCA/plink_results.king.cutoff.in.id" \
        --glm hide-covar firth cols=+a1freq \
        --threads "${threadnum}" \
        --out 1kgeas

    # Count every outcome, including errors. Do not treat missing P as a null result.
    awk 'NR==1 {for(i=1;i<=NF;i++) if($i=="ERRCODE") k=i; if(!k) exit 1; next}
         {count[$k]++} END {for(e in count) print e, count[e]}' 1kgeas.B1.glm.firth
    ```

---

## PLINK による関連検定 {#association-tests-using-plink}

詳細は https://www.cog-genomics.org/plink/2.0/assoc をご覧ください。

1KG 東アジア集団の模擬二値形質について、相加モデルを仮定し、Firth 補正を用いたロジスティック回帰を行います。

!!! note "血縁のない人の選択"
    `--keep` で KING の閾値に基づくリストを再適用します。ログで残った ID と表現型ごとの人数を確認します。血縁係数の閾値は近親者を制限しますが、独立性を保証するものではありません。

!!! note "Firth 補正"
    ロジスティックモデルを当てはめる際に対数尤度に罰則項を加えると、推定の偏りを抑えられます。
    
    罰則付き対数尤度は次式です。
    
    $$
    L^*(\beta) = L(\beta) + \frac{1}{2} \log |I(\beta)|
    $$
    
    ここで $L(\beta)$ は通常の対数尤度関数、$I(\beta)$ は Fisher 情報行列です。
    
    参考文献　Firth, David. "Bias reduction of maximum likelihood estimates." Biometrika 80.1 (1993): 27-38.

!!! note "量的形質"
    量的形質では線形回帰を使い、Firth 補正は適用しないので `firth` を付ける必要はありません。


!!! warning "遺伝子座を解釈する前に推定の失敗を確認"
    以下の 2023 年のログ、出力例、図は保存済みの解析結果です。第 12 章のアーカイブでは 1,128,732 件中 220,793 件（19.56%）で推定が収束せず、模擬原因変異 `2:55620927:G:A` も含まれていました。検定結果の欠測を帰無仮説の根拠にはできません。`ERRCODE` と `OBS_CT` を集計し、度数の少ないセル、分離、共変量の尺度、数値精度を確認してから、十分な精度で当てはめた結果を比較してください。図や後続解析に使った検定を報告します。

    更新版では主成分を列名で選び、サンプルリストを再適用し、標準の Firth 法で推定します。PLINK のバージョンと出力ヘッダーを確認し、新規の解析結果として扱います。

    PLINK 2.0.0-b.1.4 M1 での再実行では 498 人の表現型が有効でした。検定した全 1,128,732 マーカーで ERRCODE は `.` となり、62 個がゲノムワイド有意水準を満たしました。模擬マーカー 5 個中、以前失敗した 2 番染色体の変異を含む 4 個を検定しました。`8:97094292:C:T` は頻度が 1% 未満でした。これらは変異の数で、独立した遺伝子座の数ではありません。バージョン、主成分、推定オプションが同時に変わったため、どれが違いの原因かは特定できません。

!!! example "過去のログ"
    ```txt title="1kgeas.log"
    PLINK v2.00a5.9LM AVX2 AMD (12 Dec 2023)       www.cog-genomics.org/plink/2.0/
    (C) 2005-2023 Shaun Purcell, Christopher Chang   GNU General Public License v3
    Logging to 1kgeas.log.
    Options in effect:
    --bfile ../04_Data_QC/sample_data.clean
    --covar ../05_PCA/plink_results_projected.sscore
    --covar-col-nums 6-10
    --glm hide-covar firth firth-residualize single-prec-cc
    --maf 0.01
    --out 1kgeas
    --pheno ../01_Dataset/1kgeas_binary.txt
    --pheno-name B1
    --threads 2

    Start time: Tue Dec 26 15:52:10 2023
    31934 MiB RAM detected, ~30479 available; reserving 15967 MiB for main
    workspace.
    Using up to 2 compute threads.
    500 samples (0 females, 0 males, 500 ambiguous; 500 founders) loaded from
    ../04_Data_QC/sample_data.clean.fam.
    1224104 variants loaded from ../04_Data_QC/sample_data.clean.bim.
    1 binary phenotype loaded (248 cases, 250 controls).
    5 covariates loaded from ../05_PCA/plink_results_projected.sscore.
    Calculating allele frequencies... done.
    95372 variants removed due to allele frequency threshold(s)
    (--maf/--max-maf/--mac/--max-mac).
    1128732 variants remaining after main filters.
    --glm Firth regression on phenotype 'B1': done.
    Results written to 1kgeas.B1.glm.firth .
    End time: Tue Dec 26 15:53:49 2023
    ```

出力の先頭を確認しましょう。

!!! example "関連検定の結果"
    ```txt title="1kgeas.B1.glm.firth"
        #CHROM  POS     ID      REF     ALT     PROVISIONAL_REF?        A1      OMITTED A1_FREQ TEST    OBS_CT  OR      LOG(OR)_SE  Z_STAT  P       ERRCODE
    1       15774   1:15774:G:A     G       A       Y       A       G       0.0282828       ADD     495     NA      NA NA       NA      FIRTH_CONVERGE_FAIL
    1       15777   1:15777:A:G     A       G       Y       G       A       0.0737374       ADD     495     NA      NA NA       NA      FIRTH_CONVERGE_FAIL
    1       57292   1:57292:C:T     C       T       Y       T       C       0.104675        ADD     492     NA      NA NA       NA      FIRTH_CONVERGE_FAIL
    1       77874   1:77874:G:A     G       A       Y       A       G       0.0191532       ADD     496     1.12228 0.46275     0.249299        0.80313 .
    1       87360   1:87360:C:T     C       T       Y       T       C       0.0231388       ADD     497     NA      NA NA       NA      FIRTH_CONVERGE_FAIL
    1       125271  1:125271:C:T    C       T       Y       C       T       0.0292339       ADD     496     1.53387 0.373358    1.1458  0.25188 .
    1       232449  1:232449:G:A    G       A       Y       A       G       0.185484        ADD     496     0.884097   0.168961 -0.729096       0.465943        .
    1       533113  1:533113:A:G    A       G       Y       G       A       0.129555        ADD     494     0.90593 0.196631    -0.50243        0.615365        .
    1       565697  1:565697:A:G    A       G       Y       G       A       0.334677        ADD     496     1.04653 0.15286     0.297509        0.766078        .
    ```

!!! info "要約統計量の情報を増やすためによく使うオプション"

    * --keep xxx/kiso2021/for_plink2/unrelated.sample.id	# 通常の線形回帰は血縁関係を考慮しないので、前の手順で近親者を除いたリストを推奨します。
    * --mach-r2-filter 0.7 2.0	# （MaCH）Rsq フィルターを通った変異だけを使います。pgen ファイルでは上限を 2 にします。
    * --glm **cols=+a1freq,+machr2** firth-fallback **omit-ref**	# `cols=` は出力列の指定です。ここでは A1 頻度と（MaCH）Rsq を追加します。`firth-fallback` はまず通常のロジスティック回帰を試すため、コモン変異などで高速化が期待できます。`omit-ref` で ALT を A1（効果アレル）に固定します。指定しない場合は通常マイナーアレルを検定するので、上の結果のように ALT と A1 が異なることがあります。
    * --covar-variance-standardize	# AGE**AGE など、数値が大きな共変量を標準化します。
    * --covar-name AGE SEX PC1-PC20	# 列番号の代わりに列名を直接指定します。



## ゲノミックコントロール {#genomic-control}

ゲノミックコントロール（GC）は、集団の層別化などによる交絡を補正する基本的な方法です。
  
検定統計量の膨らみを評価するためにゲノミックコントロール係数（λGC）を計算します。**観測されたカイ二乗統計量の中央値**を**自由度 1 のカイ二乗分布の中央値**（約 0.455）で割って求めます。

$$ 
\lambda_{GC} = {median(\chi^{2}_{observed}) \over median(\chi^{2}_1)} 
$$

この係数を使って観測されたカイ二乗統計量を補正できます。

$$ 
\chi^{2}_{corrected} = {\chi^{2}_{observed} \over \lambda_{GC}} 
$$

この方法では、大多数の変異には関連がなく、分布の端にある一部の突出した値を除けば、観測されたカイ二乗統計量の分布は期待分布と一致すると考えます。多遺伝子性が強い形質ではこの仮定が成り立たないことがあります。

参考文献　Devlin, B., & Roeder, K. (1999). Genomic control for association studies. Biometrics, 55(4), 997-1004.

## ゲノムワイド有意水準 {#genome-wide-significance-threshold}

GWAS では数百万の遺伝的変異と形質の関連を検定します。検定数が増えるほど、少なくとも 1 件の偽陽性を観測する確率が高くなり、多重検定の問題が生じます。

Bonferroni 法では、検定間に依存がある場合でも、名目有意水準を検定群内の検定数で割ってファミリーワイズエラー率を制御できます。

$$ 
\alpha_{adjusted} = \frac{\alpha}{n}
$$

$n$ はその検定群の検定数です。

!!! info "なぜ 5 × 10⁻⁸ なのか"

    GWAS で広く使われるゲノムワイド有意水準 **P < 5 × 10⁻⁸**（5e-8）の背景を見てみましょう。
    
    1. **Bonferroni 補正**。α = 0.05 を約 100 万回の独立な検定で割ります。
       $$
       \alpha_{adjusted} = \frac{0.05}{1,000,000} = 5 \times 10^{-8}
       $$
    
    2. **独立な検定**。現在の GWAS では数百万の変異を検定できますが、連鎖不平衡（LD）があるため、すべてが独立ではありません。ヒトゲノム中の実効的な独立変異数から、独立な検定は約 100 万回に相当すると推定されました。背景には、さまざまな集団の LD パターンを調べた HapMap3 参照パネルなどの解析があります。
    
    3. **歴史的な慣例**。この閾値は初期の GWAS で確立され、この分野の標準になりました。

!!! note "多重検定の補正方法"
    
    Bonferroni 補正は保守的で広く使われていますが、ほかにも方法があります。
    
    - **偽発見率（FDR）**。棄却した仮説に占める偽陽性の割合の期待値を制御します（Benjamini–Hochberg 法など）。
    - **置換法**。表現型を並べ替えて有意水準を経験的に求めます。
    - **実効検定数**。LD 構造を考慮し、独立な検定の数を推定します（LD 行列のスペクトル分解など）。
    
    GWAS でゲノムワイド有意と判断する際には、引き続き **P < 5 × 10⁻⁸** が標準的な目安です。

!!! warning "関連を示唆する水準"
    
    P 値が 1 × 10⁻⁵ と 5 × 10⁻⁸ の間にある変異を「関連を示唆する」と呼ぶことがあります。独立コホートで再現性を調べる価値がありますが、追加検証なしに関連が確定したとはいえません。

## 有意な遺伝子座 {#significant-loci}

[gwaslab による可視化](Visualization.md)をご覧ください。

過去の解析で推定に成功し、有意だったシグナルの例です（$P < 5 × 10^{-8}$）。選択したマーカーは、未検定の原因変異を反映している可能性もあります。
```
SNPID	CHR	POS	EA	NEA	EAF	SE	Z	P	OR	N	STATUS	REF	ALT
1:167562605:G:A	1	167562605	A	G	0.391481	0.159645	7.69462	1.419150e-14	3.415780	493	9999999	G	A
2:55513738:C:T	2	55513738	C	T	0.376008	0.153159	-7.96244	1.686760e-15	0.295373	496	9999999	C	T
7:134368632:T:G	7	134368632	G	T	0.138105	0.225526	6.89025	5.569440e-12	4.730010	496	9999999	T	G
20:42758834:T:C	20	42758834	T	C	0.227273	0.184323	-7.76902	7.909780e-15	0.238829	495	9999999	T	C
```

!!! warning
    この例は解析手順とデータ形式の説明用です。効果量が極端に大きい非現実的な条件で形質をシミュレーションしたため、結果自体に実質的な意味はありません。

!!! info "アレル頻度と効果量"
    <img width="700" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/d5133405-290c-4436-b61e-60f8a750f194">



## 可視化 {#visualization}

要約統計量の可視化には、マンハッタンプロット、QQ プロット、領域プロットを作成します。

設定とコードは [GWASLab による可視化](Visualization.md#preparation)をご覧ください。

![可視化の例](https://github.com/Cloufield/GWASTutorial/assets/40289485/40ad5aff-5ac5-4cd0-b9c2-077c0ce20e46)


### マンハッタンプロット {#manhattan-plot}

GWAS 要約統計量の代表的な可視化法がマンハッタンプロットです。各点が 1 変異の検定結果を表す散布図です。横軸には変異をゲノム座標順に並べ、縦軸には各変異の検定の −log10（P 値）を取ります。

!!! note
    ニューヨークのマンハッタンの高層ビル群に似ていることから、この名が付きました。

!!! info "本物のマンハッタンプロット"
    <img width="686" alt="image" src="https://user-images.githubusercontent.com/40289485/209780549-54a24fdd-485b-4875-8f40-d6812eb644fe.png">
    2020 年、新型コロナウイルス感染症の世界的流行の直前に撮った写真です。曇って霧のかかった日でした。鳥の列が有意水準の線、その線を越えてそびえる高層ビルが GWAS の有意なシグナルに見えませんか。名前の由来がよくわかると思います。

作図に必要な要約統計量の項目は次のとおりです。

- 染色体
- 塩基対位置
- P 値または −log10(P)

!!! tips "マンハッタンプロットの作成手順"
    
    1. 変異をゲノム座標順に並べます。
    2. 変異のゲノム座標を横軸に対応付けます。
    3. P 値を −log10(P) に変換します。
    4. 散布図を作成します。

### 分位点プロット（Q-Q プロット） {#quantile-quantile-plot}

Q-Q プロットは観測分布と期待分布を比較するために使います。点 (x, y) の y 座標は観測分布のある分位点、x 座標は期待分布の同じ確率に対応する分位点です。

Q-Q プロットで小さな P 値が予想以上に多くないかを調べます。大きなずれは集団の層別化や未知の血縁関係などを示唆します。

Q-Q プロットに必要な要約統計量の項目

- P 値または −log10(P)

!!! tips "Q-Q プロットの作成手順"
    
    要約統計量に `n` 個の変異があるとします。
    
    1. `n` 個の P 値を −log10(P) に変換します。
    2. −log10(P) を昇順に並べます。
    3. `(0,1)` の範囲に等間隔で `n` 個の数を取ります。
    4. `n` 個の数を −log10(P) に変換し、昇順に並べます。
    5. 並べ替えた観測値の −log10(P) を Y、同じく生成した期待値の −log10(P) を X として散布図を作ります。

!!! note 
    帰無仮説の下で連続な検定統計量から得られる P 値の期待分布は、0 から 1 までの一様分布です。

    $$P_{expected} \sim U(0,1)$$

### 領域プロット {#regional-plot}

マンハッタンプロットは全体像の把握に便利ですが、特定の遺伝子座を調べるには、より細かな図が必要です。ゲノムの狭い領域だけを拡大し、領域内のリード変異との LD（r²）に応じて各点を色分けしたものが領域プロットです。

LD 構造、独立なシグナル、遺伝子など、シグナルと遺伝子座の関係を理解するのに特に役立ちます。

2:55513738:C:T 周辺の領域プロットです。

[gwaslab による可視化](Visualization.md)をご覧ください。

![領域プロット](https://github.com/Cloufield/GWASTutorial/assets/40289485/2aacd0b4-4a4a-485b-97bd-8548679f19e0)


### GWAS-SSF {#gwas-ssf}

GWAS 要約統計量の共有形式を統一するために、2022 年に GWAS-SSF が提案されました。現在 GWAS Catalog の標準形式です。

GWAS-SSF は次の 2 ファイルからなります。

1. 各フィールドの定義が明確なタブ区切りデータファイル（次図）
2. 研究の内容を記述するメタデータファイル（サンプルの祖先集団、遺伝子型の測定法、md5sum など）

!!! example "GWAS-SSF データファイルの模式図"
    <img width="800" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/9c6526ec-0742-426a-83e5-8134e37078c2">

!!! quote "GWAS-SSF"
    Hayhurst, J., Buniello, A., Harris, L., Mosaku, A., Chang, C., Gignoux, C. R., ... & Barroso, I. (2022). A community driven GWAS summary statistics standard. bioRxiv, 2022-07.

詳細は次を参照してください。

- [https://github.com/EBISPOT/gwas-summary-statistics-standard](https://github.com/EBISPOT/gwas-summary-statistics-standard)
- [https://www.ebi.ac.uk/gwas/docs/summary-statistics-format](https://www.ebi.ac.uk/gwas/docs/summary-statistics-format)

## 重要用語 {#key-terms}

遺伝モデル、相加モデル、顕性モデル、潜性モデル、線形回帰、ロジスティック回帰、共変量、主成分、PLINK 2、Firth 補正、血縁のないサンプル、血縁係数、MAF、ゲノミックコントロール、λGC、ゲノムワイド有意水準、Bonferroni 補正、ファミリーワイズエラー率（FWER）、偽発見率（FDR）、多重検定、マンハッタンプロット、Q-Q プロット、領域プロット、GWAS 要約統計量、GWAS-SSF、連鎖不平衡（LD）、オッズ比、効果アレル

---

## 参考文献 {#references}

- (**PLINK / PLINK 2**) Chang, C. C., Chow, C. C., Tellier, L. C., Vattikuti, S., Purcell, S. M., & Lee, J. J. (2015). Second-generation PLINK: rising to the challenge of larger and richer datasets. *GigaScience*, 4, s13742-015-0047-8. https://doi.org/10.1186/s13742-015-0047-8 — software and association testing options: https://www.cog-genomics.org/plink/2.0/
- (**Cochran–Armitage trend test**) Armitage, P. (1955). Tests for linear trends in proportions and frequencies. *Biometrics*, 11(3), 375–386. https://doi.org/10.2307/3001775
- (**Firth logistic regression**) Firth, D. (1993). Bias reduction of maximum likelihood estimates. *Biometrika*, 80(1), 27–38. https://doi.org/10.1093/biomet/80.1.27
- (**Genomic control**) Devlin, B., & Roeder, K. (1999). Genomic control for association studies. *Biometrics*, 55(4), 997–1004. https://doi.org/10.1111/j.0006-341X.1999.00997.x
- (**Multiple testing burden / effective number of tests**) Pe'er, I., Yelensky, R., Altshuler, D., & Daly, M. J. (2008). Estimation of the multiple testing burden for genomewide association studies of nearly all common variants. *Genetic Epidemiology*, 32(4), 381–385. https://doi.org/10.1002/gepi.20303
- (**False discovery rate**) Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B (Methodological)*, 57(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
- (**GWAS-SSF**) Hayhurst, J. D., Buniello, A., Harris, L. W., Mosaku, A., Chang, C., Gignoux, C. R., … Barroso, I. (2022). A community driven GWAS summary statistics standard. *bioRxiv*. https://doi.org/10.1101/2022.07.15.500230 — specification: https://github.com/EBISPOT/gwas-summary-statistics-standard

## 訂正 {#correction}

- **2026-12-21 · A06** 関連解析を KING リストの対象者に限定し、射影を別に説明しました。
- **2026-12-21 · A07** ベルヌーイ標本抽出と条件付き対数オッズを明記しました。
- **2026-12-21 · A08** ヘッダーの名前で PC1～PC5 を選ぶようにしました。
- **2026-12-21 · A09** 推定の失敗を集計し、保存済みの結果と新規解析を区別しました。
- **2026-12-21 · B02** ソースとサイトの章間リンクを修正しました。
- **2026-12-21 · B02** リポジトリでは章のディレクトリ、サイトでは各ページにリンクしました。
- **2026-12-21** 実行スクリプトをリポジトリのルートから使い、出力から作図手順にリンクしました。
