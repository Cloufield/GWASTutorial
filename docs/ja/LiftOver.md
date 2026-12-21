# UCSC の LiftOver ツール {#ucsc-liftover-tool}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../LiftOver/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


UCSC の `liftOver` は、chain ファイルを使って異なるゲノムアセンブリ間でゲノム座標を変換するコマンドラインツールです。

---

**このページの目次**

[TOC]

## オンライン版 {#online-version}

UCSC は、インストールせずにすぐ座標を変換できる **ウェブ版の liftOver** も提供しています。

- **オンライン版 liftOver**　https://genome.ucsc.edu/cgi-bin/hgLiftOver
- BED ファイルをアップロードするか、座標を直接貼り付けます。
- 変換元と変換先のゲノムアセンブリを選択します。
- その場で結果をダウンロードできます。

少数の座標を変換するにはオンライン版が便利です。一括処理や自動化にはコマンドライン版をおすすめします。

---


## インストール {#installation}

UCSC から `liftOver` のバイナリをダウンロードします。

- **Linux**: http://hgdownload.soe.ucsc.edu/admin/exe/linux.x86_64/liftOver
- **macOS**: http://hgdownload.soe.ucsc.edu/admin/exe/macOSX.x86_64/liftOver

実行権限を付与します。
```bash
chmod +x liftOver
```

---


## chain ファイルのダウンロード {#download-chain-files}

目的の変換（例　hg19 → hg38）に対応する chain ファイルを UCSC からダウンロードします。

```bash
wget http://hgdownload.soe.ucsc.edu/goldenPath/hg19/liftOver/hg19ToHg38.over.chain.gz
```

よく使う chain ファイルを以下に示します。

- `hg19ToHg38.over.chain.gz` (hg19 → hg38)
- `hg38ToHg19.over.chain.gz` (hg38 → hg19)
- `hg18ToHg19.over.chain.gz` (hg18 → hg19)

---


## 基本的な使い方 {#basic-usage}

```bash
liftOver input.bed chain_file.chain.gz output.bed unmapped.bed
```

**引数**

- `input.bed`　BED 形式の入力ファイル（0 始まりの半開区間）
- `chain_file.chain.gz`　変換に使う chain ファイル
- `output.bed`　変換に成功した座標
- `unmapped.bed`　変換できなかった座標とその理由

---


## 入力形式（BED） {#input-format-bed}

BED 形式では **0 始まりの半開区間** を使います。

```text
chr1    1000    1001    rs123
chr1    2000    2001    rs456
chr2    5000    5001    rs789
```

各列の意味は以下のとおりです。

1. 染色体名
2. 開始位置（0 始まり）
3. 終了位置（0 始まり、この位置は含めません）
4. 名前または ID（任意ですが、変換後の追跡に役立ちます）

!!! warning "座標系に注意"
    BED 形式の座標は **0 始まり** です。VCF や要約統計量などに記載された **1 始まり** の座標は、あらかじめ変換してください。

    - 1 始まりの位置 `N` → BED の開始位置は `N-1`、終了位置は `N`

---


## よく使うオプション {#common-options}

```bash
liftOver -minMatch=0.95 input.bed chain_file.chain.gz output.bed unmapped.bed
```

- `-minMatch=0.95`　区間に必要な最小一致率（既定値は 0.95）
- `-multiple`　複数箇所へのマッピングを許可（既定では曖昧なマッピングを除外）

!!! example "実行例"
    SNP の位置を hg19 から hg38 に変換します。

    ```bash
    # Create input BED file (0-based)
    cat > snps_hg19.bed << EOF
    chr1    1000000    1000001    rs123
    chr1    2000000    2000001    rs456
    chr2    5000000    5000001    rs789
    EOF

    # Run liftover
    liftOver snps_hg19.bed hg19ToHg38.over.chain.gz snps_hg38.bed snps_unmapped.bed

    # Check results
    echo "Successfully lifted:"
    wc -l snps_hg38.bed

    echo "Failed:"
    wc -l snps_unmapped.bed
    ```

