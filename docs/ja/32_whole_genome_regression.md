

# REGENIE による全ゲノム回帰 {#whole-genome-regression-regenie}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../32_whole_genome_regression/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## 基本概念 {#concepts}

---


### 概要 {#overview}

!!! quote "REGENIE の概要"
    REGENIE は、大規模 GWAS で全ゲノム回帰モデルを効率よく計算する C++ プログラムです。量的形質と二値形質に対応し、症例対照比に偏りのある二値形質も扱えます。複数の表現型を効率よく処理し、集団構造と血縁関係を考慮して、遺伝子や領域を単位とするさまざまな検定も行えます。手順 1 で全ゲノム回帰により多遺伝子効果を捉え、手順 2 でその予測値を使って多遺伝子背景を調整しながら、変異ごとの関連を検定します。
    
    参考資料　https://rgcgithub.github.io/regenie/overview/

---


### 全ゲノムモデル {#whole-genome-model}

REGENIE は全ゲノム回帰でゲノム全体の多遺伝子効果をモデル化します。**手順 1** の流れを見てみましょう。

1. **ゲノムをブロックに分割**。SNP をブロックに分けます。`--bsize` で 1 ブロック当たりの SNP 数を指定します（例 1,000）。

!!! example "ゲノム分割の例"
    22 本の常染色体に 50 万 SNP があるとします。`--bsize 1000` と指定した場合を考えます。

    - ブロック 1 は SNP 1～1,000
    - ブロック 2 は SNP 1,001～2,000
    - ブロック 3 は SNP 2,001～3,000
    - 同様に分割し、計 500 ブロックになります。
    
    レベル 0 の回帰では、各ブロックを独立に処理します。

2. **レベル 0 の回帰**。各ブロックで縮小パラメータを変えてリッジ回帰を繰り返し、ブロック単位の予測変数を作ります。各ゲノム領域の局所的な多遺伝子効果を捉えるためです。

!!! example "レベル 0 の回帰の例"
    ブロック 1（SNP 1～1,000）を例にします。

    - 縮小パラメータ $\lambda_1$ でリッジ回帰 $y = X_1\beta_1 + X_2\beta_2 + ... + X_{1000}\beta_{1000} + \epsilon$ を当てはめます。
    - 異なる縮小パラメータ $\lambda_2$ で再度当てはめます。
    - 複数の $\lambda$ の値（例えば 5～10 通り）で繰り返します。
    - 各組み合わせでサンプルごとにブロック単位の予測値 $P_{1,\lambda}$ が得られます。
    
    1 ブロックから縮小パラメータの数だけ予測変数ができます。

3. **レベル 1 の回帰**。ブロック単位の予測変数を、量的形質ではリッジ回帰、二値形質ではロジスティックリッジ回帰で統合します。交差検証で最適な縮小パラメータを選び、全ゲノムの多遺伝子予測値を得ます。

!!! example "レベル 1 の回帰の例"
    レベル 0 で各ブロックから以下の予測変数が得られます。

    - ブロック 1 から $P_{1,\lambda_1}, P_{1,\lambda_2}, ..., P_{1,\lambda_k}$
    - ブロック 2 から $P_{2,\lambda_1}, P_{2,\lambda_2}, ..., P_{2,\lambda_k}$
    - 以下、全 500 ブロックの予測変数が続きます。
    
    レベル 1 ではこれらを組み合わせます。

    - 量的形質の場合は $y = \alpha_1 P_{1,\lambda_1} + \alpha_2 P_{1,\lambda_2} + ... + \alpha_n P_{500,\lambda_k} + \epsilon$ です。
    - 交差検証で最適な組み合わせと縮小の強さを選びます。
    - 各サンプルの最終的な全ゲノム多遺伝子スコアが得られます。

4. **LOCO（Leave-One-Chromosome-Out）予測**。染色体ごとに、他のすべての染色体を使って予測します。手順 2 の変異の検定における過適合を防ぐためです。

