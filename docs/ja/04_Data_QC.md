---
module_id: 04_Data_QC
type: hands_on
title: 遺伝子型データの品質管理
prerequisites: [01_Dataset, 03_Data_formats]
produces: [sample_data.clean]
primary_script: run_QC.sh
tools: [plink, plink2]
concepts:
  - quality control
  - minor allele frequency
  - Hardy-Weinberg equilibrium
  - linkage disequilibrium
---

# PLINK の基礎 {#plink-basics}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../04_Data_QC/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


この章では、複雑形質のゲノム研究で広く使われる PLINK を用いて、遺伝子型データの品質管理（QC）の基礎を学びます。[PLINK 1.9](https://www.cog-genomics.org/plink/1.9/credits) と [PLINK 2](https://www.cog-genomics.org/plink/2.0/credits) の開発者の皆様に感謝します。

---


**このページの目次**

[TOC]

---


## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **ソフトウェア：PLINK 1.9**（`plink`）と **PLINK 2**（`plink2`）。インストールして `PATH` に追加してください（[インストール方法](#plink-192-installation)）。
    - **データ：実習用の遺伝子型（PLINK バイナリ）**。約 100 万変異、東アジア集団 504 人。`download_sampledata.sh` を使って [01_Dataset](01_Dataset.md) から取得します（[データのダウンロード](#download-genotype-data)）。

---


### PLINK 1.9 と 2 のインストール {#plink-192-installation}

[gwas-core](80_miniconda.md#first-gwas) で `plink` と `plink2` が使える場合は、手動インストールを省略して[サンプルの準備](#download-genotype-data)に進みます。それ以外の場合は以下の手順に従います。

まず、必要なツールを保存するディレクトリを作ります。


!!! example "ディレクトリの作成"
    ```bash
    cd ~
    mkdir tools
    cd tools
    mkdir bin
    mkdir plink
    mkdir plink2
    ```
    <img width="937" alt="image" src="https://user-images.githubusercontent.com/40289485/160745597-c6f4204a-d786-4af1-9041-f1531cbbe584.png">
    
各ツールを対応するディレクトリにダウンロードします。

`bin` には各ツールの実行ファイルへのシンボリックリンクをまとめて置きます。

このように整理すると、環境変数 PATH に追加するのは `bin` だけで済み、パスとツールの管理が楽になります。

---

### PLINK 1.9 と PLINK 2 のダウンロードと展開 {#download-plink19-and-plink2-and-then-unzip}
次に PLINK のウェブサイトからソフトウェアを取得します。PLINK 1.9 と PLINK 2 の両方を使います。

次のページから対応するディレクトリにダウンロードします。

- PLINK 1.9 [https://www.cog-genomics.org/plink/](https://www.cog-genomics.org/plink/)
- PLINK 2 [https://www.cog-genomics.org/plink/2.0/](https://www.cog-genomics.org/plink/2.0/)

!!! info
    Mac や Windows をお使いの方は各 OS 用のバージョンを選んでください。実習では Linux と Linux 版 PLINK を使います。

適切なバージョンを選び、右クリックしてリンクのアドレスをコピーします。

!!! example "PLINK 2 のダウンロード（Linux AVX2 AMD）"
    ```bash
    cd ~/tools/plink2
    wget https://s3.amazonaws.com/plink2-assets/alpha5/plink2_linux_amd_avx2_20231212.zip
    unzip plink2_linux_amd_avx2_20231212.zip
    ```
PLINK 1.9 でも同様に操作します。

!!! example "PLINK 1.9 のダウンロード（Linux 64 ビット）"
    ```bash
    cd ~/tools/plink
    wget https://s3.amazonaws.com/plink1-assets/plink_linux_x86_64_20231211.zip
    unzip plink_linux_x86_64_20231211.zip
    ```

!!! tip "PLINK 1.9 と PLINK 2 の主な違い"
    
    **性能とファイル形式**

    - PLINK 2 は特に大規模データで高速に動作し、メモリ消費も少なくなります。
    - PLINK 2 は従来の `.bed/.bim/.fam` に加え、新しい形式（`.pgen`、`.pvar`、`.psam`）に対応しています。
    - PLINK 2 は多アレル変異を直接扱えます。
    
    **アレルの考え方**

    - PLINK 1.9 では、通常データ内の頻度に基づいて**マイナーアレルとメジャーアレル**（A1、A2）を区別します。
    - PLINK 2 では、参照ゲノムに基づいて**参照アレルと代替アレル**（REF、ALT）を区別します。
    - PLINK 1.9 の MAF の範囲は [0, 0.5]、PLINK 2 の ALT 頻度の範囲は [0, 1] です。
    
    **コマンドの構文**

    - 基本コマンドはほぼ共通ですが、PLINK 2 では一部の構文が変わりました。
    - PLINK 2 では従来のバイナリ形式に PLINK 1.9 と同じ `--bfile` を、pgen 形式に `--pfile` を使います。
    
    **機能**

    - PLINK 2 は集団構造の影響を受けにくい KING-robust による血縁係数の推定に対応しています。
    - 高度な機能の一部はバージョンで異なります。
    - 標準的な QC では現在も PLINK 1.9 が広く使われ、資料も豊富です。
    
    **使い分け**

    - 既存の解析手順との互換性や資料の充実度を重視する場合は PLINK 1.9 が便利です。
    - 大規模データの高速処理や多アレル変異の解析には PLINK 2 が適しています。

---

### シンボリックリンクの作成 {#create-symbolic-links}

展開後、PLINK の実行ファイルにシンボリックリンクを作り、`~/tools/bin/` に移動します。

!!! example "シンボリックリンクの作成"
    ```bash
    cd ~
    ln -s ~/tools/plink2/plink2 ~/tools/bin/plink2
    ln -s ~/tools/plink/plink ~/tools/bin/plink
    ```

---

### 環境変数 PATH への追加 {#add-paths-to-the-environment-path}

次に `~/tools/bin/` を PATH に加えます。

!!! example
    
    ```bash
    export PATH=$PATH:~/tools/bin/
    ```
    このコマンドで現在のシェルにパスが追加されます。
    
    端末を再起動すると設定が消えるため、次のコマンドで Bash の設定ファイルにも追加しておきます。
    
    ```
    echo "export PATH=$PATH:~/tools/bin/" >> ~/.bashrc
    ```
    
    `.bashrc` の末尾に 1 行加わり、新しい Bash シェルを開くたびに実行されます。

これで準備ができました。PLINK が正しくインストールされたか確認しましょう。

!!! example "PLINK のインストールの確認"

    ```bash
    plink
    PLINK v1.90b7.2 64-bit (11 Dec 2023)           www.cog-genomics.org/plink/1.9/
    (C) 2005-2023 Shaun Purcell, Christopher Chang   GNU General Public License v3

    plink <input flag(s)...> [command flag(s)...] [other flag(s)...]
    plink --help [flag name(s)...]

    Commands include --make-bed, --recode, --flip-scan, --merge-list,
    --write-snplist, --list-duplicate-vars, --freqx, --missing, --test-mishap,
    --hardy, --mendel, --ibc, --impute-sex, --indep-pairphase, --r2, --show-tags,
    --blocks, --distance, --genome, --homozyg, --make-rel, --make-grm-gz,
    --rel-cutoff, --cluster, --pca, --neighbour, --ibs-test, --regress-distance,
    --model, --bd, --gxe, --logistic, --dosage, --lasso, --test-missing,
    --make-perm-pheno, --tdt, --qfam, --annotate, --clump, --gene-report,
    --meta-analysis, --epistasis, --fast-epistasis, and --score.

    "plink --help | more" describes all functions (warning: long).
    ```
    
    ```bash
    plink2
    PLINK v2.00a5.9LM AVX2 AMD (12 Dec 2023)       www.cog-genomics.org/plink/2.0/
    (C) 2005-2023 Shaun Purcell, Christopher Chang   GNU General Public License v3

    plink2 <input flag(s)...> [command flag(s)...] [other flag(s)...]
    plink2 --help [flag name(s)...]

    Commands include --rm-dup list, --make-bpgen, --export, --freq, --geno-counts,
    --sample-counts, --missing, --hardy, --het, --fst, --indep-pairwise, --ld,
    --sample-diff, --make-king, --king-cutoff, --pmerge, --pgen-diff,
    --write-samples, --write-snplist, --make-grm-list, --pca, --glm, --adjust-file,
    --gwas-ssf, --clump, --score, --variant-score, --genotyping-rate, --pgen-info,
    --validate, and --zst-decompress.

    "plink2 --help | more" describes all functions.
    ```
    
これで PLINK 1.9 と PLINK 2 のインストールは完了です。

---

### 遺伝子型データのダウンロード {#download-genotype-data}

[第 01 章](01_Dataset.md)には、1000 ゲノムプロジェクトのフェーズ 3 から抽出した東アジア集団 504 人、約 120 万変異の ZIP ファイルが付属しています。QC の前にリポジトリのルートで手元のファイルを検証し、展開します。第 01 章で作業済みなら [QC の一括実行スクリプト](#sample-script)に進めます。

!!! example "サンプルデータの準備"

    ```bash
    bash 01_Dataset/download_sampledata.sh --offline
    ```
    
    次の 3 つの PLINK ファイルが得られます。
    
    ```
    -rw-r--r-- 1 yunye yunye 149M Dec 26 13:25 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bed
    -rw-r--r-- 1 yunye yunye  40M Dec 26 13:25 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
    -rw-r--r-- 1 yunye yunye  13K Dec 26 13:25 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.fam
    ```
    
    bim ファイルを確認します。
    
    ```bash
    head 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
    1       1:14930:A:G     0       14930   G       A
    1       1:15774:G:A     0       15774   A       G
    1       1:15777:A:G     0       15777   G       A
    1       1:57292:C:T     0       57292   T       C
    1       1:77874:G:A     0       77874   A       G
    1       1:87360:C:T     0       87360   T       C
    1       1:92917:T:A     0       92917   A       T
    1       1:104186:T:C    0       104186  T       C
    1       1:125271:C:T    0       125271  C       T
    1       1:232449:G:A    0       232449  A       G
    ```
    
    fam ファイルを確認します。
    ```bash
    head 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.fam
    HG00403 HG00403 0 0 0 -9
    HG00404 HG00404 0 0 0 -9
    HG00406 HG00406 0 0 0 -9
    HG00407 HG00407 0 0 0 -9
    HG00409 HG00409 0 0 0 -9
    HG00410 HG00410 0 0 0 -9
    HG00419 HG00419 0 0 0 -9
    HG00421 HG00421 0 0 0 -9
    HG00422 HG00422 0 0 0 -9
    HG00428 HG00428 0 0 0 -9
    ```

---


## PLINK 実習 {#plink-tutorial}

手動で進める場合は、以下のようにリポジトリのルートから `04_Data_QC` に一度だけ移動し、以降はそこで操作してください。手動操作に代えて[一括実行スクリプト](#sample-script)を使うこともできます。

詳細は [PLINK 1.9](https://www.cog-genomics.org/plink/1.9/) と [PLINK 2](https://www.cog-genomics.org/plink/2.0/) のウェブサイトをご覧ください。

この実習では以下の機能を学びます。

1. 欠測率（コール率）の計算
2. アレル頻度の計算
3. ハーディ・ワインベルグ平衡の正確検定
4. フィルターの適用
5. LD プルーニング
6. 近交係数 F の計算
7. サンプルと SNP の選別（extract/exclude/keep/remove）
8. IBD と PI_HAT の推定
9. LD の計算
10. データ管理（make-bed/recode）

この章のコード例と結果はすべて `./04_Data_QC` にあります。

---

### QC 手順の概要 {#qc-step-summary}

!!! info "QC 手順の概要"
    |QC 項目|PLINK のオプション|よく使われる除外基準|
    |-|-|-|
    |SNP ごとの欠測率| `--geno`、`--missing` |欠測率 > 0.01（または 0.02、0.05）|
    |サンプルごとの欠測率| `--mind`、`--missing` |欠測率 > 0.01（または 0.02、0.05）|
    |マイナーアレル頻度| `--freq`、`--maf` |MAF < 0.01|
    |サンプル間の血縁関係| `--genome` |第 2 度近親者までを除く場合は pi_hat > 0.2|
    |ハーディ・ワインベルグ平衡| `--hwe`、`--hardy` |HWE の P 値 < 1e-6|
    |近交係数 F|`--het`|平均からのずれが標準偏差の 3 倍を超える|

まず実習データの基本統計量を計算します。

---

### 欠測率とコール率 {#missing-rate-call-rate}

最初に確認するのは欠測率です。通常はサンプルごと、SNP ごとの欠測率を調べ、品質の低いサンプルや SNP を除外する閾値を決めます。 (https://www.cog-genomics.org/plink/1.9/basic_stats#missing)

- **サンプルごとの欠測率**。ある個人について、全 SNP のうち遺伝子型が欠測している割合です。
- **SNP ごとの欠測率**。ある SNP について、全サンプルのうち遺伝子型が欠測している割合です。

!!! info "欠測率とコール率"

    サンプル数を N、各サンプルの SNP 数を M とします。
    
    サンプル $j$ の場合
    
    $$Sample\ Missing\ Rate_{j} = {{N_{missing\ SNPs\ for\ j}}\over{M}} = 1 - Call\ Rate_{sample, j}$$
    
    SNP $i$ の場合
    
    $$SNP\ Missing\ Rate_{i} = {{N_{missing\ samples\ at\ i}}\over{N}} = 1 - Call\ Rate_{SNP, i}$$

入力には PLINK の bed、bim、fam ファイルを使います。通常は共通の接頭辞を `--bfile` に指定するだけです。

---

### PLINK の構文 {#plink-syntax}

!!! info "PLINK の構文"
    ![PLINK の構文](https://user-images.githubusercontent.com/40289485/161413684-a128b87f-fb79-4b13-a7b5-acfa997c4421.png)

`--missing` を指定すると、`--bfile` で指定したデータセットの欠測率を PLINK が計算します。

!!! example "欠測率の計算"
    
    ```bash
    cd 04_Data_QC
    genotypeFile="../01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing" #!!! Please add your own path here.  "1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing" is the prefix of PLINK bed file. 
    
    plink \
    	--bfile ${genotypeFile} \
    	--missing \
    	--out plink_results
    ```
    `${genotypeFile}` の値を忘れずに設定してください。

サンプルごとの欠測率を含む `plink_results.imiss` と、SNP ごとの欠測率を含む `plink_results.lmiss` が出力されます。

`.imiss` ファイルを見てみましょう。最後の列が各サンプルの欠測率です。今回使う 1000 ゲノムプロジェクトのサブセットは、元のデータには欠測がありません。実習のため、一部の遺伝子型をランダムに欠測にしました。

```bash
# missing rate for each sample
head plink_results.imiss
    FID       IID MISS_PHENO   N_MISS   N_GENO   F_MISS
HG00403   HG00403          Y    10020  1235116 0.008113
HG00404   HG00404          Y     9192  1235116 0.007442
HG00406   HG00406          Y    15751  1235116  0.01275
HG00407   HG00407          Y    14653  1235116  0.01186
HG00409   HG00409          Y     5667  1235116 0.004588
HG00410   HG00410          Y     6066  1235116 0.004911
HG00419   HG00419          Y    20000  1235116  0.01619
HG00421   HG00421          Y    17542  1235116   0.0142
HG00422   HG00422          Y    18608  1235116  0.01507
```

```bash
# missing rate for each SNP
head plink_results.lmiss
 CHR              SNP   N_MISS   N_GENO   F_MISS
   1      1:14930:A:G        2      504 0.003968
   1      1:15774:G:A        3      504 0.005952
   1      1:15777:A:G        3      504 0.005952
   1      1:57292:C:T        6      504   0.0119
   1      1:77874:G:A        3      504 0.005952
   1      1:87360:C:T        1      504 0.001984
   1      1:92917:T:A        7      504  0.01389
   1     1:104186:T:C        3      504 0.005952
   1     1:125271:C:T        2      504 0.003968

```

!!! example "サンプルごと、SNP ごとの欠測率の分布"
    
    欠測値は個人ごとに正規分布に基づいてシミュレーションしました。
    
    上段はサンプル、下段は SNP の欠測率です。図を移動・拡大縮小でき、カーソルを合わせると度数が表示されます。`plink --missing` の後にこのフォルダーで `python3 plot_missing_rate_interactive.py` を実行すると再作図できます。対応する PLINK 出力があれば、[F_het の図](#inbreeding-f-coefficient)と [LD の r² ヒートマップ](#ld-calculation)も生成されます。

    <iframe src="../assets/plots/04_data_qc/missing_rate_distributions.html" width="100%" height="740" style="border:0;" title="欠測率の分布"></iframe>


各列の意味は [PLINK の資料](https://www.cog-genomics.org/plink/1.9/formats)をご覧ください。

---

### アレル頻度 {#allele-frequency}

ある集団でのアレル頻度は SNP の重要な統計量の一つです。多くの解析では、アレル頻度の違いに着目します。

マイナーアレル頻度（MAF）に基づいて、変異を次の 3 群に分けることがあります。

1. **コモン変異**　MAF ≥ 0.05
2. **低頻度変異**　0.01 ≤ MAF < 0.05
3. **希少変異**　MAF < 0.01

!!! info "マイナーアレル頻度（MAF）の計算方法"
    
    ある SNP の参照アレル（REF）を A、代替アレル（ALT）を B とすると、遺伝子型は AA、AB、BB のいずれかです。N 人（2N アレル）の集団では $N = N_{AA} + N_{AB} + N_{BB}$ となります。
    
    - A アレルの数は $N_A = 2 \times N_{AA} + N_{AB}$ です。
    - B アレルの数は $N_B = 2 \times N_{BB} + N_{AB}$ です。
    
    したがってアレル頻度は次のように求められます。
    
    - 参照アレル頻度は $AF_{REF}= {{N_A}\over{N_A + N_B}}$ です。
    - 代替アレル頻度は $AF_{ALT}= {{N_B}\over{N_A + N_B}}$ です。
    
    この集団におけるこの SNP の MAF は次のように定義されます。
    
    $MAF = min( AF_{REF}, AF_{ALT} )$

解析目的によって使用する変異は変わります。例えば PCA ではコモン変異のみ、遺伝子単位の検定では希少変異のみを使う場合があります。

PLINK 1.9 で入力データの各変異の MAF を簡単に計算できます。

!!! example "PLINK 1.9 による MAF の計算"
    ```bash
    plink \
    	--bfile ${genotypeFile} \
    	--freq \
    	--out plink_results
    ```
    
    ```bash
    # results from plink1.9
    head plink_results.frq
    CHR              SNP   A1   A2          MAF  NCHROBS
    1      1:14930:A:G    G    A       0.4133     1004
    1      1:15774:G:A    A    G      0.02794     1002
    1      1:15777:A:G    G    A      0.07385     1002
    1      1:57292:C:T    T    C       0.1054      996
    1      1:77874:G:A    A    G      0.01996     1002
    1      1:87360:C:T    T    C      0.02286     1006
    1      1:92917:T:A    A    T     0.003018      994
    1     1:104186:T:C    T    C        0.499     1002
    1     1:125271:C:T    C    T      0.03088     1004
    ```

次に plink2 で同じオプションを指定し、結果を比較します。

!!! example "PLINK 2 による代替アレル頻度の計算"
    ```bash
    plink2 \
            --bfile ${genotypeFile} \
            --freq \
            --out plink_results
    ```
    
    ```bash
    # results from plink2
    head plink_results.afreq
    #CHROM  ID      REF     ALT     PROVISIONAL_REF?        ALT_FREQS       OBS_CT
    1       1:14930:A:G     A       G       Y       0.413347        1004
    1       1:15774:G:A     G       A       Y       0.0279441       1002
    1       1:15777:A:G     A       G       Y       0.0738523       1002
    1       1:57292:C:T     C       T       Y       0.105422        996
    1       1:77874:G:A     G       A       Y       0.0199601       1002
    1       1:87360:C:T     C       T       Y       0.0228628       1006
    1       1:92917:T:A     T       A       Y       0.00301811      994
    1       1:104186:T:C    T       C       Y       0.500998        1002
    1       1:125271:C:T    C       T       Y       0.969124        1004
    ```

ここでアレルの定義に注意しましょう。

PLINK 1.9 では通常マイナー（A1）とメジャー（A2）、PLINK 2 では参照（REF）と代替（ALT）を使います。

- **メジャー／マイナー**。集団で最も頻度の高いアレルをメジャー、頻度の低い方（多アレル変異では 2 番目に高いもの）をマイナーと呼びます。同じ SNP でも集団によって入れ替わることがあります。MAF の範囲は [0, 0.5] です。
- **REF／ALT**。参照ゲノム上のアレルを参照アレル（REF）、それと異なるアレルを代替アレル（ALT）と呼びます。同じ参照ゲノムを使えば、同じ変異の REF と ALT は集団によらず共通です。REF がメジャーかマイナーかは集団によって異なります。ALT もどちらにもなり得るので、頻度の範囲は [0, 1] です。

---

### ハーディ・ワインベルグ平衡の正確検定 {#hardy-weinberg-equilibrium-exact-test}

SNP の QC では欠測率に加えて、ハーディ・ワインベルグ平衡（HWE）が成り立つかも調べます。

`--hardy` で各変異について HWE の正確検定を行います。P 値が小さい場合は、遺伝子型の判定エラーや、その変異に自然選択が働いた可能性があります。

次のコマンドで全 SNP の HWE 正確検定の統計量を計算できます。 (https://www.cog-genomics.org/plink/1.9/basic_stats#hardy)

!!! info
    互いに血縁のない N 人（2N アレル）を考えます。
    HWE の下でアレル数を固定したとき、N 人中 $n_{AB}$ 人の遺伝子型が AB となる**正確な確率**は次のとおりです。

    $$P(N_{AB} = n_{AB} | N, n_A) = {{2^{n_{AB}}}N!\over{n_{AA}!n_{AB}!n_{BB}!}} \times {{n_A!n_B!}\over{(2N)!}} $$
    
    観測された組み合わせと同じかそれ以下の確率を持つすべての組み合わせについて、確率を合計して正確検定の P 値を求めます。

    $$P_{HWE} = \sum_{n^{*}_AB} I[P(N_{AB} = n_{AB} | N, n_A) \geqq P(N_{AB} = n^{*}_{AB} | N, n_A)] \times P(N_{AB} = n^{*}_{AB} | N, n_A)$$

    $I(x)$ は指示関数です。x が真なら $I(x) = 1$、そうでなければ $I(x) = 0$ です。

    参考文献　Wigginton, J. E., Cutler, D. J., & Abecasis, G. R. (2005). A note on exact tests of Hardy-Weinberg equilibrium. The American Journal of Human Genetics, 76(5), 887-893. [論文](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1199378/)

!!! example "Python で 1 つの SNP の HWE 正確検定を行う"

    Jeremy McRae の[コード](https://github.com/jeremymcrae/snphwe/blob/master/src/snp_hwe.cpp)を Python に移植したものです。原著は Wigginton, JE, Cutler, DJ, and Abecasis, GR (2005) A Note on Exact Tests of Hardy-Weinberg Equilibrium. AJHG 76: 887-893 です。
    ```python
    def snphwe(obs_hets: int, obs_hom1: int, obs_hom2: int) -> float:
        """Return a two-sided HWE exact P value from nonnegative call counts."""
        if min(obs_hets, obs_hom1, obs_hom2) < 0 or obs_hets + obs_hom1 + obs_hom2 == 0:
            raise ValueError("Supply nonnegative counts and at least one call")
        obs_minor_homs = min(obs_hom1, obs_hom2)
        obs_major_homs = max(obs_hom1, obs_hom2)

        rare = 2 * obs_minor_homs + obs_hets
        genotypes = obs_hets + obs_major_homs + obs_minor_homs

        probs = [0.0 for i in range(rare +1)]

        mid = rare * (2 * genotypes - rare) // (2 * genotypes)
        if mid % 2 != rare%2:
            mid += 1

        probs[mid] = 1.0
        sum_p = 1 #probs[mid]

        curr_homr = (rare - mid) // 2
        curr_homc = genotypes - mid - curr_homr

        for curr_hets in range(mid, 1, -2):
            probs[curr_hets - 2] = probs[curr_hets] * curr_hets * (curr_hets - 1.0)/ (4.0 * (curr_homr + 1.0) * (curr_homc + 1.0))
            sum_p+= probs[curr_hets - 2]
            curr_homr += 1
            curr_homc += 1

        curr_homr = (rare - mid) // 2
        curr_homc = genotypes - mid - curr_homr

        for curr_hets in range(mid, rare-1, 2):
            probs[curr_hets + 2] = probs[curr_hets] * 4.0 * curr_homr * curr_homc/ ((curr_hets + 2.0) * (curr_hets + 1.0))
            sum_p += probs[curr_hets + 2]
            curr_homr -= 1
            curr_homc -= 1

        target = probs[obs_hets]
        p_hwe = 0.0
        for p in probs:
            if p <= target :
                p_hwe += p / sum_p

        return min(p_hwe,1)

    if __name__ == '__main__':
        # 1:14930:A:G has 502 called genotypes (4 GG, 407 GA, 91 AA).
        print(snphwe(407, 4, 91))  # approximately 4.864e-61
    ```


!!! example "PLINK による HWE 正確検定"
    ```bash
    plink \
    	--bfile ${genotypeFile} \
    	--hardy \
    	--out plink_results
    ```
    ```bash
    head plink_results.hwe
        CHR              SNP     TEST   A1   A2                 GENO   O(HET)   E(HET)            P
    1      1:14930:A:G  ALL(NP)    G    A             4/407/91   0.8108    0.485    4.864e-61
    1      1:15774:G:A  ALL(NP)    A    G             0/28/473  0.05589  0.05433            1
    1      1:15777:A:G  ALL(NP)    G    A             1/72/428   0.1437   0.1368       0.5053
    1      1:57292:C:T  ALL(NP)    T    C             3/99/396   0.1988   0.1886       0.3393
    1      1:77874:G:A  ALL(NP)    A    G             0/20/481  0.03992  0.03912            1
    1      1:87360:C:T  ALL(NP)    T    C             0/23/480  0.04573  0.04468            1
    1      1:92917:T:A  ALL(NP)    A    T              0/3/494 0.006036 0.006018            1
    1     1:104186:T:C  ALL(NP)    T    C            74/352/75   0.7026      0.5    6.418e-20
    1     1:125271:C:T  ALL(NP)    C    T             1/29/472  0.05777  0.05985       0.3798
    ```

---

### フィルターの適用 {#applying-filters}

これまで PLINK で基本統計量を計算しました。解析によっては、全サンプルや全 SNP の統計量を出力せず、品質の低いものだけ除外したいことがあります。

例えば次のフィルターが使えます。

- `--maf 0.01` で MAF が 0.01 未満の SNP を除きます。
- `--geno 0.02` で欠測率が 0.02 を超える変異を除きます。
- `--mind 0.02` で欠測率が 0.02 を超えるサンプルを除きます。
- `--hwe 1e-6` で HWE 正確検定の P 値が指定した閾値未満の変異を除きます。症例対照データでは通常、症例と表現型が欠測した人を検定対象に含めません。 (参照 https://www.cog-genomics.org/plink/1.9/filter#hwe)

次の LD プルーニングの例でこれらのフィルターを適用します。

---

### LD プルーニング {#ld-pruning}

SNP 間にはしばしば強い連鎖不平衡（LD）があります。解析によっては全 SNP を使う必要がなく、遺伝的な指標の推定に偏りが生じないように冗長な SNP を取り除きます。例えば血縁関係の推定には LD プルーニング後の SNP のみを使います。

`--indep-pairwise 50 5 0.2` で近傍の SNP 間の LD を弱めます。残った SNP 間にも相関はあり得ます。

!!! info "`--indep-pairwise x y z` の意味"

    - `x` 個の SNP を含むウィンドウを設定します。
    - ウィンドウ内で遺伝子型の相関係数の二乗が $r^2 > z$ となるペアを間引きます。
    - ウィンドウを `y` 個の SNP 分先に移動して繰り返します。
    
    詳細は https://www.cog-genomics.org/plink/1.9/ld#indep をご覧ください。

先ほどのフィルターと組み合わせると次のように実行できます。

!!! example 
    ```bash
    plink \
    	--bfile ${genotypeFile} \
    	--maf 0.01 \
    	--geno 0.02 \
    	--mind 0.02 \
    	--hwe 1e-6 \
    	--indep-pairwise 50 5 0.2 \
    	--out plink_results
    ```
    このコマンドで `plink_results.prune.in` と `plink_results.prune.out` が作成されます。
    `plink_results.prune.in` は、この後の解析に使う LD プルーニング後の SNP のリストです。
    
    フィルターにより除かれた変異数は PLINK のログで確認できます。
    ```
    Total genotyping rate in remaining samples is 0.993916.
    108837 variants removed due to missing genotype data (--geno).
    --hwe: 9754 variants removed due to Hardy-Weinberg exact test.
    87149 variants removed due to minor allele threshold(s)
    (--maf/--max-maf/--mac/--max-mac).
    1029376 variants and 501 people pass filters and QC.
    ```
    
    LD プルーニング後のファイルを見てみましょう。各行に SNP ID が 1 つずつ入っています。
    
    ```bash
    head plink_results.prune.in
    1:15774:G:A
    1:15777:A:G
    1:77874:G:A
    1:87360:C:T
    1:125271:C:T
    1:232449:G:A
    1:533113:A:G
    1:565697:A:G
    1:566933:A:G
    1:567092:T:C
    ```

---

### 近交係数 F {#inbreeding-f-coefficient}

次に、各サンプルのヘテロ接合度に基づく近交係数 F を調べます。 (https://www.cog-genomics.org/plink/1.9/basic_stats#ibc)

原文の `-het` は下のコマンドの --het（ハイフン 2 つ）です。各サンプルについて、常染色体上のホモ接合型の数の観測値と期待値を計算します。ヘテロ接合度が異常に高い、または低いサンプルは、混入などの可能性があるため通常は除外します。

!!! info "PLINK による近交係数 F の計算"

    $$F = {{O(HOM) - E(HOM)}\over{ M - E(HOM)}}$$
    
    - $E(HOM)$ はホモ接合型の数の期待値です。
    - $O(HOM)$ はホモ接合型の数の観測値です。
    - M は SNP 数です。

    F が高い場合は、近交の程度が高い可能性があります。
    
    F が低い場合は、他の DNA が混入している可能性があります。

!!! warning "計算では LD を考慮しないので、先に LD プルーニングを行ってください。"

!!! example "近交係数 F の計算"

    ```bash
    plink \
    	--bfile ${genotypeFile} \
        --extract plink_results.prune.in \
    	--het \
    	--out plink_results
    ```
    
    出力を確認します。
    
    ```bash
    head plink_results.het
        FID       IID       O(HOM)       E(HOM)        N(NM)            F
    HG00403   HG00403       180222    1.796e+05       217363      0.01698
    HG00404   HG00404       180127    1.797e+05       217553      0.01023
    HG00406   HG00406       178891    1.789e+05       216533   -0.0001138
    HG00407   HG00407       178992     1.79e+05       216677   -0.0008034
    HG00409   HG00409       179918    1.801e+05       218045    -0.006049
    HG00410   HG00410       179782    1.801e+05       218028    -0.009268
    HG00419   HG00419       178362    1.783e+05       215849     0.001315
    HG00421   HG00421       178222    1.785e+05       216110    -0.008288
    HG00422   HG00422       178316    1.784e+05       215938      -0.0022
    ```

よく使われる方法は、F が平均から標準偏差（SD）の 3 倍を超えて離れたサンプルを除く方法です。±0.15 や ±0.2 のような固定値を使う研究もあります。

!!! warning "通常、F の計算には [LD プルーニング後の SNP](#ld-pruning) だけを使います。"

F の分布を描いてみましょう。

!!! example "実習データでの $F_{het}$ の分布"
    
    ヒストグラムは移動・拡大縮小でき、カーソルを合わせると度数を確認できます。破線は下で使う閾値 ±0.1 です。`plink --het` の後、このフォルダーで `python3 plot_missing_rate_interactive.py` を実行して再作図できます。

    <iframe src="../assets/plots/04_data_qc/f_het_distribution.html" width="100%" height="540" style="border:0;" title="近交係数 F の分布"></iframe>
    

ここでは便宜上 $F_{het}$ の閾値を ±0.1 とします。

!!! example "awk で F が極端な人のリストを作成"
    ```
    # only one sample
    awk 'NR>1 && $6>0.1 || $6<-0.1 {print $1,$2}' plink_results.het > high_het.sample
    ```

---

### サンプルと SNP の選別（extract/exclude/keep/remove） {#sample-snp-filtering-extractexcludekeepremove}
元のデータセットに含まれるサンプルや SNP の一部だけを使う場合があります。
SNP を選択する場合は `--extract`、除外する場合は `--exclude`、サンプルを選択する場合は `--keep`、除外する場合は `--remove` を使います。

`--keep` と `--remove` には、サンプルの FID と IID を記載したファイル名を指定します。
`--extract` と `--exclude` には、SNP リストのファイル名を指定します。

```bash
head plink_results.prune.in
1:15774:G:A
1:15777:A:G
1:77874:G:A
1:87360:C:T
1:125271:C:T
1:232449:G:A
1:533113:A:G
1:565697:A:G
1:566933:A:G
1:567092:T:C
```

---

### IBD、PI_HAT、血縁係数 {#ibd-pi_hat-kinship-coefficient}

血縁関係の QC は**同祖性（identity by descent、IBD）**に基づきます。**PLINK 1** は **`--genome`** の **PI_HAT** で 2 人の関係を要約します。**PLINK 2** では主に **KING-robust による血縁係数**（`--make-king`）とサンプルを間引く **`--king-cutoff`** を用います。[サンプル間の距離と血縁関係の行列](https://www.cog-genomics.org/plink/2.0/distance)を参照してください。

!!! note "IBS と IBD の違い"

    *Identity by state*（IBS）は、あるマーカーで 2 つのアレルが*同じ塩基*であることです。共通祖先から継承した場合も、集団で頻度が高く偶然一致した場合もあります。*Identity by descent*（IBD）は、共通祖先の*同じアレルのコピー*に由来することで、系譜上の血縁関係を示します。

!!! note "血縁係数（φ）、近縁度（r）、PI_HAT、近交係数（f）"

    違いは**誰を対象にするか**と**何を無作為に選ぶか**にあります。

    | 指標 | 記号 | 対象 | 意味 |
    |----------|--------|-----|------------------|
    | **血縁係数**（Malécot） | φ | *A* と *B* の **2 人** | 常染色体上の同じ座位で *A* と *B* からアレルを 1 つずつ無作為に選ぶとき、両者が **IBD** である確率です。次表の **KING kinship** も同じ尺度です（重複サンプルでは **約 0.5**）。 |
    | **近縁度**（coefficient of relationship） | *r* | **2 人** | 一方の人の遺伝物質のうち他方と IBD で共有すると期待される**割合**です。**近交がない場合**は **r = 2φ** で、親子や両親を同じくするきょうだいでは **r ≈ 0.5**、**φ ≈ 0.25**、いとこでは **r ≈ 0.125**、**φ ≈ 0.0625** です。 |
    | **PI_HAT**（PLINK 1 `--genome`） | *π̂* | **2 人** | `--genome` による **P(Z1)/2 + P(Z2)** です。近交のない理想的な家系で **PI_HAT ≈ *r*** となり、下表の **PI_HAT** 列に対応します。 |
    | **近交係数** | *f*, *F* | **1 人** | 本人の**ある座位の 2 アレル**が**互いに IBD** である確率です。両親に血縁も近交もなければ **f = 0** で、近親婚では高くなります（いとこ同士の子では通常 **f ≈ 1/16**）。一部のペアでは *r* や φ にも影響します。多くの GWAS では **f ≈ 0** と仮定します。 |

!!! note "家系からの期待値（常染色体、近交なし）"

    **近交のない**理想的なペアでの値です。実際の GWAS での推定値はこの付近でばらつきます。

    | 血縁関係 | 血縁の度数 | PI_HAT | KING kinship |
    |--------------|--------|--------|--------------|
    | 血縁なし | — | 0 | 0 |
    | 親子 | 第 1 度 | 0.5 | 0.25 |
    | 両親が同じきょうだい | 第 1 度 | 0.5 | 0.25 |
    | 片親が同じきょうだい | 第 2 度 | 0.25 | 0.125 |
    | 祖父母と孫 | 第 2 度 | 0.25 | 0.125 |
    | おじ・おばとおい・めい | 第 2 度 | 0.25 | 0.125 |
    | いとこ | 第 3 度 | 0.125 | 0.0625 |
    | 一卵性双生児（MZ）または重複 DNA サンプル | — | 1 | 0.5 |

**2 列の読み方**。**KING kinship** は Malécot の **φ** と同じ尺度で、重複では **0.5**、度数が増えるごとに半減します。**PI_HAT ≈ *r*** かつ **r = 2φ** なので、理想的には **PI_HAT ≈ 2 × KING kinship** です。実際の SNP による推定は厳密には一致しません。


---

#### PLINK 1 の `--genome` と PI_HAT {#plink-1-genome-and-pi_hat}

**PI_HAT** は 2 人が IBD で共有する**アレルの割合**（0～1）を **`P(Z1)/2 + P(Z2)`** で推定した値です（`.genome` の Z0、Z1、Z2）。血縁のないペアでは 0 に近く、QC では未知の血縁関係を検出するために使います。

!!! info "PLINK による IBD の推定方法"
    
    IBS の各状態の事前確率を次のようにモデル化できます。
    
    $$P(I=i) = \sum^{z=i}_{z=0}P(I=i|Z=z)P(Z=z)$$
    
    - I は IBS の状態（I = 0、1、2）です。
    - Z は IBD の状態（Z = 0、1、2）です。
    - $P(I|Z)$ はアレル頻度の関数です。PLINK では全 SNP の平均から $P(I|Z)$ の期待値を求めます。
    
    したがって IBD で共有するアレルの割合（$\hat{\pi}$）は次式で推定できます。
    
    $$\hat{\pi} = {{P(Z=1)}\over{2}} + P(Z=2)$$

`--genome` はゲノム全体の IBS とアレル頻度を組み合わせます。IBS だけで IBD はわかりません。強い LD は結果を偏らせ得るため**先に LD プルーニング**を行い、残った SNP リストを **`--extract`** で指定します。

!!! example "IBD の推定（PLINK 1 `--genome`）"
    ```bash
    plink \
        --bfile ${genotypeFile} \
    	--extract plink_results.prune.in \
        --genome \
        --out plink_results
    ```
    
    各列の定義は PLINK の IBD の資料をご覧ください。 https://www.cog-genomics.org/plink/1.9/ibd
    ```bash
    head plink_results.genome
        FID1     IID1     FID2     IID2 RT    EZ      Z0      Z1      Z2  PI_HAT PHE       DST     PPC   RATIO
    HG00403  HG00403  HG00404  HG00404 UN    NA  1.0000  0.0000  0.0000  0.0000  -1  0.858562  0.3679  1.9774
    HG00403  HG00403  HG00406  HG00406 UN    NA  0.9805  0.0044  0.0151  0.0173  -1  0.858324  0.8183  2.0625
    HG00403  HG00403  HG00407  HG00407 UN    NA  0.9790  0.0000  0.0210  0.0210  -1  0.857794  0.8034  2.0587
    HG00403  HG00403  HG00409  HG00409 UN    NA  0.9912  0.0000  0.0088  0.0088  -1  0.857024  0.2637  1.9578
    HG00403  HG00403  HG00410  HG00410 UN    NA  0.9699  0.0235  0.0066  0.0184  -1  0.858194  0.6889  2.0335
    HG00403  HG00403  HG00419  HG00419 UN    NA  1.0000  0.0000  0.0000  0.0000  -1  0.857643  0.8597  2.0745
    HG00403  HG00403  HG00421  HG00421 UN    NA  0.9773  0.0218  0.0010  0.0118  -1  0.857276  0.2186  1.9484
    HG00403  HG00403  HG00422  HG00422 UN    NA  0.9880  0.0000  0.0120  0.0120  -1  0.857224  0.8277  2.0652
    HG00403  HG00403  HG00428  HG00428 UN    NA  0.9801  0.0069  0.0130  0.0164  -1  0.858162  0.9812  2.1471
    ```

---

#### PLINK 2 の KING kinship と `--king-cutoff` {#plink-2-king-kinship-and-king-cutoff}

**PLINK 2** には **`--genome`** がありません。**`--make-rel`** で GRM 形式の結果が得られます。通常 **`--genome`** の代わりに **KING-robust** の **`--make-king`** や **`--make-king-table`** を使い、サンプルを間引くには **`--king-cutoff`** を使います。[距離行列](https://www.cog-genomics.org/plink/2.0/distance)を参照してください。

**KING-robust** 推定量（Manichaikul ら、2010 年）は、単純に IBS だけで推定した血縁関係よりも**集団の層別化の影響を受けにくく**、複数の祖先集団を含むコホートで重要です。PLINK 2 の血縁関係による除外にも使われます。全オプションは [KING-robust kinship（`--make-king`）](https://www.cog-genomics.org/plink/2.0/distance#make_king)をご覧ください。

!!! info "KING-robust による血縁係数の推定"
    
    Manichaikul, A., Mychaleckyj, J. C., Rich, S. S., Daly, K., Sale, M., & Chen, W. M. (2010). Robust relationship inference in genome-wide association studies. Bioinformatics, 26(22), 2867-2873.

**`--king-cutoff`** は**家系からの期待値**と同じ **KING kinship**（φ）の尺度を使います。閾値を *t* とすると、**血縁係数が *t* を超えるペアごとに一方を除きます**（[最大独立集合](https://en.wikipedia.org/wiki/Independent_set_%28graph_theory%29)の貪欲近似）。単独で **`--out king_pruned`** を指定すると、**`king_pruned.king.cutoff.in.id`**（残す人）と **`king_pruned.king.cutoff.out.id`**（除く人）などが出力されます。計算済みの **`--make-king`** のバイナリファイルの接頭辞や、**`--make-king-table`** で作成した **`.kin0`** を **`--king-cutoff-table`** に渡せば、全ペアを再計算せずに閾値を変えられます。参考 [`--king-cutoff`](https://www.cog-genomics.org/plink/2.0/distance#king_cutoff)

!!! example "PLINK 2 の `--king-cutoff` による間引き"
    ```bash
    plink2 \
        --bfile ${genotypeFile} \
        --king-cutoff 0.0884 \
        --out king_pruned
    # king_pruned.king.cutoff.in.id  → samples to keep
    # king_pruned.king.cutoff.out.id → samples removed
    ```

!!! example "`--king-cutoff` でよく使う KING の閾値"

    血縁係数の上限を決めて**間引き**、残った**すべてのペア**が上限以下になるようにします（**`--king-cutoff`** は上限を超えるペアごとに一方を除外します）。下の値は隣り合う血縁係数の期待値の積の平方根にほぼ等しく、*t* が**小さいほど厳しく**なります。ノイズと集団構造の影響にも注意してください。

    | KING が次を超えれば除外 | 積の平方根を計算する元の積 | 通常この関係以上に近いペアが対象 | 概算の PI_HAT* |
    |-------------------|------------|----------------------------------------------------------------|-----------|
    | ~0.354 | 0.5 × 0.25 | 重複・一卵性双生児 | ~0.708 |
    | ~0.177 | 0.25 × 0.125 | 第 1 度まで | ~0.354 |
    | ~0.0884 | 0.125 × 0.0625 | 第 2 度まで | ~0.177 |
    | ~0.0442 | 0.0625 × 0.03125 | 第 3 度まで（いとこなど） | ~0.088 |

    \* 家系上の期待値では **2 × KING** とみなせますが、実際には `--genome` と KING は異なります。

この実習では互いに血縁のないサンプルを使うので、ここでの除外は不要です。自分のデータでも必ず確認してください。

---

### LD の計算 {#ld-calculation}

手元のデータで SNP ペアの LD も推定できます。

!!! info "LD の詳細は[こちら](19_ld.md)をご覧ください。"

PLINK の `--chr` で特定の染色体の SNP を選択できます。
22 番染色体の SNP の LD（r²）を計算してみます。

!!! example "22 番染色体の SNP 間の LD（r²）の計算"
    
    ```bash
    plink \
    	    --bfile ${genotypeFile} \
            --chr 22 \
            --r2 \
            --out plink_results
    ```
    
    ```bash
    head plink_results.ld
     CHR_A         BP_A             SNP_A  CHR_B         BP_B             SNP_B           R2
    22     16069141   22:16069141:C:G     22     16071624   22:16071624:A:G     0.771226
    22     16069784   22:16069784:A:T     22     16149743   22:16149743:T:A     0.217197
    22     16069784   22:16069784:A:T     22     16150589   22:16150589:C:A     0.224992
    22     16069784   22:16069784:A:T     22     16159060   22:16159060:G:A       0.2289
    22     16149743   22:16149743:T:A     22     16150589   22:16150589:C:A     0.965109
    22     16149743   22:16149743:T:A     22     16152606   22:16152606:T:C     0.692157
    22     16149743   22:16149743:T:A     22     16159060   22:16159060:G:A     0.721796
    22     16149743   22:16149743:T:A     22     16193549   22:16193549:C:T     0.336477
    22     16149743   22:16149743:T:A     22     16212542   22:16212542:C:T     0.442424
    ```

!!! example "LD の r² ヒートマップ（ゲノム位置順で最初の 10 SNP）"

    PLINK 1.9 の `--r2` の既定値は 10 変異、1,000 kb のウィンドウで、報告の閾値は 0.2 です。図は出力に現れる最初の 10 座位を使います。この例では 45 ペア中 24 ペアが出力されていません。空白は LD が 0 という意味ではありません。狭い領域なら選択したマーカーに `--r2 square` を使うと全ペアを確認できます。

    <iframe src="../assets/plots/04_data_qc/ld_r2_first10_heatmap.html" width="100%" height="660" style="border:0;" title="LD の r² ヒートマップ（最初の 10 SNP）"></iframe>

---

### データ管理（make-bed/recode） {#data-management-make-bedrecode}

ここまではバイナリ形式を使いましたが、テキスト形式が必要な場合もあります。

!!! info Format conversion
    ![データ形式](https://user-images.githubusercontent.com/40289485/161413659-a489b508-63c7-4166-9f5c-25a1a125109a.png)

次のコマンドで形式を変換します。

!!! example "PLINK 形式の変換"
    
    ```bash
    #extract the 1000 samples with the pruned SNPs, and make a bed file.
    plink \
    	--bfile ${genotypeFile} \
    	--extract plink_results.prune.in \
    	--make-bed \
    	--out plink_1000_pruned
    
    #convert the bed/bim/fam to ped/map
    plink \
            --bfile plink_1000_pruned \
            --recode \
            --out plink_1000_pruned
    ```

---


## 全フィルターを適用して QC 済みデータを作る {#apply-all-the-filters-to-obtain-a-clean-dataset}

フィルターを適用し、$F_{het}$ が極端なサンプルを除いて、後の解析用にデータを整えます。

```bash
plink \
        --bfile ${genotypeFile} \
        --maf 0.01 \
        --geno 0.02 \
        --mind 0.02 \
        --hwe 1e-6 \
        --remove high_het.sample \
        --keep-allele-order \
        --make-bed \
        --out sample_data.clean
```

```
1224104 variants and 500 people pass filters and QC.
```

```
-rw-r--r--  1 yunye yunye 146M Dec 26 15:40 sample_data.clean.bed
-rw-r--r--  1 yunye yunye  39M Dec 26 15:40 sample_data.clean.bim
-rw-r--r--  1 yunye yunye  13K Dec 26 15:40 sample_data.clean.fam
```

---

## スクリプト例 {#sample-script}

PLINK 1.9 と PLINK 2 を `PATH` に追加し、リポジトリのルートから次のコマンドを実行します。`04_Data_QC` にいる場合は `cd ..` でルートに戻ってください。

!!! example "全手順の一括実行"
    ```bash
    bash 04_Data_QC/run_QC.sh
    ```

スクリプトは実習と同様に、基本統計量、LD プルーニング、ヘテロ接合度、IBD と LD の例、最終フィルタリングを順に処理し、`sample_data.clean.{bed,bim,fam}` を出力します。

---

## 出力と確認事項 {#outputs-and-checks}

- `04_Data_QC/sample_data.clean.{bed,bim,fam}` は [PCA](05_PCA.md#sample-script) に必要な 3 ファイルです。
- `high_het.sample` はヘテロ接合度が極端なために除かれたサンプルです。
- 中間ファイル `plink_results.*` には MAF、欠測率、HWE、プルーニングのリストなどが含まれます。

---

## この実習で扱わない一般的な QC 手順 {#other-common-qc-steps-not-included-in-this-tutorial}

- check-sex は入力データの性別と X 染色体の近交係数から推定した性別を比較します。 [https://www.cog-genomics.org/plink/1.9/basic_stats#check_sex](https://www.cog-genomics.org/plink/1.9/basic_stats#check_sex)
- 症例と対照で欠測がランダムか調べる検定では、変異ごとに欠測数について Fisher の正確検定を行い、測定プラットフォームやバッチの違いを検出します。 [https://www.cog-genomics.org/plink/1.9/assoc#test_missing](https://www.cog-genomics.org/plink/1.9/assoc#test_missing)

---


## 重要用語 {#key-terms}

QC、コール率、HWE、MAF、遺伝子型の欠測率、サンプルの欠測率、ヘテロ接合度、LD プルーニング、IBD、PI_HAT、血縁係数

---


## 演習 {#exercise}
- [x] この実習に沿ってコマンドを入力します。
  - [x] 模擬データの基本統計量を計算します。
  - [x] 各 QC 手順の意味を理解します。

- [x] QC の結果を Python または R で可視化します。
  - [x] MAF のヒストグラムを作ります。
  - [x] ヘテロ接合度のヒストグラムを作ります。
  - [x] 観察できたことを簡潔に説明してみましょう。

---


## その他の資料 {#additional-resources}
- Marees, A. T., de Kluiver, H., Stringer, S., Vorspan, F., Curis, E., Marie‐Claire, C., & Derks, E. M. (2018). A tutorial on conducting genome‐wide association studies: Quality control and statistical analysis. International journal of methods in psychiatric research, 27(2), e1608.

---


## 参考文献 {#references}
- Purcell, S., Neale, B., Todd-Brown, K., Thomas, L., Ferreira, M. A., Bender, D., ... & Sham, P. C. (2007). PLINK: a tool set for whole-genome association and population-based linkage analyses. The American journal of human genetics, 81(3), 559-575.
- Chang, C. C., Chow, C. C., Tellier, L. C., Vattikuti, S., Purcell, S. M., & Lee, J. J. (2015). Second-generation PLINK: rising to the challenge of larger and richer datasets. Gigascience, 4(1), s13742-015.
- Manichaikul, A., Mychaleckyj, J. C., Rich, S. S., Daly, K., Sale, M., & Chen, W. M. (2010). Robust relationship inference in genome-wide association studies. Bioinformatics, 26(22), 2867-2873.

## 訂正 {#correction}

- **2026-12-21 · A01** BED のビット対と最初の SNP の遺伝子型別の人数を修正しました。
- **2026-12-21 · A05** インデントを修正し、空の入力と負の遺伝子型数を拒否するようにしました。
- **2026-12-21 · A39** プルーニング、出力フィルター、LD の未報告ペアを説明しました。
- **2026-12-21 · B02** ソースとサイトの章間リンクを修正しました。
- **2026-12-21 · A39** 残した SNP 集合の表記を LD プルーニング後に統一しました。
- **2026-12-21 · B02** リポジトリでは章のディレクトリ、サイトでは各ページにリンクしました。
- **2026-12-21** Markdown リストの表示を調整しました。
- **2026-12-21** 第 01 章の検証済みアーカイブを QC に使います。
- **2026-12-21** QC コマンドと準備作業の実行場所をリポジトリのルートに統一しました。