!!! example "実習例　BIM ファイルの 1 番染色体の座標を変換する"
    PLINK の BIM ファイルから 1 番染色体の座標を抽出し、hg19 から hg38 に変換します。

    ```bash
    # Extract chr1 positions from BIM file and convert to BED format
    # BIM format: chr variant_id genetic_distance position(1-based) allele1 allele2
    # BED format: chr start(0-based) end(0-based) variant_id

    awk '$1==1 {print "chr1\t" ($4-1) "\t" $4 "\t" $2}' \
        01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim \
        > chr1_hg19.bed

    # Run liftover
    liftOver chr1_hg19.bed hg19ToHg38.over.chain.gz chr1_hg38.bed chr1_unmapped.bed

    # Check results
    echo "Total input positions:"
    wc -l chr1_hg19.bed

    echo "Successfully lifted:"
    wc -l chr1_hg38.bed

    echo "Failed:"
    wc -l chr1_unmapped.bed

    # View first few successfully lifted positions
    echo "First 5 lifted positions:"
    head -5 chr1_hg38.bed
    ```

    ```
    ==========================================
    Liftover Example: chr1 from BIM file
    ==========================================

    Step 1: Extracting chr1 positions from BIM file...
      Input: ../01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
      Converting 1-based BIM coordinates to 0-based BED format...
      Extracted 97655 chr1 positions
      Output: chr1_hg19.bed

    Step 2: Running liftover (hg19 → hg38)...
      Chain file: hg19ToHg38.over.chain.gz
      This may take a few minutes...
    Reading liftover chains
    Mapping coordinates
      Liftover completed

    Step 3: Results summary
    ==========================================
    Total input positions:    97655
    Successfully lifted:      97526
    Success rate:             99.87%
    Failed:                   258

    First 5 failed positions:
      #Deleted in new
      chr1  1590525 1590526 1:1590526:G:C
      #Deleted in new
      chr1  1590574 1590575 1:1590575:G:A
      #Deleted in new
    ==========================================

    Step 4: Example lifted positions (first 5):
      Format: chr start(0-based) end(0-based) variant_id
      chr1  14929   14930   1:14930:A:G
      chr1  15773   15774   1:15774:G:A
      chr1  15776   15777   1:15777:A:G
      chr1  57291   57292   1:57292:C:T
      chr1  77873   77874   1:77874:G:A

    Output files:
      Input BED (hg19):     chr1_hg19.bed
      Output BED (hg38):    chr1_hg38.bed
      Unmapped positions:   chr1_unmapped.bed
    ```

    **ポイント**

    - BIM ファイルは **1 始まりの座標** を使うため、開始位置から 1 を引いて 0 始まりの BED 形式に変換します。
    - BED の終了位置には `position` を指定します。1 塩基の変異では開始位置に 1 を足した値です。
    - 変換後に追跡できるよう、2 列目の変異 ID を BED ファイルに残します。

    一連の変換を行うスクリプトは `liftover_chr1_example.sh` を参照してください。

---


## 出力ファイル {#output-files}

- **`output.bed`**　変換に成功した変換先アセンブリの座標が記録されます。
- **`unmapped.bed`**　変換できなかった座標とその理由（例　「No chain found」「Multiple mappings」）が記録されます。

---


## 注意点 {#tips}

- `unmapped.bed` を必ず確認し、変換できなかった位置とその理由を調べてください。
- 要約統計量では、座標変換の前に 1 始まりの位置を 0 始まりの BED 形式に変換します。
- 変換後は、後続解析で必要に応じて 1 始まりの座標に戻します。
- セントロメアやギャップ、重複領域などアセンブリ間の違いが原因で、一部の位置を変換できないことがあります。これは想定される挙動です。

---


## 参考文献 {#references}

- [UCSC LiftOver Tool](https://genome.ucsc.edu/cgi-bin/hgLiftOver)　ゲノムアセンブリ間で座標を変換するツールです。
- UCSC liftOver ツールの **ダウンロードとドキュメント**  
  http://hgdownload.soe.ucsc.edu/admin/exe/
- UCSC Genome Browser の **liftOver ツール**  
  https://genome.ucsc.edu/cgi-bin/hgLiftOver

## 訂正履歴 {#correction}

- **2026-12-21** リストが正しく表示されるよう Markdown の空行を調整しました。