!!! example "LOCO 予測の例"
    手順 2 で 1 番染色体上の変異を検定する場合

    - 2、3、4、…、22 番染色体から作成した予測値を使います。
    - 多遺伝子スコアの作成から 1 番染色体の全変異を除きます。
    
    2 番染色体上の変異を検定する場合

    - 1、3、4、…、22 番染色体から作成した予測値を使います。
    - 2 番染色体の全変異を除きます。
    
    こうすれば検定対象の変異がある染色体が多遺伝子効果の調整に含まれず、過適合や検定統計量の膨張を抑えられます。

!!! info "全ゲノム回帰を使う理由"
    従来の GWAS は変異ごとに検定するので、集団構造や未知の血縁関係への対処が不十分な場合に偽陽性が生じ得ます。REGENIE はまず**多遺伝子背景の効果**を捉える全ゲノムモデルを当てはめることで、これらの要因を調整し、関連検定の精度向上を図ります。

---


### 線形混合モデルと全ゲノム回帰の比較 {#comparison-linear-mixed-models-vs-whole-genome-regression}

線形混合モデル（LMM）と全ゲノム回帰（WGR）は、どちらも GWAS で多遺伝子背景の効果を考慮する方法ですが、モデル化の仕方が異なります。

!!! info "理論的な関係"
    REGENIE の全ゲノム回帰は、無限小モデルに基づく LMM と密接に関係します。LMM では多遺伝子効果を積分消去すると、遺伝的関係行列（GRM）$K$ が共分散行列の分散成分を通じてモデルに現れます。REGENIE はリッジ回帰（L2 罰則付き線形回帰）で多遺伝子効果を**直接推定**します。GRM の計算を省き、推定した効果を変異の検定時に集団構造の調整に利用します。

| 観点 | 線形混合モデル（LMM） | 全ゲノム回帰（WGR） |
|--------|---------------------------|------------------------------|
| **モデルの定式化** | 標準化した $M$ 個のマーカーに対し $y=X\alpha+Wu+e$、$u\sim N(0,I_M\sigma_g^2/M)$、$A=WW^\top/M$ とします。誤差が独立なら $\mathrm{Var}(y)=A\sigma_g^2+I_n\sigma_e^2$ です。 | リッジモデルの $X\alpha$ は固定共変量の寄与、$Wb$ は罰則を課したマーカーによる予測値です。 |
| **GRM** | 共分散を明示的に、または行列積で表せます。 | リッジ回帰の予測では密な GRM を保存せずに済みます。 |
| **血縁関係の扱い** | GRM で遺伝的な近さを明示的にモデル化します。 | 多遺伝子予測を通じて暗黙に考慮します。 |
    
    参考資料　https://rgcgithub.github.io/regenie/faq/

---


### 回帰のスタッキング {#stacked-regressions}

REGENIE の手順 1 で用いる 2 層の回帰（レベル 0 とレベル 1）をスタッキングと呼びます。

- **レベル 0**。各ゲノムブロックで縮小パラメータの異なる複数のリッジ回帰を当てはめ、ブロック単位の予測変数を作ります。

- **レベル 1**。これらを別のリッジ回帰で統合し、全ゲノムの最終予測値を得ます。

!!! example "スタッキングの流れ"
    **第 1 段階　レベル 0（各ブロック内）**
    ```
    Block 1 (1000 SNPs) → Ridge regression (λ=0.1) → Predictor P₁₀.₁
                        → Ridge regression (λ=0.5) → Predictor P₁₀.₅
                        → Ridge regression (λ=1.0) → Predictor P₁₁.₀
                        → ... (5-10 predictors per block)
    
    Block 2 (1000 SNPs) → Similar process → Predictors P₂₀.₁, P₂₀.₅, P₂₁.₀, ...
    
    ... (repeat for all blocks)
    ```
    
    **第 2 段階　レベル 1（全ブロックの予測変数を統合）**
    ```
    All predictors from Level 0 → Ridge regression → Final polygenic score
    
    For sample i: Score_i = α₁P₁₀.₁ + α₂P₁₀.₅ + ... + αₙP₅₀₀₁.₀
    ```
    
    この 2 段階の回帰が効率的な理由は次のとおりです。

    - レベル 0 では各ブロックを独立に処理でき、並列化が可能です。
    - レベル 1 では 50 万 SNP を直接使わず、約 500～5,000 個の予測変数（ブロック数 × 縮小パラメータ数）を統合するだけです。

