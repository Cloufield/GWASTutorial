# R の基礎 {#r-basics}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../75_R_basics/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


## はじめに {#introduction}

この章では、ゲノムデータの処理や GWAS に必要な R プログラミングの基礎を学びます。R は統計解析に適した高機能なプログラミング言語で、バイオインフォマティクス、遺伝統計学、データ解析の分野で広く利用されています。

プログラミングが初めての方も、R でゲノムデータを扱うための基本的な考え方を学べます。

!!! note "初めての方へ"
    プログラミングの予備知識は必要ありません。基礎から始めて、ゲノムデータ解析に必要な少し複雑な概念へと段階的に進みます。

!!! tip "ゲノム解析に R を使う理由"
    - **統計解析機能**　統計解析のために設計されており、多くの統計関数が備わっています。
    - **豊富なパッケージ**　Bioconductor や CRAN から数千ものゲノム解析用パッケージを入手できます。
    - **データの可視化**　ggplot2 や R の標準描画機能で多彩な図を作成できます。
    - **再現性**　R Markdown で再現可能なレポートを作成できます。
    - **コミュニティ**　バイオインフォマティクスや統計学の分野に多くの利用者がいます。
    - **GWAS ツール**　GWAS 専用パッケージが多数あります。

---


**このページの目次**

[TOC]

---


## 準備 {#getting-started}

---


### インストール {#installation}

CRAN（The Comprehensive R Archive Network）またはパッケージマネージャーを使って R をインストールできます。

