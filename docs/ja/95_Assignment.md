# 自習課題 {#self-training}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../95_Assignment/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


## 1000 ゲノムプロジェクトのデータを用いた主成分分析（PCA） {#pca-using-1000-genome-project-dataset}

このミニプロジェクトでは、1000 ゲノムプロジェクトのデータを実際に操作しながら、これまでに学んだ手法を使ってみましょう。

!!! note "目標"

    次の 4 つが目標です。

    1. 1000 ゲノムプロジェクトの VCF ファイルをダウンロードします。
    2. 1000 ゲノムプロジェクトのサンプルを用いて PCA を実行します。
    3. 各個人の主成分（PC）得点をプロットします。
    4. 結果を解釈します。

    課題の流れを下図に示します。

    ![課題の流れ](https://user-images.githubusercontent.com/40289485/161699756-13c9f474-f9a2-4514-886f-61022a374bf8.png)

この課題の目的は、複雑形質のゲノム研究でよく使うデータセットと解析手法に慣れることです。

!!! tip
    各ステップの細部に注意してください。サンプルコードを実行すること以上に、なぜその処理が必要で、どのように行うのかを理解することが大切です。

---


## 1. 一般公開されている 1000 ゲノムプロジェクトの VCF をダウンロードする {#1-download-the-publicly-available-1000-genome-vcf}


1000 ゲノムプロジェクトの FTP サイトから必要なファイルをダウンロードします。

1. 常染色体の VCF ファイル
2. 遺伝的祖先集団の情報を含むファイル
3. 参照ゲノム配列
4. 厳格な基準によるマスク（strict mask）

!!! tip
    - 常染色体の VCF（chr1～chr22）は[こちらのディレクトリ](http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/)にあります。
    - 祖先集団の情報は[こちらからダウンロード](http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/integrated_call_samples_v3.20130502.ALL.panel)します。
    - 参照ゲノム配列は[こちらのディレクトリ](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/)にあります。
    - strict mask は[こちらからダウンロード](https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/release/20130502/supporting/accessible_genome_masks/20141020.strict_mask.whole_genome.bed)します。

!!! note
    ダウンロードに時間がかかる場合や手元のノートパソコンを使う場合は、chr1 のファイルだけでも構いません。

!!! example "ダウンロード用シェルスクリプトの例"
    ```
    #!/bin/bash
    for chr in $(seq 1 22)  #Note: If it takes too long, you can download just chr1.
    do
    wget https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/release/20130502/ALL.chr${chr}.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz
    wget https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/release/20130502/ALL.chr${chr}.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz.tbi
    done
    
    wget https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.gz
    wget https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.fai
    
    wget https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/release/20130502/integrated_call_samples_v3.20130502.ALL.panel
    wget https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/release/20130502/supporting/accessible_genome_masks/20141020.strict_mask.whole_genome.bed
    ```

---


## 2. 参照配列との再アラインメント、正規化、重複の除去 {#2-re-align-normalize-and-remove-duplication}

元の VCF ファイルを bcftools で処理します。

!!! tip "bcftools のインストール"
    http://www.htslib.org/download/

変異が正規化されておらず、重複も多いため、解析の前に VCF ファイルを整理します。

- 正規化　https://samtools.github.io/bcftools/bcftools.html#norm
- 重複の除去　https://samtools.github.io/bcftools/bcftools.html#common_options


!!! example "参照ゲノムに再アラインメントし、変異を正規化して重複を取り除く"
    ```
    set -euo pipefail
    for chr in $(seq 1 22)
    do
        bcftools norm -m-any --check-ref e -f human_g1k_v37.fasta \
          ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz | \
          bcftools annotate -I '%CHROM:%POS:%REF:%ALT' | \
            bcftools norm -Ob --rm-dup exact \
              > ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.bcf 
        bcftools index -f ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.bcf
    done
    ```

多アレル変異を分割し、参照配列に基づいて正規化したら、アレルごとに ID を付け直し、完全に重複する変異だけを除きます。同じ位置でも ALT アレルが異なれば別々の変異として残します。メタデータに食い違いがある場合は、最初のレコードを採用する前に内容を確認してください。

---


## 3. VCF ファイルを PLINK のバイナリ形式に変換する {#3-convert-vcf-files-to-plink-binary-format}

!!! example  
    ```
    #!/bin/bash
    for chr in $(seq 1 22)
    do
    plink \
          --bcf ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.bcf \
          --keep-allele-order \
          --vcf-idspace-to _ \
          --const-fid \
          --allow-extra-chr 0 \
          --split-x b37 no-fail \
          --make-bed \
          --out ALL.chr"${chr}".phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes
    done
    ```

---


## 4. strict mask に含まれる SNP だけを使う {#4-using-snps-only-in-strict-masks}

strict mask は[こちらのディレクトリ](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/supporting/accessible_genome_masks/)にあります。

!!! quote "strict mask とは"
    このマスクと重なる領域は、信頼性の高い変異判定ができる領域（callable）です。
    このマスクは 1000 ゲノムプロジェクト（1KG）の主要論文で作成されました。詳しい説明は https://www.biostars.org/p/219634/ を参照してください。

!!! tip
    SNV の場合、BED の半開区間 `[start,end)` を、1 から数える PLINK の閉区間 `[start+1,end]` に変換し、セット名を追加します。例えば `chr1 9 10` は位置 10 のみを含みます。`04_extract_strict_mask.sh` は実行のたびに 2 つの変異リストを作り直し、座標に基づくマーカー ID だけを残します。

---


## 5. 品質管理と LD プルーニングで約 10 万変異に絞り込む {#5-qc-it-and-prune-it-to-100k-variants}

!!! tip
    PLINK を使います。

    品質管理（QC）では、挿入・欠失を除外し、マイナーアレル頻度（MAF）が 0.1 を超える SNP のみを残します。

    プルーニングには `plink --indep-pairwise` を使います。

---


## 6. PCA を実行する {#6-perform-pca}

!!! tip
    `plink --pca`

---


## 7. 可視化と結果の解釈 {#7-visualization-and-interpretation}

PC1 と PC2 の散布図を作成し、ALL.panel ファイルの祖先集団の情報に基づいて各個人を色分けします。結果を解釈してみましょう。

!!! tip
    R、Python など好きなツールを使って構いません。Excel でも作図できます。

    手順がわからない場合は https://www.biostars.org/p/335605/ も参考にしてください。

---


## 確認事項 {#checklist}
- [x] 変異の正規化とは何ですか。正規化の 2 つの原則は何でしょうか。
- [x] 1 番染色体の変異のうち、高頻度変異（MAF > 5%）、低頻度変異（1% ≤ MAF < 5%）、まれな変異（MAF < 1%）の割合はそれぞれどの程度ですか。可能なら、MAF の分布を図に示してください（plink --freq）。
- [x] 1KG の PCA の散布図にはどのようなパターンが見られましたか。

---


## 参考文献 {#references}

- https://www.biostars.org/p/335605/
- 1000 Genomes Project Consortium. "A global reference for human genetic variation." Nature 526.7571 (2015): 68.

## 訂正履歴 {#correction}

- **2026-12-21 · A36** BED の半開区間をセット名付きの PLINK の範囲指定に変換しました。
- **2026-12-21 · A65** 正規化後に ID を付け、完全に重複する変異だけを除去しました。