スタッキングにより REGENIE では次のことができます。

- 局所的（ブロック内）と全体的（ブロック間）な多遺伝子効果の両方を捉えます。
- 高次元の全ゲノムデータを効率的に扱えます。
- 全変異を同時に含めた単一のモデルと比べて計算負荷を抑えられます。

!!! note "メモリ効率"
    手順 1 の `--lowmem` はレベル 0 の予測値をディスクに書き出します。大規模データでもメモリ使用量を抑えて処理できます。

---


### Firth 補正 {#firth-correction}

二値形質で、特に症例対照比が偏っている場合や希少変異を検定する場合、通常のロジスティック回帰では効果の推定に偏りが生じたり検定統計量が膨らんだりすることがあります。**Firth 補正**はこの問題に対処する罰則付き尤度法です。

REGENIE の手順 2 では `--firth` で Firth 補正を利用できます。

- **`--firth`** で P 値が閾値未満の変異に Firth ロジスティック回帰を適用します。
- **`--approx`** で近似 Firth 補正を使い、計算を高速化します。
- **`--pThresh`** で補正を行う P 値の閾値（例 0.01）を指定します。

!!! info "Firth 補正を使う場面"
    特に次のような場合に重要です。

    - 症例対照比が 1:10 など極端に偏った二値形質
    - 通常のロジスティック回帰が失敗し得る希少変異（MAF < 0.01）
    - 最尤推定値に偏りが生じやすい小標本
    
    尤度に罰則を加えて推定値の発散を防ぎ、P 値の信頼性を高めます。

---


## 実習 {#tutorial}

---


### インストール {#installation}

