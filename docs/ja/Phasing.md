# フェージング {#phasing}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../Phasing/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


ヒトのゲノムは基本的に二倍体で、各常染色体を両親から 1 本ずつ受け継ぎます。1 本の染色体上にあって一緒に遺伝するアレルの組み合わせを**ハプロタイプ**と呼びます。異なる変異部位のどのアレルが同じ染色体上にあるか、すなわち同じハプロタイプに属するかを決めるのが**フェージング**（ハプロタイプの位相推定）です。

一般的な遺伝子型判定では各位置の遺伝子型はわかっても、同じ染色体上にどのアレルが並ぶかはわかりません。2 本の相同染色体への変異の分布によってデータの解釈が大きく変わります。例えば次の場合にフェージングが重要です。

- **アレル特異的発現**。どちらの親に由来するアレルが発現しているかを調べます。
- **周辺情報に基づくアノテーション**。変異の組み合わせが機能に及ぼす影響を調べます。
- **機能喪失変異の複合ヘテロ接合**。別々の染色体上の異なる変異により遺伝子の両コピーが機能を失う例を見つけます。

!!! example "フェージングの簡単な例"
    ある遺伝子内の 2 つの変異を考えます。

    - 変異 A は位置 1000、アレルは C/T です。
    - 変異 B は位置 2000、アレルは G/A です。
    
    ある人の位相不明の遺伝子型が次のとおりだとします。

    - 変異 A は `0/1`（ヘテロ接合、C/T）
    - 変異 B は `0/1`（ヘテロ接合、G/A）
    
    位相がわからないと、同じ染色体上のアレルの組み合わせには次の 2 通りが考えられます。
    
    - **可能性 1**。1 本目に C と G、2 本目に T と A があります。すなわち `C|G` と `T|A` です。
    - **可能性 2**。1 本目に C と A、2 本目に T と G があります。すなわち `C|A` と `T|G` です。
    
    フェージングで同じ染色体（ハプロタイプ）上のアレルを特定し、この曖昧さを解消します。これは、別々の染色体にある異なる変異が疾患の原因になり得る複合ヘテロ接合を理解するうえで重要です。

