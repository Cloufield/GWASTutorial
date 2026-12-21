# R 基础 {#r-basics}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../75_R_basics/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


## 简介 {#introduction}

本节介绍处理基因组数据和开展全基因组关联研究（GWAS）所需的 R 编程基础。R 是一门功能强大的统计编程语言，广泛用于生物信息学、统计遗传学和数据分析。

如果你从未接触过编程，本教程将帮助你掌握用 R 处理基因组数据所需的基本概念。

!!! note "写给初学者"
    本教程无需任何编程基础。我们会从最基本的概念讲起，逐步深入到基因组数据分析中更复杂的内容。

!!! tip "为什么用 R 做基因组学分析？"
    - **统计功能强大**　R 专为统计分析而设计，内置丰富的统计函数。
    - **生态丰富**　通过 Bioconductor 和 CRAN 可获取数千个基因组学软件包。
    - **数据可视化**　绘图功能出色，包括 ggplot2 和 R 基础绘图系统。
    - **可复现性**　可以用 R Markdown 创建可复现的报告。
    - **社区活跃**　拥有庞大的生物信息学和统计学用户群体。
    - **GWAS 工具**　提供众多 GWAS 专用软件包。

---


**本页目录**

[TOC]

---


## 入门 {#getting-started}

---


### 安装 {#installation}

可以从 R 综合档案网（The Comprehensive R Archive Network，CRAN）安装 R，也可以使用软件包管理器安装。