[こちら](https://rgcgithub.github.io/regenie/install/)を参照してください。

---


### 手順 1 {#step1}

手順 1 では多遺伝子背景の効果を捉える全ゲノム回帰モデルを当てはめます。

- 計算量を減らすため、一部の変異（通常は LD プルーニング後の変異）を使います。
- 染色体ごとに LOCO 予測を行います。
- 手順 2 で多遺伝子効果の調整に使う予測ファイルを生成します。

!!! example "手順 1 のコード例"
    ```
    plinkFile=../04_Data_QC/sample_data.clean
    phenoFile=../01_Dataset/1kgeas_binary_regenie.txt
    covarFile=./regenie_covariates.txt
    sed '1s/^#FID/FID/' ../05_PCA/plink_results_projected.sscore > "$covarFile"
    covarList="PC1_AVG,PC2_AVG,PC3_AVG,PC4_AVG,PC5_AVG,PC6_AVG,PC7_AVG,PC8_AVG,PC9_AVG,PC10_AVG"
    extract=../05_PCA/plink_results.prune.in

    mkdir -p tmpdir

    regenie \
      --step 1 \
      --bed ${plinkFile} \
      --extract ${extract} \
      --phenoFile ${phenoFile} \
      --covarFile ${covarFile} \
      --covarColList ${covarList} \
      --bt \
      --bsize 1000 \
      --lowmem \
      --lowmem-prefix tmpdir/regenie_tmp_preds \
      --out 1kg_eas_step1_BT
    ```

---



### 手順 2 {#step2}

手順 2 では手順 1 の予測値で多遺伝子背景を調整し、変異ごとに関連を検定します。

- ゲノム全体の各変異と表現型の関連を検定します。
- LOCO 予測で過適合を抑えます。例えば X 番目の染色体の検定時にはその染色体を予測から除きます。
- 二値形質では希少変異や症例対照比の不均衡に対して Firth 補正を適用できます。

!!! info "手順 2 の主なパラメータ"

    - `--pred` は手順 1 で作成した予測ファイルのリスト（例 `*_pred.list`）を指定します。
    - `--firth --approx --pThresh 0.01` は P < 0.01 の変異に Firth 補正を適用します。
    - `--bsize 400` は処理ブロックの大きさです。手順 1 と異なっても構いません。
    - この BED の場合、BIM の A2 は各 ID の参照アレルと一致するので `--ref-first` は付けません。元のパネルでは 2 か所（`8:20484552:T:C`、`14:41619208:A:G`）で A1 が欠測しています。手順 2 のスクリプトはアレル欠測行を除外し、ID を `step2_missing_alleles.txt` に記録します。入力 BIM は変更しません。他のデータではこの規則を使う前に参照アレルを該当ビルドの FASTA と照合してください。

!!! example "手順 2 のコード例"
    ```
    plinkFile=../01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing
    phenoFile=../01_Dataset/1kgeas_binary_regenie.txt
    covarFile=./regenie_covariates.txt
    sed '1s/^#FID/FID/' ../05_PCA/plink_results_projected.sscore > "$covarFile"
    covarList="PC1_AVG,PC2_AVG,PC3_AVG,PC4_AVG,PC5_AVG,PC6_AVG,PC7_AVG,PC8_AVG,PC9_AVG,PC10_AVG"
    awk '$5 == "." || $6 == "." || $5 == "0" || $6 == "0" {print $2}' \
      "${plinkFile}.bim" > step2_missing_alleles.txt
    exclude=()
    if [[ -s step2_missing_alleles.txt ]]; then
      exclude=(--exclude step2_missing_alleles.txt)
    fi

    regenie \
      "${exclude[@]}" \
      --step 2 \
      --bed ${plinkFile} \
      --phenoFile ${phenoFile} \
      --covarFile ${covarFile} \
      --covarColList ${covarList} \
      --bt \
      --bsize 400 \
      --firth --approx --pThresh 0.01 \
      --pred 1kg_eas_step1_BT_pred.list \
      --out 1kg_eas_step2_BT
    ```


手順 2 の実行後、関連検定結果を含む要約統計量ファイル（通常は拡張子 `.regenie`）が得られます。標準的な GWAS 可視化ツールで作図できます。

!!! info "REGENIE の出力形式"
    手順 2 の主な出力列は以下のとおりです。
    
    - `CHROM` は染色体です。
    - `GENPOS` はゲノム上の位置です。
    - `ID` は変異 ID です。
    - `ALLELE0` は参照アレルです。
    - `ALLELE1` は検定対象アレルです。効果の符号を解釈する前に BIM と参照 FASTA を照合します。
    - `A1FREQ` は効果アレル頻度です。
    - `N` はサンプル数です。
    - `TEST` は検定の種類です（相加モデルでは ADD など）。
    - `BETA` は効果量の推定値です。
    - `SE` は標準誤差です。
    - `CHISQ` はカイ二乗検定統計量です。
    - `LOG10P` は −log10（P 値）です。
    - 必要なら $10^{-\mathrm{LOG10P}}$ で P 値に戻します。極端な値は対数のまま扱います。ノートブックのリード変異の選択基準は $5×10^{-8}$ です。Firth 補正を行う閾値 0.01 はモデルの当てはめを制御します。
    - Firth 補正を使うと列が追加される場合があります（`EXTRA` など）。

---


## その他の応用 {#other-applications}

REGENIE では単一変異の関連検定のほかに、次の解析ができます。

---


### 遺伝子単位・領域単位の検定 {#gene-based-and-region-based-tests}

遺伝子やゲノム領域内の複数の変異の情報を統合して関連を検定します。個々の効果は弱くても、全体で疾患リスクに寄与する希少変異の関連検出に特に有用です。

**利用できる検定**

- **バーデン検定**。変異を単一のスコアにまとめます（希少アレル数など）。
- **SKAT/SKATO**。Sequence Kernel Association Test（SKAT）と、バーデン検定と分散成分検定を組み合わせた最適化版（SKATO）です。
- **ACATV/ACATO**。変異に対する Aggregated Cauchy Association Test（ACATV）と最適化版（ACATO）です。
- **SBAT**。Step-up Burden Association Test です。

!!! info "遺伝子単位の検定の流れ"
    REGENIE で遺伝子単位の検定を行うには以下が必要です。

    1. 遺伝子の範囲と変異のアノテーションを定義するファイル
    2. どの変異を含めるかを指定するマスクの定義（機能アノテーション、MAF 閾値など）
    3. `--anno-file`、`--set-list` と検定ごとのオプション（`--burden`、`--skat`、`--acat` など）を指定した手順 2 の実行
    
    参考資料　https://rgcgithub.github.io/regenie/options/#gene-based-testing

---


### 相互作用の検定 {#interaction-testing}

REGENIE は遺伝子・環境（G×E）と遺伝子間（G×G）の相互作用検定に対応し、状況に依存する遺伝効果を調べられます。

- **G×E 相互作用**。曝露（BMI、喫煙状況など）によって遺伝効果が変わるかを検定します。
- **G×G 相互作用**。変異ペアのエピスタシスを検定します。

!!! example "G×E 相互作用の例"
    ```bash
    regenie \
      --step 2 \
      --bed ${plinkFile} \
      --phenoFile ${phenoFile} \
      --covarFile ${covarFile} \
      --interaction BMI \
      --pred step1_pred.list \
      --out gxe_results
    ```
    
    BMI カテゴリーによって遺伝効果が異なるかを検定します。

---


### 条件付き解析 {#conditional-analyses}

REGENIE v3.0 以降は共変量に含める変異を指定して条件付き解析を行えます。例えば次の用途があります。

- ある座位の独立なシグナルの同定
- 既知の関連を条件としたファインマッピング
- 主要な関連を考慮した後の二次シグナルの検定

!!! info "条件付き解析"
    `--condition-list` で条件とする変異を指定します。REGENIE は自動的にこれらを検定対象から除き、関連モデルの共変量に含めます。
    
    参考資料　https://rgcgithub.github.io/regenie/options/#conditional-analyses

---


### 生存時間・イベント発生までの時間の解析 {#survivaltime-to-event-analyses}

REGENIE v4.0 以降は、イベント発生までの時間を Cox 比例ハザードモデルで解析できます。以下のような形質に役立ちます。

- 発症までの時間
- 治療反応が得られるまでの時間
- その他のイベント発生までの時間

!!! example "生存時間解析の例"
    ```bash
    # Use matching time and event columns in both steps.
    regenie --step 1 --bed "$plinkFile" --phenoFile survival.txt \
      --t2e --phenoColList Time --eventColList Event \
      --covarFile "$covarFile" --bsize 1000 --out survival_step1
    regenie --step 2 --bed "$plinkFile" --phenoFile survival.txt \
      --t2e --phenoColList Time --eventColList Event \
      --covarFile "$covarFile" --bsize 400 \
      --pred survival_step1_pred.list --out survival_results
    ```
    
    表現型ファイルにはイベント発生までの時間とイベント指標（0 は発生なし、1 は発生、NA は欠測）の列が必要です。


REGENIE の全機能とオプションの詳細は次を参照してください。 https://rgcgithub.github.io/regenie/options/

---


## 重要用語 {#key-terms}

REGENIE、全ゲノム回帰、多遺伝子背景、リッジ回帰、回帰のスタッキング、LOCO、線形混合モデル（LMM）、遺伝的関係行列（GRM）、無限小モデル、Firth 補正、単一変異の関連検定、遺伝子単位の検定、バーデン検定、SKAT、SKAT-O、ACAT、G×E 相互作用、条件付き解析、Cox 比例ハザードモデル

---


## 参考文献 {#references}
- Mbatchou, J., Barnard, L., Backman, J., Marcketta, A., Kosmicki, J. A., Ziyatdinov, A., ... & Marchini, J. (2021). Computationally efficient whole-genome regression for quantitative and binary traits. Nature genetics, 53(7), 1097-1103.

## 訂正 {#correction}

- **2026-12-21 · A29** BIM の A2 を参照アレルとし、共変量のコピーを分離しました。
- **2026-12-21 · A30** マーカー数で分散を調整し、固定効果を分けました。
- **2026-12-21 · A52** REGENIE 固有の出力項目と生存時間解析の 2 手順を説明しました。
- **2026-12-21 · A68** 手順 2 の出力とゲノムワイド有意水準を、推定法切り替えの閾値と区別しました。
- **2026-12-21 · A29** 元のパネルの A1 が欠測した 2 か所を記載しました。
- **2026-12-21** Markdown のリスト表示を修正しました。