!!! info "CRAN"
    [https://cran.r-project.org/](https://cran.r-project.org/)

!!! example "R のバージョンを確認する"
    ```r
    > R.version.string
    [1] "R version 4.3.0 (2023-04-21)"
    ```

---


### conda を使った R のインストール {#install-r-using-conda}

R の環境を管理するには conda が便利です。

!!! example "conda で R をインストールする"
    ```bash
    conda install -c conda-forge r-base=4.x.x
    ```

---


### R の統合開発環境　Posit の RStudio {#ide-for-r-posit-rstudio}

Posit（旧社名 RStudio）が提供する RStudio は、R の統合開発環境（IDE）としてよく使われています。

!!! info "Posit (RStudio)"
    [https://posit.co/](https://posit.co/)

RStudio には次の機能があります。

- 構文の色分け
- 組み込みのヘルプ
- パッケージ管理
- R Markdown のサポート
- デバッグツール
- Git との連携

---


### R コードの実行 {#running-r-code}

R のコードを実行する方法はいくつかあります。

1. **対話型 R（REPL）**　ターミナルで `R` と入力します。
2. **R スクリプト**　コードを拡張子 `.R` のファイルに保存し、`Rscript script.R` で実行します。
3. **RStudio**　組み込みコンソールを使ったり、スクリプトを実行したりできます。
4. **R Markdown**　R コードを埋め込んで再現可能なレポートを作成します。

!!! example "R を対話的に実行する"
    ```r
    $ R
    
    R version 4.3.0 (2023-04-21) -- "Already Tomorrow"
    Copyright (C) 2023 The R Foundation for Statistical Computing
    ...
    
    > print("Hello, World!")
    [1] "Hello, World!"
    > q()  # or quit()
    ```

!!! example "R スクリプト"
    `hello.R` というファイルを作成します。
    ```r
    # hello.R
    print("Hello, World!")
    ```

    次のように実行します。
    ```bash
    $ Rscript hello.R
    [1] "Hello, World!"
    ```

---


### コメント {#comments}

コメントを使ってコードの説明を残せます。1 行のコメントには `#` を使います。

!!! example "R のコメント"
    ```r
    # This is a comment
    x <- 5  # This is also a comment
    
    # Multi-line comments require # on each line
    # This is line 1 of a comment
    # This is line 2 of a comment
    ```

---


## 基本データ型 {#basic-data-types}

R の基本的なデータ型（アトミック型）のうち、よく使うものを紹介します。

---


### 数値 {#numbers}

R では整数と浮動小数点数（numeric）を扱えます。

!!! example "数値"
    ```r
    # Numeric (floating-point)
    x <- 42
    y <- 3.14159
    height <- 175.5
    
    # Integer (specify with L)
    count <- 100L
    
    # Basic arithmetic
    sum_result <- 10 + 5        # 15
    product <- 3 * 4            # 12
    division <- 10 / 3          # 3.333...
    power <- 2 ^ 3              # 8 (or 2 ** 3)
    remainder <- 10 %% 3        # 1 (modulo)
    integer_division <- 10 %/% 3 # 3
    ```

---


### 文字列（character） {#strings-characters}

文字列は文字を並べたもので、シングルクォートまたはダブルクォートで囲みます。

!!! example "文字列"
    ```r
    # String creation
    name <- "Alice"
    chromosome <- 'chr1'
    variant_id <- "rs123456"
    
    # String operations
    full_name <- paste(name, "Smith")              # "Alice Smith"
    full_name2 <- paste(name, "Smith", sep = "")   # "AliceSmith"
    repeated <- paste(rep("AT", 3), collapse = "") # "ATATAT"
    length <- nchar(name)                          # 5
    
    # String functions
    text <- "  hello world  "
    trimws(text)                                    # "hello world"
    toupper(text)                                   # "  HELLO WORLD  "
    tolower(text)                                   # "  hello world  "
    
    # String formatting (using sprintf or paste)
    variant <- "rs123456"
    p_value <- 0.0001
    message <- paste("Variant", variant, "has p-value", p_value)
    # "Variant rs123456 has p-value 0.0001"
    
    # Or using sprintf
    message2 <- sprintf("Variant %s has p-value %.4f", variant, p_value)
    # "Variant rs123456 has p-value 0.0001"
    ```

!!! example "ゲノム配列を扱う"
    ```r
    # DNA sequence
    sequence <- "ATGCGATCG"
    sequence_length <- nchar(sequence)              # 9
    
    # Count GC content
    gc_count <- sum(strsplit(sequence, "")[[1]] %in% c("G", "C"))
    gc_content <- gc_count / sequence_length       # 0.444...
    
    # Using stringr package (if installed)
    # library(stringr)
    # gc_count <- str_count(sequence, "[GC]")
    ```

---


### 論理値（logical） {#logical-booleans}

論理値には `TRUE`（真）と `FALSE`（偽）があります。それぞれ `T` と `F` に省略できます。

!!! example "論理値"
    ```r
    is_significant <- TRUE
    is_rare <- FALSE
    
    # Logical operations
    result1 <- TRUE & FALSE    # FALSE (AND)
    result2 <- TRUE | FALSE    # TRUE (OR)
    result3 <- !TRUE           # FALSE (NOT)
    
    # Comparisons return logicals
    p_value <- 0.0001
    is_significant <- p_value < 0.05  # TRUE
    ```

!!! tip "TRUE/FALSE と T/F の違い"
    `T` と `F` は略記として使えますが、`TRUE` と `FALSE` と書くことをおすすめします。`T` と `F` は変数として上書きできてしまうためです。

---


## 変数と演算子 {#variables-and-operators}

---


### 変数 {#variables}

変数には値を格納できます。R では代入に `<-` または `=` を使います。通常は `<-` が推奨されます。

!!! example "変数"
    ```r
    # Variable assignment
    variant_id <- "rs123456"
    chromosome <- 1
    position <- 12345
    p_value <- 0.0001
    is_significant <- p_value < 5e-8
    
    # Variable names should be descriptive
    sample_size <- 10000
    allele_frequency <- 0.25
    effect_size <- 0.15
    
    # Check variable type
    class(variant_id)    # "character"
    class(chromosome)     # "numeric"
    class(is_significant) # "logical"
    ```

!!! tip "変数名の付け方"
    - `variant_id` や `p.value` のように、小文字の単語をアンダースコアやピリオドでつなぎます。
    - 意味の伝わる名前にします。例えば `chr` は `c` よりも、`p_value` は `p` よりもわかりやすい名前です。
    - `if`、`for`、`function`、`TRUE`、`FALSE` などの R の予約語は避けます。

---


### 演算子 {#operators}

R ではさまざまな演算子を使えます。

!!! info "よく使う演算子"
    | 演算子 | 意味 | 例 |
    |----------|-------------|---------|
    | `+` | 加算 | `3 + 5` → `8` |
    | `-` | 減算 | `10 - 3` → `7` |
    | `*` | 乗算 | `4 * 5` → `20` |
    | `/` | 除算 | `10 / 3` → `3.333...` |
    | `^` または `**` | べき乗 | `2 ^ 3` → `8` |
    | `%%` | 剰余 | `10 %% 3` → `1` |
    | `%/%` | 整数除算 | `10 %/% 3` → `3` |
    | `==` | 等しい | `5 == 5` → `TRUE` |
    | `!=` | 等しくない | `5 != 3` → `TRUE` |
    | `<` | 未満 | `3 < 5` → `TRUE` |
    | `>` | より大きい | `5 > 3` → `TRUE` |
    | `<=` | 以下 | `3 <= 3` → `TRUE` |
    | `>=` | 以上 | `5 >= 3` → `TRUE` |
    | `&` | 論理積 | `TRUE & FALSE` → `FALSE` |
    | `\|` | 論理和 | `TRUE \| FALSE` → `TRUE` |
    | `!` | 否定 | `!TRUE` → `FALSE` |

!!! example "ゲノム解析での演算子の使用例"
    ```r
    # Calculate odds ratio from beta
    beta <- 0.2
    odds_ratio <- exp(beta)  # e^beta
    
    # Check if variant passes QC filters
    maf <- 0.01
    call_rate <- 0.98
    hwe_p <- 0.001
    
    passes_qc <- (maf > 0.01) & (call_rate > 0.95) & (hwe_p > 0.0001)
    
    # Check genome-wide significance
    p_value <- 1e-8
    is_gws <- p_value < 5e-8  # TRUE
    ```

---


## データ構造 {#data-structures}

R にはデータを整理するためのデータ構造がいくつか用意されています。

---


### ベクトル {#vectors}

ベクトルは数値、文字列、論理値などを格納できる 1 次元の配列です。ここで扱うベクトルではすべての要素が同じ型になります。

!!! example "ベクトル"
    ```r
    # Create vectors using c() (combine)
    chromosomes <- c(1, 2, 3, 4, 5)
    variants <- c("rs123", "rs456", "rs789")
    p_values <- c(0.1, 0.05, 0.01, 0.001)
    logicals <- c(TRUE, FALSE, TRUE)
    
    # Create sequences
    numbers <- 1:10           # 1 2 3 4 5 6 7 8 9 10
    even <- seq(2, 10, by = 2) # 2 4 6 8 10
    
    # Vector operations
    length(chromosomes)        # 5
    sum(p_values)             # 0.161
    mean(p_values)            # 0.04025
    min(p_values)             # 0.001
    max(p_values)             # 0.1
    
    # Element-wise operations
    p_values * 2              # 0.2 0.1 0.02 0.002
    p_values + 0.01           # 0.11 0.06 0.02 0.011
    -log10(p_values)          # 1.0 1.301 2.0 3.0
    ```

!!! example "ベクトルで変異データを扱う"
    ```r
    # Store variant information
    variant_ids <- c("rs123456", "rs234567", "rs345678")
    chromosomes <- c(1, 1, 2)
    positions <- c(12345, 23456, 34567)
    p_values <- c(0.05, 1e-8, 0.001)
    
    # Find significant variants
    is_significant <- p_values < 5e-8
    sig_variants <- variant_ids[is_significant]
    
    # Count significant variants
    sum(is_significant)  # 1
    ```

---


### 行列 {#matrices}

行列は行と列を持つ 2 次元の配列です。すべての要素は同じ型になります。

!!! example "行列"
    ```r
    # Create a matrix
    mymatrix <- matrix(1:6, nrow = 2, ncol = 3)
    #      [,1] [,2] [,3]
    # [1,]    1    3    5
    # [2,]    2    4    6
    
    # Matrix properties
    ncol(mymatrix)        # 3 (number of columns)
    nrow(mymatrix)        # 2 (number of rows)
    dim(mymatrix)         # 2 3 (dimensions)
    length(mymatrix)      # 6 (total elements)
    
    # Matrix operations
    t(mymatrix)           # Transpose
    mymatrix * 2          # Element-wise multiplication
    mymatrix %*% t(mymatrix)  # Matrix multiplication
    ```

!!! example "遺伝子型行列"
    ```r
    # Create a simple genotype matrix (samples x variants)
    # 0 = homozygous reference, 1 = heterozygous, 2 = homozygous alternate
    genotypes <- matrix(c(0, 1, 2, 1, 0, 1, 2, 1, 0), nrow = 3, ncol = 3)
    rownames(genotypes) <- c("Sample1", "Sample2", "Sample3")
    colnames(genotypes) <- c("rs123", "rs456", "rs789")
    
    # Calculate allele frequencies
    colMeans(genotypes) / 2  # Allele frequency for alternate allele
    ```

---


### リスト {#lists}

リストは異なる型の要素を格納できる特殊なベクトルです。リストの中に別のリストを入れることもできます。

!!! example "リスト"
    ```r
    # Create a list
    mylist <- list(1, 0.02, "a", FALSE, c(1, 2, 3), matrix(1:6, nrow = 2, ncol = 3))
    
    # Named list
    variant_info <- list(
        rsid = "rs123456",
        chromosome = 1,
        position = 12345,
        p_value = 0.0001,
        effect_size = 0.15
    )
    
    # Access elements
    variant_info$rsid           # "rs123456"
    variant_info[["chromosome"]] # 1
    variant_info[[1]]           # "rs123456" (by position)
    
    # Add elements
    variant_info$maf <- 0.25
    ```

!!! example "複数の変異を格納する"
    ```r
    # List of variant information
    variants <- list(
        rs123456 = list(chr = 1, pos = 12345, p = 1e-8, beta = 0.15),
        rs234567 = list(chr = 2, pos = 23456, p = 0.05, beta = 0.08)
    )
    
    # Access nested list
    variants$rs123456$chr  # 1
    variants$rs123456$p    # 1e-8
    ```

---


### データフレーム {#data-frames}

データフレームは Excel のワークシートに似た表形式のデータ構造です。長さの等しいベクトルのリストで、列ごとに異なる型を使えます。

!!! example "データフレーム"
    ```r
    # Create a data frame
    df <- data.frame(
        rsid = c("rs123", "rs456", "rs789"),
        chromosome = c(1, 1, 2),
        position = c(12345, 23456, 34567),
        p_value = c(0.05, 1e-8, 0.001),
        stringsAsFactors = FALSE  # Important: keep strings as character
    )
    
    # View data frame
    df
    #    rsid chromosome position   p_value
    # 1 rs123          1    12345 5.00e-02
    # 2 rs456          1    23456 1.00e-08
    # 3 rs789          2    34567 1.00e-03
    
    # Data frame properties
    nrow(df)           # 3 (number of rows)
    ncol(df)           # 4 (number of columns)
    dim(df)            # 3 4
    names(df)          # "rsid" "chromosome" "position" "p_value"
    str(df)            # Structure of data frame
    summary(df)        # Summary statistics
    ```

!!! example "GWAS の要約統計量を扱う"
    ```r
    # Create a data frame with GWAS results
    gwas_results <- data.frame(
        rsid = c("rs123456", "rs234567", "rs345678"),
        chr = c(1, 1, 2),
        pos = c(12345, 23456, 34567),
        ref = c("A", "G", "T"),
        alt = c("G", "A", "C"),
        beta = c(0.15, 0.08, -0.12),
        se = c(0.03, 0.02, 0.04),
        p = c(1e-8, 0.05, 0.001),
        stringsAsFactors = FALSE
    )
    
    # Add calculated columns
    gwas_results$or <- exp(gwas_results$beta)  # Odds ratio
    gwas_results$mlog10p <- -log10(gwas_results$p)  # -log10(p)
    
    # Filter for significant variants
    significant <- gwas_results[gwas_results$p < 5e-8, ]
    ```

---


## データの一部を取り出す {#subsetting}

データ構造から必要な要素だけを取り出す操作をサブセッティングと呼びます。

---


### ベクトルからの抽出 {#vector-subsetting}

!!! example "ベクトルから要素を取り出す"
    ```r
    myvector <- c(1, 2, 3, 4, 5)
    
    myvector[1]        # 1 (R uses 1-based indexing!)
    myvector[1:3]      # 1 2 3
    myvector[c(1, 3, 5)]  # 1 3 5
    myvector[-1]      # 2 3 4 5 (exclude first element)
    myvector[-c(1, 2)] # 3 4 5
    
    # Logical indexing
    myvector[myvector > 3]  # 4 5
    myvector[myvector %% 2 == 0]  # 2 4 (even numbers)
    ```

---


### 行列からの抽出 {#matrix-subsetting}

!!! example "行列から要素を取り出す"
    ```r
    mymatrix <- matrix(1:6, nrow = 2, ncol = 3)
    #      [,1] [,2] [,3]
    # [1,]    1    3    5
    # [2,]    2    4    6
    
    mymatrix[1, 2]     # 3 (row 1, column 2)
    mymatrix[1, ]     # 1 3 5 (entire first row)
    mymatrix[, 2]      # 3 4 (entire second column)
    mymatrix[1:2, 2:3] # Submatrix
    mymatrix[, -1]     # All rows, exclude first column
    ```

---


### データフレームからの抽出 {#data-frame-subsetting}

!!! example "データフレームから要素を取り出す"
    ```r
    df <- data.frame(
        rsid = c("rs123", "rs456", "rs789"),
        chr = c(1, 1, 2),
        p = c(0.05, 1e-8, 0.001),
        stringsAsFactors = FALSE
    )
    
    # Access columns
    df$rsid            # "rs123" "rs456" "rs789"
    df[["rsid"]]       # Same as above
    df[, "rsid"]       # Same as above
    df["rsid"]         # Returns data frame with one column
    
    # Access rows
    df[1, ]            # First row
    df[1:2, ]          # First two rows
    
    # Access specific cell
    df[1, "rsid"]      # "rs123"
    df[1, 1]           # "rs123"
    
    # Multiple columns
    df[, c("rsid", "p")]
    
    # Logical subsetting (filtering)
    df[df$p < 0.05, ]  # Rows where p < 0.05
    df[df$chr == 1, ]  # Rows where chromosome is 1
    df[df$p < 5e-8 & df$chr == 1, ]  # Multiple conditions
    ```

!!! example "GWAS の結果を絞り込む"
    ```r
    # Filter for genome-wide significant variants
    gws <- df[df$p < 5e-8, ]
    
    # Filter for chromosome 1
    chr1_variants <- df[df$chr == 1, ]
    
    # Filter with multiple conditions
    filtered <- df[df$p < 0.05 & df$chr == 1, ]
    
    # Order by p-value
    df_ordered <- df[order(df$p), ]
    
    # Top 10 most significant
    top10 <- head(df_ordered, 10)
    ```

---


## 処理の流れの制御 {#control-flow}

制御文を使うと、条件に応じて処理を分けたり、同じ処理を繰り返したりできます。

---


### 条件分岐 {#conditional-statements}

条件に応じて処理を分けるには、`if`、`else if`、`else` を使います。

!!! example "if 文"
    ```r
    # Basic if statement
    p_value <- 0.0001
    
    if (p_value < 5e-8) {
        print("Genome-wide significant!")
    } else if (p_value < 0.05) {
        print("Nominally significant")
    } else {
        print("Not significant")
    }
    
    # Multiple conditions
    maf <- 0.01
    call_rate <- 0.98
    
    if (maf > 0.01 & call_rate > 0.95) {
        print("Passes QC")
    } else {
        print("Fails QC")
    }
    ```

!!! example "ifelse() でベクトルの各要素に条件分岐を適用する"
    ```r
    # ifelse() works on vectors
    p_values <- c(0.1, 0.05, 1e-8, 0.001)
    significance <- ifelse(p_values < 5e-8, "GWS", 
                          ifelse(p_values < 0.05, "Nominal", "NS"))
    # "NS" "Nominal" "GWS" "Nominal"
    ```

---


### ループ {#loops}

ループは同じ処理を繰り返すために使います。R には `for` ループと `while` ループがあります。

!!! example "for ループ"
    ```r
    # Iterate over a vector
    chromosomes <- c(1, 2, 3, 4, 5)
    for (chr in chromosomes) {
        print(paste("Processing chromosome", chr))
    }
    
    # Iterate with index
    variants <- c("rs123", "rs456", "rs789")
    for (i in 1:length(variants)) {
        print(paste("Index", i, ":", variants[i]))
    }
    
    # Iterate over data frame rows (usually not recommended - use vectorized operations)
    df <- data.frame(rsid = c("rs123", "rs456"), p = c(0.05, 1e-8))
    for (i in 1:nrow(df)) {
        if (df$p[i] < 5e-8) {
            print(paste(df$rsid[i], "is significant"))
        }
    }
    ```

!!! example "while ループ"
    ```r
    # While loop
    count <- 0
    while (count < 5) {
        print(count)
        count <- count + 1
    }
    
    # Process until condition is met
    p_value <- 1.0
    iterations <- 0
    while (p_value > 0.05 & iterations < 100) {
        # Some calculation that updates p_value
        p_value <- p_value * 0.9
        iterations <- iterations + 1
    }
    ```

!!! tip "R のベクトル化"
    R はベクトル演算を前提として設計されています。ループで書いていた処理を、ベクトルをまとめて扱える関数で試してみましょう。

    ```r
    # Instead of this (slow):
    result <- numeric(length(p_values))
    for (i in 1:length(p_values)) {
        result[i] <- -log10(p_values[i])
    }
    
    # Do this (fast):
    result <- -log10(p_values)
    ```

---


## 関数 {#functions}

関数を使うと、コードを再利用できる単位にまとめられます。

!!! example "関数の定義"
    ```r
    # Simple function
    greet <- function(name) {
        return(paste("Hello,", name, "!"))
    }
    
    result <- greet("Alice")
    print(result)  # "Hello, Alice !"
    
    # Function with multiple parameters
    calculate_odds_ratio <- function(beta) {
        return(exp(beta))
    }
    
    or_value <- calculate_odds_ratio(0.2)
    print(or_value)  # ~1.22
    ```

!!! example "引数に既定値を設定した関数"
    ```r
    check_significance <- function(p_value, threshold = 5e-8) {
        return(p_value < threshold)
    }
    
    # Use default threshold
    is_sig1 <- check_significance(1e-8)  # TRUE (uses 5e-8)
    
    # Use custom threshold
    is_sig2 <- check_significance(0.01, threshold = 0.05)  # TRUE
    ```

!!! example "ゲノム解析に使う関数"
    ```r
    # Calculate GC content
    calculate_gc_content <- function(sequence) {
        sequence <- toupper(sequence)
        bases <- strsplit(sequence, "")[[1]]
        gc_count <- sum(bases %in% c("G", "C"))
        return(gc_count / nchar(sequence))
    }
    
    # Filter variants
    filter_variants <- function(variants, min_maf = 0.01, max_p = 0.05) {
        filtered <- variants[variants$maf >= min_maf & variants$p <= max_p, ]
        return(filtered)
    }
    
    # Usage
    seq <- "ATGCGATCG"
    gc <- calculate_gc_content(seq)
    print(paste("GC content:", round(gc * 100, 2), "%"))  # "GC content: 44.44 %"
    
    variants <- data.frame(
        rsid = c("rs123", "rs456", "rs789"),
        maf = c(0.05, 0.005, 0.02),
        p = c(0.01, 0.03, 0.1),
        stringsAsFactors = FALSE
    )
    filtered <- filter_variants(variants, min_maf = 0.01, max_p = 0.05)
    print(filtered$rsid)  # "rs123"
    ```

---


## ファイルの入出力 {#file-inputoutput}

ゲノムデータを扱うには、ファイルの読み書きが欠かせません。

!!! example "ファイルの読み込み"
    ```r
    # Read tab-separated file
    data <- read.table("variants.txt", header = TRUE, sep = "\t", stringsAsFactors = FALSE)
    
    # Read comma-separated file
    data <- read.csv("variants.csv", stringsAsFactors = FALSE)
    
    # Read with more control
    data <- read.table("sumstats.txt", 
                      header = TRUE,
                      sep = "\t",
                      stringsAsFactors = FALSE,
                      na.strings = c("NA", ".", ""))
    ```

!!! example "ファイルへの書き込み"
    ```r
    # Write tab-separated file
    write.table(data, "output.txt", sep = "\t", row.names = FALSE, quote = FALSE)
    
    # Write comma-separated file
    write.csv(data, "output.csv", row.names = FALSE)
    
    # Write with more control
    write.table(data, "output.txt",
               sep = "\t",
               row.names = FALSE,
               col.names = TRUE,
               quote = FALSE)
    ```

!!! example "GWAS の要約統計量の処理"
    ```r
    # Read sumstats file
    sumstats <- read.table("sumstats.txt", 
                          header = TRUE,
                          sep = "\t",
                          stringsAsFactors = FALSE)
    
    # Filter for significant variants
    significant <- sumstats[sumstats$P < 5e-8, ]
    
    # Add calculated column
    significant$MLOG10P <- -log10(significant$P)
    
    # Write results
    write.table(significant, 
               "significant_variants.txt",
               sep = "\t",
               row.names = FALSE,
               quote = FALSE)
    ```

!!! tip "大きなファイルを読み込む"
    ファイルが非常に大きい場合は、次の方法を検討してください。

    - `data.table::fread()` は大きなファイルを高速に読み込めます。
    - `readr::read_tsv()` は tidyverse の一部で、R 標準の関数よりも高速です。
    - メモリが限られている場合はファイルを分割して読み込みます。

---


## パッケージの利用 {#working-with-packages}

R の強みはパッケージが充実していることです。ゲノム解析に役立つ主なパッケージを紹介します。

---


### パッケージのインストール {#installing-packages}

!!! example "パッケージをインストールする"
    ```r
    # Install from CRAN
    install.packages("ggplot2")
    
    # Install from Bioconductor (for genomics)
    if (!require("BiocManager", quietly = TRUE))
        install.packages("BiocManager")
    BiocManager::install("GenomicRanges")
    
    # Install from GitHub
    # install.packages("devtools")
    # devtools::install_github("user/package")
    ```

---


### パッケージの読み込み {#loading-packages}

!!! example "パッケージを読み込む"
    ```r
    # Load a package
    library(ggplot2)
    
    # Or use package::function() without loading
    ggplot2::ggplot(data, aes(x = x, y = y))
    ```

---


### ゲノム解析に便利なパッケージ {#useful-packages-for-genomics}

!!! info "ゲノム解析でよく使う R パッケージ"
    | パッケージ | 用途 | インストール方法 |
    |---------|---------|--------------|
    | **data.table** | 高速なデータ加工 | `install.packages("data.table")` |
    | **dplyr** | データ加工（tidyverse） | `install.packages("dplyr")` |
    | **ggplot2** | データの可視化 | `install.packages("ggplot2")` |
    | **Bioconductor** | ゲノム解析用パッケージの提供 | Bioconductor のウェブサイトを参照 |
    | **GenomicRanges** | ゲノム区間の操作 | Bioconductor |
    | **VariantAnnotation** | VCF ファイルの処理 | Bioconductor |
    | **rtracklayer** | ゲノムデータの入出力 | Bioconductor |

!!! example "dplyr によるデータ加工"
    ```r
    library(dplyr)
    
    # Read data
    sumstats <- read.table("sumstats.txt", header = TRUE, sep = "\t", stringsAsFactors = FALSE)
    
    # Filter, mutate, and arrange
    results <- sumstats %>%
        filter(P < 5e-8) %>%
        mutate(MLOG10P = -log10(P)) %>%
        arrange(P) %>%
        select(RSID, CHR, POS, P, MLOG10P)
    
    # Group by chromosome and summarize
    by_chr <- sumstats %>%
        group_by(CHR) %>%
        summarize(
            n_variants = n(),
            n_significant = sum(P < 5e-8),
            mean_p = mean(P)
        )
    ```

---


## ゲノム解析の実例 {#examples-for-genomics}

これまでに学んだ内容を組み合わせた実践例を紹介します。

!!! example "GWAS の結果を読み込んで絞り込む"
    ```r
    # Function to process GWAS summary statistics
    process_gwas_results <- function(filename, p_threshold = 5e-8) {
        data <- read.delim(filename, comment.char = "", check.names = FALSE,
                           stringsAsFactors = FALSE)
        names(data) <- sub("^#", "", names(data))
        chr <- intersect(c("CHROM", "CHR"), names(data))
        stopifnot(length(chr) == 1, "P" %in% names(data))
        data$CHR <- data[[chr]]
        data$P <- suppressWarnings(as.numeric(data$P))
        input_n <- nrow(data)
        data <- subset(data, is.finite(P) & P >= 0 & P <= 1)
        significant <- data[data$P < p_threshold, , drop = FALSE]
        significant$MLOG10P <- -log10(significant$P)  # P = 0 gives Inf
        # total counts only rows with valid P
        
        # Summary statistics
        results <- list(
            total = nrow(data), invalid_p = input_n - nrow(data),
            significant = nrow(significant),
            by_chromosome = table(significant$CHR)
        )
        
        return(list(data = significant, summary = results))
    }
    
    # Usage
    gwas_output <- process_gwas_results("02_Linux_basics/sumstats.txt")  # from repository root
    print(gwas_output$summary)
    ```

!!! example "アレル頻度を計算する"
    ```r
    # Calculate minor allele frequency from genotype counts
    calculate_maf <- function(genotype_counts) {
        # genotype_counts should be a named vector: c(AA = 100, Aa = 50, aa = 10)
        total <- sum(genotype_counts)
        if (total == 0) return(0.0)
        
        # Count alleles
        a_count <- 2 * genotype_counts["AA"] + genotype_counts["Aa"]
        total_alleles <- 2 * total
        
        maf <- a_count / total_alleles
        # Return the minor (less frequent) allele frequency
        return(min(maf, 1 - maf))
    }
    
    # Example usage
    counts <- c(AA = 100, Aa = 50, aa = 10)
    maf <- calculate_maf(counts)
    print(paste("Minor allele frequency:", round(maf, 3)))
    ```

!!! example "マンハッタンプロット用のデータを準備する"
    ```r
    # Prepare data for Manhattan plot
    prepare_manhattan_data <- function(sumstats) {
        # Add -log10(p)
        sumstats$MLOG10P <- -log10(sumstats$P)
        
        # Calculate cumulative positions for plotting
        sumstats <- sumstats[order(sumstats$CHR, sumstats$POS), ]
        
        cumulative_pos <- 0
        chr_breaks <- numeric()
        
        for (chr in unique(sumstats$CHR)) {
            chr_data <- sumstats[sumstats$CHR == chr, ]
            max_pos <- max(chr_data$POS)
            
            sumstats$cumulative_pos[sumstats$CHR == chr] <- 
                cumulative_pos + sumstats$POS[sumstats$CHR == chr]
            
            cumulative_pos <- cumulative_pos + max_pos
            chr_breaks <- c(chr_breaks, cumulative_pos)
        }
        
        return(sumstats)
    }
    ```

---


## 統計関数 {#statistical-functions}

R には多くの統計関数が組み込まれています。

---


### 正規分布 {#normal-distribution}

!!! example "正規分布に関する関数"
    ```r
    # Probability density function
    dnorm(1.96)                    # 0.05844094
    
    # Cumulative distribution function
    pnorm(1.96)                     # 0.9750021
    pnorm(1.96, lower.tail = FALSE)  # 0.0249979
    
    # Quantile function
    qnorm(0.975)                    # 1.959964
    
    # Generate random values
    rnorm(10, mean = 0, sd = 1)
    ```

---


### カイ二乗分布 {#chi-square-distribution}

!!! example "カイ二乗分布に関する関数"
    ```r
    # Probability density function
    dchisq(5, df = 3)
    
    # Cumulative distribution function
    pchisq(5, df = 3)
    
    # Quantile function
    qchisq(0.95, df = 3)
    
    # Generate random values
    rchisq(10, df = 3)
    ```

---


### 回帰分析 {#regression}

!!! example "線形回帰とロジスティック回帰"
    ```r
    # Linear regression
    # y ~ x1 + x2 means: y is modeled as a function of x1 and x2
    model <- lm(formula = phenotype ~ genotype + age + sex, data = mydata)
    
    # View results
    summary(model)
    coefficients(model)
    
    # Logistic regression
    logistic_model <- glm(formula = disease ~ genotype + age + sex,
                         family = binomial(link = "logit"),
                         data = mydata)
    
    summary(logistic_model)
    ```

!!! example "GWAS の関連検定"
    ```r
    # Simple GWAS association test
    # Assuming you have phenotype and genotype data
    perform_gwas <- function(phenotype, genotype, covariates = NULL) {
        if (is.null(covariates)) {
            model <- lm(phenotype ~ genotype)
        } else {
            # Include covariates
            formula_str <- "phenotype ~ genotype"
            for (cov in names(covariates)) {
                formula_str <- paste(formula_str, "+", cov)
            }
            model <- lm(as.formula(formula_str), 
                       data = cbind(phenotype, genotype, covariates))
        }
        
        results <- summary(model)$coefficients
        return(list(
            beta = results["genotype", "Estimate"],
            se = results["genotype", "Std. Error"],
            p = results["genotype", "Pr(>|t|)"]
        ))
    }
    ```

---


## 実践のポイント {#best-practices}

!!! tip "コードの整理"
    - 意味が伝わる変数名を付けます。
    - 複雑な処理にはコメントを添えます。
    - コードを関数に分けます。
    - 1 つの関数は 1 つの役割に絞ります。
    - 書き方を統一します（`styler` パッケージが便利です）。

!!! tip "処理の効率化"
    - ベクトル化できる演算ではループを避けます。
    - 大きなデータフレームには `data.table` や `dplyr` を使います。
    - 計算負荷が高い場合は並列処理を検討します。
    - プロファイリングで処理に時間のかかる箇所を特定します。

!!! tip "再現性"
    - `set.seed(123)` で乱数のシードを設定します。
    - `sessionInfo()` でパッケージのバージョンを記録します。
    - `renv` によるパッケージ管理を検討します。
    - R Markdown で再現可能なレポートを作成します。

!!! tip "エラー処理"
    ```r
    # Use tryCatch for error handling
    result <- tryCatch({
        read.table("file.txt", header = TRUE)
    }, error = function(e) {
        print(paste("Error reading file:", e$message))
        return(NULL)
    })
    ```

---


## 次のステップ {#next-steps}

R の基礎を理解したら、次の課題に取り組んでみましょう。

1. **tidyverse を学ぶ**　dplyr、tidyr、ggplot2 など、データ加工や可視化に使う R パッケージ群です。
2. **Bioconductor を試す**　ゲノム解析専用のパッケージや解析の流れを学びます。
3. **実データで練習する**　実際の GWAS の要約統計量を扱ってみましょう。
4. **可視化を学ぶ**　ggplot2 を使って論文に掲載できる質の図を作成します。
5. **発展的な内容を学ぶ**　オブジェクト指向プログラミング、パッケージ開発、Shiny アプリなどを学びます。

---


## 参考文献 {#references}

- **R 公式ドキュメント**　https://www.r-project.org/
- **R for Data Science**（Hadley Wickham 著） https://r4ds.hadley.nz/
- **Bioconductor**: https://bioconductor.org/
- **CRAN**: https://cran.r-project.org/
- **RStudio 早見表**　https://posit.co/resources/cheatsheets/

## 訂正履歴 {#correction}

- **2026-12-21 · A63** 染色体を表す列の別名と無効な P 値に対応しました。
- **2026-12-21** リストが正しく表示されるよう Markdown の空行を調整しました。