!!! info "CRAN"
    [https://cran.r-project.org/](https://cran.r-project.org/)

!!! example "查看 R 版本"
    ```r
    > R.version.string
    [1] "R version 4.3.0 (2023-04-21)"
    ```

---


### 使用 conda 安装 R {#install-r-using-conda}

用 conda 管理 R 环境很方便。

!!! example "使用 conda 安装 R"
    ```bash
    conda install -c conda-forge r-base=4.x.x
    ```

---


### R 的集成开发环境 Posit（RStudio） {#ide-for-r-posit-rstudio}

Posit（原名 RStudio）提供的 RStudio 是最常用的 R 集成开发环境（Integrated Development Environment，IDE）之一。

!!! info "Posit (RStudio)"
    [https://posit.co/](https://posit.co/)

RStudio 提供以下功能。

- 语法高亮
- 集成帮助系统
- 软件包管理
- R Markdown 支持
- 调试工具
- Git 集成

---


### 运行 R 代码 {#running-r-code}

运行 R 代码有多种方式。

1. **R 交互式解释器（REPL）**　在终端输入 `R`。
2. **R 脚本**　将代码保存为 `.R` 文件，用 `Rscript script.R` 运行。
3. **RStudio**　使用集成控制台或运行脚本。
4. **R Markdown**　嵌入 R 代码，生成可复现的报告。

!!! example "R 交互式会话"
    ```r
    $ R
    
    R version 4.3.0 (2023-04-21) -- "Already Tomorrow"
    Copyright (C) 2023 The R Foundation for Statistical Computing
    ...
    
    > print("Hello, World!")
    [1] "Hello, World!"
    > q()  # or quit()
    ```

!!! example "R 脚本"
    创建文件 `hello.R`。
    ```r
    # hello.R
    print("Hello, World!")
    ```

    运行脚本。
    ```bash
    $ Rscript hello.R
    [1] "Hello, World!"
    ```

---


### 注释 {#comments}

注释可以帮助说明代码的用途。用 `#` 添加单行注释。

!!! example "R 中的注释"
    ```r
    # This is a comment
    x <- 5  # This is also a comment
    
    # Multi-line comments require # on each line
    # This is line 1 of a comment
    # This is line 2 of a comment
    ```

---


## 基本数据类型 {#basic-data-types}

R 提供多种原子（基本）数据类型，下面介绍最常用的几种。

---


### 数值 {#numbers}

R 支持整数和浮点数（numeric）。

!!! example "数值"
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


### 字符串（字符型） {#strings-characters}

字符串是由单引号或双引号括起来的字符序列。

!!! example "字符串"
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

!!! example "处理基因组序列"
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


### 逻辑值（布尔值） {#logical-booleans}

逻辑值表示真假，取值为 `TRUE` 或 `FALSE`（可简写为 `T` 或 `F`）。

!!! example "逻辑值"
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

!!! tip "TRUE/FALSE 和 T/F"
    虽然可以使用简写 `T` 和 `F`，但推荐写成 `TRUE` 和 `FALSE`，因为 `T` 和 `F` 可以作为变量被重新赋值。

---


## 变量和运算符 {#variables-and-operators}

---


### 变量 {#variables}

变量用于存储值。R 中使用 `<-` 或 `=` 赋值，推荐使用 `<-`。

!!! example "变量"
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

!!! tip "变量命名规范"
    - 使用小写字母搭配点号或下划线，如 `variant_id`、`p.value`。
    - 让名称体现含义，例如 `chr` 比 `c` 清楚，`p_value` 比 `p` 清楚。
    - 避开 R 关键字，如 `if`、`for`、`function`、`TRUE`、`FALSE` 等。

---


### 运算符 {#operators}

R 支持多种运算符。

!!! info "常用运算符"
    | 运算符 | 含义 | 示例 |
    |----------|-------------|---------|
    | `+` | 加 | `3 + 5` → `8` |
    | `-` | 减 | `10 - 3` → `7` |
    | `*` | 乘 | `4 * 5` → `20` |
    | `/` | 除 | `10 / 3` → `3.333...` |
    | `^` 或 `**` | 幂运算 | `2 ^ 3` → `8` |
    | `%%` | 取模（余数） | `10 %% 3` → `1` |
    | `%/%` | 整数除法 | `10 %/% 3` → `3` |
    | `==` | 等于 | `5 == 5` → `TRUE` |
    | `!=` | 不等于 | `5 != 3` → `TRUE` |
    | `<` | 小于 | `3 < 5` → `TRUE` |
    | `>` | 大于 | `5 > 3` → `TRUE` |
    | `<=` | 小于或等于 | `3 <= 3` → `TRUE` |
    | `>=` | 大于或等于 | `5 >= 3` → `TRUE` |
    | `&` | 逻辑与 | `TRUE & FALSE` → `FALSE` |
    | `\|` | 逻辑或 | `TRUE \| FALSE` → `TRUE` |
    | `!` | 逻辑非 | `!TRUE` → `FALSE` |

!!! example "运算符在基因组学中的应用"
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


## 数据结构 {#data-structures}

R 提供了几种组织数据的数据结构。

---


### 向量 {#vectors}

向量（vector）是一维数组，可以存储数值型、字符型或逻辑型数据。所有元素的类型必须相同。

!!! example "向量"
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

!!! example "用向量处理变异数据"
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


### 矩阵 {#matrices}

矩阵（matrix）是由行和列组成的二维数组。所有元素的类型必须相同。

!!! example "矩阵"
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

!!! example "基因型矩阵"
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


### 列表 {#lists}

列表（list）是一种特殊的向量，可以包含不同类型的元素，包括其他列表。

!!! example "列表"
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

!!! example "存储多个变异"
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


### 数据框 {#data-frames}

数据框（data frame）类似于表格（如 Excel 电子表格）。它是由等长向量组成的列表，各列可以采用不同的数据类型。

!!! example "数据框"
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

!!! example "处理 GWAS 汇总统计量"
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


## 选取子集 {#subsetting}

选取子集可以让你访问数据结构中的特定元素。

---


### 选取向量子集 {#vector-subsetting}

!!! example "选取向量子集"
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


### 选取矩阵子集 {#matrix-subsetting}

!!! example "选取矩阵子集"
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


### 选取数据框子集 {#data-frame-subsetting}

!!! example "选取数据框子集"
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

!!! example "筛选 GWAS 结果"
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


## 控制流程 {#control-flow}

流程控制语句可以让代码根据条件执行，或重复执行。

---


### 条件语句 {#conditional-statements}

使用 `if`、`else if` 和 `else` 根据条件执行代码。

!!! example "if 语句"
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

!!! example "用 ifelse() 进行向量化条件判断"
    ```r
    # ifelse() works on vectors
    p_values <- c(0.1, 0.05, 1e-8, 0.001)
    significance <- ifelse(p_values < 5e-8, "GWS", 
                          ifelse(p_values < 0.05, "Nominal", "NS"))
    # "NS" "Nominal" "GWS" "Nominal"
    ```

---


### 循环 {#loops}

循环可以重复执行代码。R 支持 `for` 和 `while` 循环。

!!! example "for 循环"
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

!!! example "while 循环"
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

!!! tip "R 中的向量化"
    R 专为向量化运算而设计。可以优先尝试用向量化函数代替循环。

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


## 函数 {#functions}

函数可以将代码组织成可重复使用的代码块。

!!! example "定义函数"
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

!!! example "带默认参数的函数"
    ```r
    check_significance <- function(p_value, threshold = 5e-8) {
        return(p_value < threshold)
    }
    
    # Use default threshold
    is_sig1 <- check_significance(1e-8)  # TRUE (uses 5e-8)
    
    # Use custom threshold
    is_sig2 <- check_significance(0.01, threshold = 0.05)  # TRUE
    ```

!!! example "基因组学相关函数"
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


## 文件输入与输出 {#file-inputoutput}

读写文件是处理基因组数据的必备技能。

!!! example "读取文件"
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

!!! example "写入文件"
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

!!! example "处理 GWAS 汇总统计量"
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

!!! tip "读取大文件"
    对于非常大的文件，可以考虑以下方法。

    - `data.table::fread()` 读取大文件的速度快得多。
    - `readr::read_tsv()` 属于 tidyverse，比基础 R 的读取函数更快。
    - 内存有限时可以分块读取。

---


## 使用软件包 {#working-with-packages}

丰富的软件包生态是 R 的一大优势。下面介绍基因组学中常用的一些软件包。

---


### 安装软件包 {#installing-packages}

!!! example "安装软件包"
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


### 加载软件包 {#loading-packages}

!!! example "加载软件包"
    ```r
    # Load a package
    library(ggplot2)
    
    # Or use package::function() without loading
    ggplot2::ggplot(data, aes(x = x, y = y))
    ```

---


### 实用的基因组学软件包 {#useful-packages-for-genomics}

!!! info "基因组学常用 R 包"
    | 软件包 | 用途 | 安装方式 |
    |---------|---------|--------------|
    | **data.table** | 快速处理数据 | `install.packages("data.table")` |
    | **dplyr** | 数据处理（tidyverse） | `install.packages("dplyr")` |
    | **ggplot2** | 数据可视化 | `install.packages("ggplot2")` |
    | **Bioconductor** | 基因组学软件包 | 参见 Bioconductor 网站 |
    | **GenomicRanges** | 基因组区间运算 | Bioconductor |
    | **VariantAnnotation** | VCF 文件处理 | Bioconductor |
    | **rtracklayer** | 导入和导出基因组数据 | Bioconductor |

!!! example "使用 dplyr 处理数据"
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


## 基因组学应用示例 {#examples-for-genomics}

下面通过几个实际例子，把上面学到的内容结合起来。

!!! example "解析和筛选 GWAS 结果"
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

!!! example "计算等位基因频率"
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

!!! example "为曼哈顿图准备数据"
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


## 统计函数 {#statistical-functions}

R 内置丰富的统计函数。

---


### 正态分布 {#normal-distribution}

!!! example "正态分布函数"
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


### 卡方分布 {#chi-square-distribution}

!!! example "卡方分布函数"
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


### 回归 {#regression}

!!! example "线性回归和逻辑回归"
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

!!! example "GWAS 关联检验"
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


## 良好实践 {#best-practices}

!!! tip "组织代码"
    - 为变量取有意义的名称。
    - 为复杂逻辑添加注释。
    - 将代码拆分成函数。
    - 让每个函数专注于一项任务。
    - 保持代码风格一致（可以考虑使用 `styler` 包）。

!!! tip "性能优化"
    - 优先使用向量化操作代替循环。
    - 用 `data.table` 或 `dplyr` 处理大型数据框。
    - 计算量大时可以考虑并行处理。
    - 分析代码运行性能，找出瓶颈。

!!! tip "可复现性"
    - 设置随机种子，如 `set.seed(123)`。
    - 用 `sessionInfo()` 记录软件包版本。
    - 考虑使用 `renv` 管理软件包。
    - 用 R Markdown 生成可复现的报告。

!!! tip "错误处理"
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


## 下一步 {#next-steps}

掌握 R 基础后，可以继续学习以下内容。

1. **学习 tidyverse**　用于数据处理的现代 R 包集合（dplyr、tidyr、ggplot2）。
2. **探索 Bioconductor**　了解基因组学专用软件包和工作流程。
3. **使用真实数据练习**　处理实际的 GWAS 汇总统计量。
4. **学习可视化**　用 ggplot2 绘制符合出版要求的图表。
5. **学习进阶主题**　如面向对象编程、软件包开发、Shiny 应用。

---


## 参考文献 {#references}

- **R 官方文档** https://www.r-project.org/
- Hadley Wickham 著，**R for Data Science** https://r4ds.hadley.nz/
- **Bioconductor** https://bioconductor.org/
- **CRAN** https://cran.r-project.org/
- **RStudio 速查表** https://posit.co/resources/cheatsheets/

## 更正记录 {#correction}

- **2026-12-21 · A63** 兼容染色体列的不同表头，并处理无效 P 值。
- **2026-12-21** 补充空行，确保 Markdown 正确渲染列表。