!!! example "機能喪失（LoF）変異と遺伝子ノックアウトの例"
    ある遺伝子に 2 つの機能喪失（LoF）変異があるとします。

    - 変異 X は位置 5000 の LoF 変異（例：フレームシフト）
    - 変異 Y は位置 8000 の LoF 変異（例：終止コドンの新生）
    
    ある人の位相不明の遺伝子型は次のとおりです。

    - 変異 X は `0/1`（ヘテロ接合、LoF アレル 1 個）
    - 変異 Y は `0/1`（ヘテロ接合、LoF アレル 1 個）
    
    位相が不明だと、2 つの LoF 変異が同じ染色体にあるのか、別々の染色体にあるのかを判断できません。

    - **ケース 1**。両方の LoF 変異が同じ染色体にあります（`LoF_X|LoF_Y` と `WT|WT`）。
      - 機能するコピーが 1 つ残るため、遺伝子は**ノックアウトされていません**
    - **ケース 2**。LoF 変異が別々の染色体にあります（`LoF_X|WT` と `WT|LoF_Y`）。
      - 両コピーに LoF 変異があるため、遺伝子は**ノックアウトされています**
    
    フェージングでハプロタイプ構造を推定し、両者を区別します。この例では、別々の染色体にある遺伝子の両コピーに LoF 変異があれば、遺伝子はノックアウトされたと考えます。
    
    （参考 [SHAPEIT5](https://www.biorxiv.org/content/10.1101/2022.10.19.512867v2.full)）

両親と子のトリオデータやロングリードシーケンシングから直接ハプロタイプを決められる場合もありますが、常に利用できるとは限りません。直接決められない場合は**統計的フェージング**を使います。

---


**このページの目次**

[TOC]

---


## Li & Stephens（2003）のモデル {#the-li-stephens-2003-model}

統計的フェージングの基礎となる [Li & Stephens（2003）](https://academic.oup.com/genetics/article/165/4/2213/6050566) のマルコフモデルは、位相不明の遺伝子型からハプロタイプを復元する確率的な枠組みです。個人のハプロタイプは参照パネルや同じコホートの他の人のハプロタイプをつなぎ合わせたモザイクとして表せると仮定します。

---


### 基本概念 {#key-concepts}

Li & Stephens モデルではハプロタイプの復元に隠れマルコフモデル（HMM）を用います。

1. **参照パネル**。既知のハプロタイプの集合（通常は参照集団のもの）を鋳型にします。
2. **モザイク構造**。対象ハプロタイプを、さまざまな参照ハプロタイプからコピーした区間の連なりとみなします。
3. **組換え**。コピー元の切り替わりは過去の組換えを表します。
4. **突然変異と誤差のモデル**。対象ハプロタイプとコピー元の参照配列の違いを許容します。

---


### 数理的な枠組み {#mathematical-framework}

二倍体では、母由来と父由来の 2 つのハプロタイプを独立にモデル化します。各位置で両ハプロタイプのアレルを組み合わせると位相不明の遺伝子型になります。インピュテーションで使う一倍体版は 1 つのハプロタイプを復元するだけなので、考え方がより単純です。

次の 2 種類の確率を使います。

- **遷移確率**。コピー元の参照ハプロタイプを切り替える頻度を決めます。組換え率と関係します。
- **出力確率**。観測された遺伝子型と参照ハプロタイプの違いを考慮します。突然変異率と遺伝子型判定の誤り率に関係します。

---


### 近年の拡張 {#modern-extensions}

長い同祖性（IBD）領域の共有、局所的なハプロタイプのクラスタリング、計算手法の進歩により、大規模データのフェージングが可能になりました。次の手法がよく使われます。

- [PHASE](https://linkinghub.elsevier.com/retrieve/pii/S0002929707633412)
- [MaCH](https://onlinelibrary.wiley.com/doi/full/10.1002/gepi.20533)
- [EAGLE2](https://www.nature.com/articles/ng.3679)
- [SHAPEIT5](https://www.biorxiv.org/content/10.1101/2022.10.19.512867v2.full)
- [BEAGLE3](http://www.cell.com/article/S0002929709000123/fulltext)

---



## フェージングの実施方法 {#how-to-do-phasing}

多くの GWAS では、現在フェージングを**インピュテーションの前処理**として行います（プレフェージング、[Howie ら 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3696580/)）。まず対象者ごとにハプロタイプを統計的に推定し、次にそのハプロタイプ上で欠測した遺伝子型を補完します。この 2 段階の方法には計算上の利点があります。

1. **効率**。従来の方法では参照パネルの更新ごとに内部で位相を推定し直しますが、プレフェージングは GWAS サンプルごとに一度で済みます。
2. **速度**。位相推定済みの GWAS ハプロタイプと参照ハプロタイプ 1 本の照合は、位相不明の遺伝子型と参照ハプロタイプのペアの照合より高速です。
3. **柔軟性**。異なる参照パネルや更新されたパネルでも同じハプロタイプを再利用できます。参照パネルの拡充に伴い特に便利です。

フェージング法の違いがその後のインピュテーション精度を大きく左右しない場合もありますが、参照パネルの有無、コホートの規模、希少変異の閾値などを考慮して選びます。どの状況にも最適な方法はありません。

ここでは 2 つの例を示します。

- SHAPEIT2 で参照パネルを使う方法
- Eagle2 でコホート内のデータを使う方法

!!! note "必要なデータとツール"

    - **遺伝子型データ（PLINK バイナリ）**。QC 済みの `.bed`、`.bim`、`.fam` を使います。実習では [04_Data_QC](04_Data_QC.md) で作成した `sample_data.clean` から始め、フェージング前に**参照ゲノム FASTA** にアレルを合わせます（[フェージングの準備](#prepare-for-phasing)）。
    - **参照ゲノム FASTA（GRCh37）**。実習データと SHAPEIT2 の参照パネルと同じアセンブリを使います（[1000 Genomes FTP](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/) の **human_g1k_v37** など）。コンティグ名は `.bim` と合わせます（ここでは `1`、`2` など）。必要に応じて `samtools faidx your.fasta` でインデックスを作ります。
    - **サンプルリスト（任意）**。個人を選択する `--keep` 用のテキストファイルです。例では [01_Dataset](01_Dataset.md) の `JPT.sample` を使います。
    - **PLINK 2**（`plink2`）。`--ref-from-fa` でアレルを揃え、染色体、MAF、サンプルを指定して解析対象を抽出します。
    - **SHAPEIT2**。参照パネルを使う方法です。[配布ページ](https://mathgen.stats.ox.ac.uk/genetics_software/shapeit/shapeit.html#download)から導入します。SHAPEIT2 の説明に従って [IMPUTE2 の参照データ](https://mathgen.stats.ox.ac.uk/impute/impute_v2.html#reference)から **1000 Genomes Phase I integrated haplotypes**（SHAPEIT2 形式、**b37**）と**染色体別の遺伝地図**も取得します。
    - **Eagle2**。コホート内で位相推定を行います。[Eagle サイト](https://alkesgroup.broadinstitute.org/Eagle/)から導入し、ゲノムビルドに合う**遺伝地図**を取得してください。例では `genetic_map_hg19_withX.txt.gz` など **hg19/GRCh37** 用の地図を使います。
    - **`bgzip` と `tabix`**。位相推定後の VCF を圧縮し、インデックスを作ります。通常は [HTSlib](https://www.htslib.org/) や [BCFtools](https://samtools.github.io/bcftools/) から入手します。Eagle2 の例では **SHAPEIT2** の `-convert` で VCF に変換し、`bgzip` と `tabix` を使います。

    コマンド例は **GRCh37/b37** を想定しています。研究対象の遺伝子型、参照パネル、遺伝地図はすべて**同じゲノムビルド**に揃えてください。

---


## フェージングの準備 {#prepare-for-phasing}

フェージングの前に、参照パネルと同じアセンブリ（ここでは **GRCh37 / b37**）の**参照塩基**にアレルを合わせます。**PLINK 2** の `--fa` でその FASTA を指定し、`--ref-from-fa` で `.bim` の各座標にある塩基を参照アレルにします（[アレルの章の FASTA からの参照アレル設定](36_alleles.md)も参照）。

**human_g1k_v37**（1000 ゲノムの GRCh37 参照配列）がなければダウンロードして展開します。ランダムアクセス用の `.fai` インデックスは任意です。

```
mkdir -p "${HOME}/refs"
cd "${HOME}/refs"
wget https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.gz
wget https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.fai
gunzip human_g1k_v37.fasta.gz
cd -
```

!!! tip
    `.fai` を取得しなかった場合は、展開後に `samtools faidx "${HOME}/refs/human_g1k_v37.fasta"` でインデックスを作成します。

```
before_alignment_bfile="../04_Data_QC/sample_data.clean"
after_alignment_bfile="./sample_data.clean.alignment"
ref_fasta="${HOME}/refs/human_g1k_v37.fasta"   # same build as 1KG tutorial data / SHAPEIT2 refs

plink2 \
    --bfile ${before_alignment_bfile} \
    --fa ${ref_fasta} \
    --ref-from-fa \
    --make-bed \
    --out ${after_alignment_bfile}
```

!!! tip
    既知の参照アレルと FASTA が一致せず PLINK 2 が終了した場合は、FASTA と座標が正しいことを確認したうえで **`--ref-from-fa force`** を指定して再実行します。挿入・欠失や複雑なアレルの一部は FASTA だけでは設定できないことがあります。

---


## フェージング用の PLINK データの抽出（共通入力） {#subset-plink-data-for-phasing-shared-input}

以下の SHAPEIT2 と Eagle2 の例では、初期のコホートとマーカー（JPT のみ、22 番染色体、MAF ≥ 0.05）に**同じ** PLINK バイナリの接頭辞（`sample_data.chr22.clean`）を使います。[フェージングの準備](#prepare-for-phasing)の後、**一度だけ**実行します。ツールごとに別々の抽出を行う必要はありません。

```
inputbed=./sample_data.clean.alignment
jptsample=../01_Dataset/JPT.sample
inputbedchr22=./sample_data.chr22.clean

plink2 \
    --bfile ${inputbed} \
    --make-bed \
    --keep ${jptsample} \
    --maf 0.05 \
    --chr 22 \
    --out ${inputbedchr22}
```

**Eagle2** ではこの接頭辞を `--bfile=${inputbedchr22}` として使います。**SHAPEIT2** では[参照パネルに合わせた SNP の制限](#restrict-study-snps-to-the-shapeit2-reference-panel)のとおり、Phase I の legend と一致する `sample_data.chr22.shapeit_ref` に絞ります。サンプルは同じで SNP 数が減ります。

!!! tip
    通常はフェージング前に G/C や A/T の SNP も除きます。

!!! note "実行用スクリプト"
    同じ手順を `30_phasing/` にまとめています。`prepare.phasing.sh` の後に `phasing_shapeit2.sh` と `phasing_eagle2.sh` の片方または両方を実行します。同フォルダーの `README.md` を参照してください。

---


## SHAPEIT2 によるフェージング {#phasing-using-shapeit2}

SHAPEIT2 はハプロタイプの位相推定によく使われるツールで、特に小規模なコホートで使われます。

!!! note
    この例では 1KG EAS サンプルを 1KG 自体を参照してフェージングします。実際の解析としては意味を持たず、SHAPEIT2 で参照パネルを使う手順を示すための例です。

!!! quote
    Delaneau, O., Zagury, J. F., & Marchini, J. (2013). Improved whole-chromosome phasing for disease and population genetic studies. Nature methods, 10(1), 5-6.

22 番染色体で SHAPEIT2 による参照パネルを用いたフェージングを行います。

まず [SHAPEIT2 のサイト](https://mathgen.stats.ox.ac.uk/genetics_software/shapeit/shapeit.html#download)からダウンロードし、展開して実行環境に追加します。参照ファイル（1000 Genomes Phase I integrated haplotypes、SHAPEIT2 作成、b37、2014 年 6 月版）と遺伝地図も [SHAPEIT2 のサイト](https://mathgen.stats.ox.ac.uk/impute/impute_v2.html#reference)から取得できます。

[共通入力の抽出](#subset-plink-data-for-phasing-shared-input)で設定した **`inputbedchr22`**（`sample_data.chr22.clean`）を使います。

---


### 研究対象の SNP を SHAPEIT2 参照パネルに合わせて絞る {#restrict-study-snps-to-the-shapeit2-reference-panel}

IMPUTE2 / SHAPEIT2 の **Phase I integrated** 参照ハプロタイプは決まった SNP のみを含みます。実習の 22 番染色体には新しい 1KG リリースなどの**追加の SNP** があるため、`shapeit -check` が *Reference and Main panels are not well aligned* というエラーで失敗します。

実行ごとに GRCh37 Phase I の `legend.gz` のヘッダー（id、position、a0、a1）に基づいて共通部分を作成します。`phasing_shapeit2.sh` はファイルを検査し、研究対象の BIM と参照 legend の両方で座標が一度ずつ現れることを求めます。対象の ID には欠測も重複も許しません。順序を問わずアレル対が一致する SNV のみを残します。除外された各行の最初の理由は `shapeit_chr22.refpanel_snps.excluded.tsv` を参照してください。共通部分が空なら停止します。フェージング前に鎖方向による除外を確認してください。

```bash
bash phasing_shapeit2.sh
inputbedshapeit=./sample_data.chr22.shapeit_ref
```

以下のコマンドはスクリプトの処理内容を説明するものです。

以下の SHAPEIT2 コマンドではすべて `inputbedchr22` の代わりに **`inputbedshapeit`** を使います。**Eagle2** では **`inputbedchr22`** のままです（同じサンプル、全 SNP）。

!!! note "他のコホートやビルドの場合"
    まずアセンブリ、染色体、アレルの向きを合わせます。ツール間の比較は共通のサンプルと変異で行います。

次に、絞り込んだパネルと参照ハプロタイプの整合性を確認します。

```
out=./1KG.JPT.chr22.phased.shapeit2.reference_based
outputhaps=${out}.haps
outputsample=${out}.sample
outputlog=${out}
outputlogcheck=${out}.check

geneticmap=~/tools/shapeit2/shapeit.v2.904.3.10.0-693.11.6.el7.x86_64/reference/ALL.integrated_phase1_SHAPEIT_16-06-14.nomono/genetic_map_chr22_combined_b37.txt
inputrefhap=~/tools/shapeit2/shapeit.v2.904.3.10.0-693.11.6.el7.x86_64/reference/ALL.integrated_phase1_SHAPEIT_16-06-14.nomono/ALL.chr22.integrated_phase1_v3.20101123.snps_indels_svs.genotypes.nomono.haplotypes.gz
inputreflegend=~/tools/shapeit2/shapeit.v2.904.3.10.0-693.11.6.el7.x86_64/reference/ALL.integrated_phase1_SHAPEIT_16-06-14.nomono/ALL.chr22.integrated_phase1_v3.20101123.snps_indels_svs.genotypes.nomono.legend.gz
inputrefsample=~/tools/shapeit2/shapeit.v2.904.3.10.0-693.11.6.el7.x86_64/reference/ALL.integrated_phase1_SHAPEIT_16-06-14.nomono/ALL.integrated_phase1_v3.20101123.snps_indels_svs.genotypes.sample

shapeit -check \
        -B ${inputbedshapeit} \
        -M ${geneticmap} \
        --input-ref ${inputrefhap} ${inputreflegend} ${inputrefsample} \
        --output-log ${outputlogcheck}
```
除外する変異のリストが作成されます。[参照パネルを使う手順 2](https://mathgen.stats.ox.ac.uk/genetics_software/shapeit/shapeit.html#reference)を参照してください。

最後に、不一致の変異を除外し、1KG Phase I の EAS サンプルを参照してフェージングします。

```
excludesnp=${outputlogcheck}.snp.strand.exclude
echo "EAS" > group.list
includegrp=group.list

shapeit --input-bed ${inputbedshapeit} \
        --input-map ${geneticmap} \
        --input-ref ${inputrefhap} ${inputreflegend} ${inputrefsample} \
        --output-max ${outputhaps} ${outputsample} \
        --output-log ${outputlog} \
        --exclude-snp  ${excludesnp} \
        --thread 1 \
        --include-grp ${includegrp} \
        --seed 123 \
        --states 200 \
        --window 2
```

このコマンドでハプロタイプファイル `.hap` とサンプルファイル `.sample` が得られます。後続解析のため VCF に変換し、圧縮してインデックスを作ります。

```
outputvcf=${out}.vcf

shapeit \
    -convert \
    --input-haps ${outputhaps} ${outputsample} \
    --output-vcf ${outputvcf}

bgzip ${outputvcf} && \
tabix -p vcf ${outputvcf}.gz
```

位相推定後の VCF を確認しましょう。

`|` は位相が推定済みであることを示します。

!!! note "VCF の遺伝子型表記"
    VCF の GT（遺伝子型）フィールドでは、アレル間の区切り記号に意味があります。

    - `/`（スラッシュ）は**位相不明**です。例えば `0/1` はヘテロ接合で、位相が不明です。
    - `|`（縦棒）は**位相推定済み**です。例えば `0|1` は 1 本目の染色体に最初のアレル、もう一方に 2 番目のアレルがあることを示します。
    
    この実習のフェージング後は、遺伝子型の区切りに `|` が使われます。

`bgzip` と `tabix` を実行すると、`GT` フィールドで `|` を使う標準 VCF が得られます。[Eagle によるフェージング](#phasing-using-eagle)の末尾には、実習の `1KG.JPT.chr22.phased.eagle2.cohort_based.vcf.gz`（Eagle2 によるコホート内推定後、同じ `shapeit -convert` を実行）のヘッダーと最初の変異行をそのまま掲載しています。SHAPEIT2 で参照パネルを使った場合も変換後の形式は同じですが、各座位の推定位相が Eagle と一致するとは限りません。

---


## Eagle によるフェージング {#phasing-using-eagle}

次に Eagle2 を例にコホート内フェージングを行います。

!!! quote
    Loh, P. R., Danecek, P., Palamara, P. F., Fuchsberger, C., A Reshef, Y., K Finucane, H., ... & L Price, A. (2016). Reference-based phasing using the Haplotype Reference Consortium panel. Nature genetics, 48(11), 1443-1448.

[Eagle2 のサイト](https://alkesgroup.broadinstitute.org/Eagle/)から Eagle を取得し、展開して実行環境に追加します。必要な遺伝地図も [Eagle2 のサイト](https://alkesgroup.broadinstitute.org/Eagle/)から取得できます。

Eagle2 で参照パネルなしのフェージングを行います。SHAPEIT2 と**同じ**接頭辞 **`inputbedchr22`**（[共通の抽出データ](#subset-plink-data-for-phasing-shared-input)）を使い、異なるフィルターで `plink2` を再実行しないでください。

```
inputbedchr22=./sample_data.chr22.clean   # same PLINK prefix as SHAPEIT2 (shared subset step)
geneticmap=~/tools/eagle/genetic_map_hg19_withX.txt.gz
out=./1KG.JPT.chr22.phased.eagle2.cohort_based

eagle \
    --bfile=${inputbedchr22} \
    --geneticMapFile=${geneticmap} \
    --outPrefix=${out} \
    --maxMissingPerSnp=1 \
    --maxMissingPerIndiv=1 \
    --numThreads=4 \
    --chrom=22
```

SHAPEIT2 で `.hap` と `.sample` を VCF に変換します。

```
outputhaps=${out}.haps.gz
outputsample=${out}.sample
outputvcf=${out}.vcf

shapeit \
    -convert \
    --input-haps ${outputhaps} ${outputsample} \
    --output-vcf ${outputvcf}

bgzip ${outputvcf} && \
tabix -p vcf ${outputvcf}.gz
```

実習実行後の `1KG.JPT.chr22.phased.eagle2.cohort_based.vcf.gz` の抜粋です（再実行すると `##fileDate` と `##log_file` は変わります）。

```
##fileformat=VCFv4.1
##fileDate=06042026_14h11m12s
##source=SHAPEIT2.v904
##log_file=shapeit_06042026_14h11m12s_d2d9364e-df91-419a-99c5-4fa00c90526e.log
##FORMAT=<ID=GT,Number=1,Type=String,Description="Phased Genotype">
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	NA18939	NA18940	NA18941	NA18942	NA18943	NA18944	NA18945	NA18946	NA18947	NA18948	NA18949	NA18950	NA18951	NA18952	NA18953	NA18954	NA18956	NA18957	NA18959	NA18960	NA18961	NA18962	NA18964	NA18965	NA18966	NA18967	NA18968	NA18969	NA18970	NA18971	NA18972	NA18973	NA18974	NA18975	NA18976	NA18977	NA18978	NA18979	NA18980	NA18981	NA18982	NA18983	NA18984	NA18985	NA18986	NA18987	NA18988	NA18989	NA18990	NA18991	NA18992	NA18993	NA18994	NA18995	NA18997	NA18998	NA18999	NA19000	NA19001	NA19002	NA19003	NA19004	NA19005	NA19006	NA19007	NA19009	NA19010	NA19011	NA19012	NA19054	NA19055	NA19056	NA19057	NA19058	NA19059	NA19060	NA19062	NA19063	NA19064	NA19065	NA19066	NA19067	NA19068	NA19070	NA19072	NA19074	NA19075	NA19076	NA19077	NA19078	NA19079	NA19080	NA19081	NA19082	NA19083	NA19084	NA19085	NA19086	NA19087	NA19088	NA19089	NA19090	NA19091
22	16051453	22:16051453:A:C	C	A	.	PASS	.	GT	1|1	1|1	1|1	1|1	1|1	1|1	0|1	1|1	1|1	1|1	1|1	1|0	1|0	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	0|1	1|1	0|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	0|1	1|1	0|1	1|1	1|1	1|1	1|1	1|1	0|1	1|1	1|0	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	0|1	0|1	1|1	1|1	1|1	0|1	1|1	1|1	1|0	1|1	1|1	1|1	1|1	1|1	1|1	1|0	1|1	1|0	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1	1|1
```

---


## 参考文献 {#references}

- (**Li & Stephens model**) Li, N., & Stephens, M. (2003). Modeling linkage disequilibrium and identifying recombination hotspots using single-nucleotide polymorphism data. Genetics, 165(4), 2213-2233. https://doi.org/10.1093/genetics/165.4.2213

- (**Pre-phasing strategy**) Howie, B., Fuchsberger, C., Stephens, M., Marchini, J., & Abecasis, G. R. (2012). Fast and accurate genotype imputation in genome-wide association studies through pre-phasing. Nature Genetics, 44(8), 955-959. https://doi.org/10.1038/ng.2354

- (**PHASE**) Stephens, M., Smith, N. J., & Donnelly, P. (2001). A new statistical method for haplotype reconstruction from population data. The American Journal of Human Genetics, 68(4), 978-989. https://doi.org/10.1086/319501

- (**MaCH**) Li, Y., Willer, C. J., Ding, J., Scheet, P., & Abecasis, G. R. (2010). MaCH: using sequence and genotype data to estimate haplotypes and unobserved genotypes. Genetic Epidemiology, 34(8), 816-834. https://doi.org/10.1002/gepi.20533

- (**EAGLE2**) Loh, P. R., Danecek, P., Palamara, P. F., Fuchsberger, C., A Reshef, Y., K Finucane, H., ... & L Price, A. (2016). Reference-based phasing using the Haplotype Reference Consortium panel. Nature Genetics, 48(11), 1443-1448. https://doi.org/10.1038/ng.3679

- (**SHAPEIT2**) Delaneau, O., Zagury, J. F., & Marchini, J. (2013). Improved whole-chromosome phasing for disease and population genetic studies. Nature Methods, 10(1), 5-6. https://doi.org/10.1038/nmeth.2307

- (**SHAPEIT5**) Delaneau, O., Zagury, J. F., Robinson, M. R., Marchini, J. L., & Dermitzakis, E. T. (2019). Accurate, scalable and integrative haplotype estimation. Nature Communications, 10(1), 5436. https://doi.org/10.1038/s41467-019-13225-y

- (**BEAGLE**) Browning, S. R., & Browning, B. L. (2007). Rapid and accurate haplotype phasing and missing-data inference for whole-genome association studies by use of localized haplotype clustering. The American Journal of Human Genetics, 81(5), 1084-1097. https://doi.org/10.1086/521987

## 訂正 {#correction}

- **2026-12-21 · A27** 指定した SHAPEIT の legend から一致する SNV を抽出しました。
- **2026-12-21 · B02** ソースとサイトの章間リンクを修正しました。
- **2026-12-21 · A27** ツールごとの解析対象と除外内容の確認先を明記しました。
- **2026-12-21 · B02** リポジトリでは章のディレクトリ、サイトでは各ページにリンクしました。
- **2026-12-21** Markdown のリスト表示を修正しました。
