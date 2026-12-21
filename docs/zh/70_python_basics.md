# Python 基础 {#python-basics}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../70_python_basics/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


## 简介 {#introduction}

本节介绍处理基因组数据和开展全基因组关联研究（GWAS）所需的 Python 编程基础。Python 是一门用途广泛的高级编程语言，常用于生物信息学、数据科学和统计遗传学。

如果你从未接触过编程，本教程将帮助你掌握用 Python 处理基因组数据所需的基本概念。

!!! note "写给初学者"
    本教程无需任何编程基础。我们会从最基本的概念讲起，逐步深入到基因组数据分析中更复杂的内容。

!!! tip "为什么用 Python 做基因组学分析？"
    - **易读易写**　Python 代码容易读懂，也容易编写。
    - **生态丰富**　有大量数据分析库可用，如 pandas、numpy、scipy。
    - **生物信息学工具**　许多基因组学工具提供 Python 接口。
    - **易于集成**　能与命令行工具及其他语言配合使用。
    - **社区活跃**　用户众多，文档丰富。

---


**本页目录**

[TOC]

---


## 入门 {#getting-started}

---


### 安装 {#installation}

Linux 和 Mac 系统通常预装了 Python。可以用以下命令检查是否已安装。

!!! example "查看 Python 版本"
    ```bash
    $ python --version
    Python 3.9.5
    
    # Or try python3
    $ python3 --version
    Python 3.9.5
    ```

!!! tip "Python 2 和 Python 3"
    Python 2 已停止维护。请使用 Python 3（推荐 3.9 或更高版本）。多数系统通过 `python3` 命令启动 Python 3。

---


### 运行 Python 代码 {#running-python-code}

运行 Python 代码有多种方式。

1. **Python 交互式解释器（REPL）**　在终端输入 `python` 或 `python3`。
2. **Python 脚本**　将代码保存为 `.py` 文件，用 `python script.py` 运行。
3. **Jupyter 笔记本**　用于数据分析的交互式环境。

!!! example "Python 交互式会话"
    ```python
    $ python3
    Python 3.9.5 (default, ...)
    Type "help", "copyright", "credits" or "license" for more information.
    >>> print("Hello, World!")
    Hello, World!
    >>> exit()
    ```

!!! example "Python 脚本"
    创建文件 `hello.py`。
    ```python
    # hello.py
    print("Hello, World!")
    ```

    运行脚本。
    ```bash
    $ python3 hello.py
    Hello, World!
    ```

---


### 注释 {#comments}

注释可以帮助说明代码的用途。用 `#` 添加单行注释。

!!! example "Python 中的注释"
    ```python
    # This is a comment
    print("Hello")  # This is also a comment
    
    """
    This is a multi-line comment
    (actually a docstring)
    """
    ```

---


## 基本数据类型 {#basic-data-types}

Python 内置多种数据类型，下面介绍最常用的几种。

---


### 数值 {#numbers}

Python 支持整数和浮点数。

!!! example "数值"
    ```python
    # Integers
    x = 42
    y = -10
    
    # Floating-point numbers
    pi = 3.14159
    height = 175.5
    
    # Basic arithmetic
    sum_result = 10 + 5        # 15
    product = 3 * 4            # 12
    division = 10 / 3          # 3.333...
    floor_division = 10 // 3   # 3 (integer division)
    remainder = 10 % 3         # 1 (modulo)
    power = 2 ** 3             # 8 (2 to the power of 3)
    ```

---


### 字符串 {#strings}

字符串是由单引号或双引号括起来的字符序列。

!!! example "字符串"
    ```python
    # String creation
    name = "Alice"
    chromosome = 'chr1'
    variant_id = "rs123456"
    
    # String operations
    full_name = name + " Smith"           # Concatenation: "Alice Smith"
    repeated = "AT" * 3                    # "ATATAT"
    length = len(name)                     # 5
    
    # String methods
    text = "  hello world  "
    text.strip()                           # "hello world" (remove whitespace)
    text.upper()                           # "  HELLO WORLD  "
    text.lower()                           # "  hello world  "
    text.replace("world", "Python")        # "  hello Python  "
    
    # String formatting (f-strings, Python 3.6+)
    variant = "rs123456"
    p_value = 0.0001
    message = f"Variant {variant} has p-value {p_value}"
    # "Variant rs123456 has p-value 0.0001"
    ```

!!! example "处理基因组序列"
    ```python
    # DNA sequence
    sequence = "ATGCGATCG"
    sequence_length = len(sequence)       # 9
    gc_count = sequence.count("G") + sequence.count("C")  # 4
    gc_content = gc_count / sequence_length  # 0.444...
    
    # Reverse complement (simple example)
    complement = sequence.replace("A", "t").replace("T", "a").replace("G", "c").replace("C", "g")
    reverse_complement = complement.upper()[::-1]
    ```

---


### 布尔值 {#booleans}

布尔值表示真假，取值为 `True` 或 `False`。

!!! example "布尔值"
    ```python
    is_significant = True
    is_rare = False
    
    # Boolean operations
    result1 = True and False    # False
    result2 = True or False     # True
    result3 = not True          # False
    
    # Comparisons return booleans
    p_value = 0.0001
    is_significant = p_value < 0.05  # True
    ```

---


## 变量和运算符 {#variables-and-operators}

---


### 变量 {#variables}

变量用于存储值。在 Python 中，无需声明变量的类型。

!!! example "变量"
    ```python
    # Variable assignment
    variant_id = "rs123456"
    chromosome = 1
    position = 12345
    p_value = 0.0001
    is_significant = p_value < 5e-8
    
    # Variable names should be descriptive
    sample_size = 10000
    allele_frequency = 0.25
    effect_size = 0.15
    ```

!!! tip "变量命名规范"
    - 使用小写字母和下划线，如 `variant_id`、`p_value`。
    - 让名称体现含义，例如 `chr` 比 `c` 清楚，`p_value` 比 `p` 清楚。
    - 避开 Python 关键字，如 `if`、`for`、`def`、`class` 等。

---


### 运算符 {#operators}

Python 支持多种运算符。

!!! info "常用运算符"
    | 运算符 | 含义 | 示例 |
    |----------|-------------|---------|
    | `+` | 加 | `3 + 5` → `8` |
    | `-` | 减 | `10 - 3` → `7` |
    | `*` | 乘 | `4 * 5` → `20` |
    | `/` | 除 | `10 / 3` → `3.333...` |
    | `//` | 向下取整除法 | `10 // 3` → `3` |
    | `%` | 取模（余数） | `10 % 3` → `1` |
    | `**` | 幂运算 | `2 ** 3` → `8` |
    | `==` | 等于 | `5 == 5` → `True` |
    | `!=` | 不等于 | `5 != 3` → `True` |
    | `<` | 小于 | `3 < 5` → `True` |
    | `>` | 大于 | `5 > 3` → `True` |
    | `<=` | 小于或等于 | `3 <= 3` → `True` |
    | `>=` | 大于或等于 | `5 >= 3` → `True` |
    | `and` | 逻辑与 | `True and False` → `False` |
    | `or` | 逻辑或 | `True or False` → `True` |
    | `not` | 逻辑非 | `not True` → `False` |

!!! example "运算符在基因组学中的应用"
    ```python
    # Calculate odds ratio from beta
    beta = 0.2
    odds_ratio = 2.718 ** beta  # e^beta
    
    # Check if variant passes QC filters
    maf = 0.01
    call_rate = 0.98
    hwe_p = 0.001
    
    passes_qc = (maf > 0.01) and (call_rate > 0.95) and (hwe_p > 0.0001)
    
    # Check genome-wide significance
    p_value = 1e-8
    is_gws = p_value < 5e-8  # True
    ```

---


## 数据结构 {#data-structures}

Python 提供了几种用于组织数据的内置数据结构。

---


### 列表 {#lists}

列表（list）是由一系列元素组成的有序可变序列。

!!! example "列表"
    ```python
    # Create a list
    chromosomes = [1, 2, 3, 4, 5]
    variants = ["rs123", "rs456", "rs789"]
    mixed = [1, "rs123", 0.05, True]
    
    # Access elements (indexing starts at 0)
    first_chr = chromosomes[0]        # 1
    last_variant = variants[-1]        # "rs789" (negative index from end)
    
    # Modify elements
    variants[0] = "rs111"             # Change first element
    
    # List operations
    len(chromosomes)                   # 5
    chromosomes.append(6)              # Add element: [1, 2, 3, 4, 5, 6]
    chromosomes.extend([7, 8])        # Add multiple: [1, 2, 3, 4, 5, 6, 7, 8]
    
    # Slicing
    first_three = chromosomes[0:3]     # [1, 2, 3]
    last_two = chromosomes[-2:]       # [7, 8]
    
    # List methods
    p_values = [0.1, 0.05, 0.01, 0.001]
    p_values.sort()                    # Sort in place: [0.001, 0.01, 0.05, 0.1]
    min_p = min(p_values)              # 0.001
    max_p = max(p_values)              # 0.1
    ```

!!! example "用列表处理变异数据"
    ```python
    # Store variant information
    variant_ids = ["rs123456", "rs234567", "rs345678"]
    chromosomes = [1, 1, 2]
    positions = [12345, 23456, 34567]
    p_values = [0.05, 1e-8, 0.001]
    
    # Find significant variants
    significant_indices = []
    for i, p in enumerate(p_values):
        if p < 5e-8:
            significant_indices.append(i)
    
    # Get significant variant IDs
    sig_variants = [variant_ids[i] for i in significant_indices]
    ```

---


### 字典 {#dictionaries}

字典（dict）存储键值对，很适合组织数据。

!!! example "字典"
    ```python
    # Create a dictionary
    variant_info = {
        "rsid": "rs123456",
        "chromosome": 1,
        "position": 12345,
        "p_value": 0.0001,
        "effect_size": 0.15
    }
    
    # Access values
    rsid = variant_info["rsid"]                    # "rs123456"
    pval = variant_info.get("p_value", 1.0)      # 0.0001 (with default)
    
    # Modify values
    variant_info["p_value"] = 1e-8
    variant_info["maf"] = 0.25                    # Add new key-value pair
    
    # Dictionary methods
    keys = variant_info.keys()                     # dict_keys(['rsid', 'chromosome', ...])
    values = variant_info.values()                 # dict_values(['rs123456', 1, ...])
    items = variant_info.items()                   # dict_items([('rsid', 'rs123456'), ...])
    
    # Check if key exists
    if "rsid" in variant_info:
        print(variant_info["rsid"])
    ```

!!! example "存储多个变异"
    ```python
    # Dictionary of variants
    variants = {
        "rs123456": {
            "chr": 1,
            "pos": 12345,
            "p": 1e-8,
            "beta": 0.15
        },
        "rs234567": {
            "chr": 2,
            "pos": 23456,
            "p": 0.05,
            "beta": 0.08
        }
    }
    
    # Access nested dictionary
    rs123_chr = variants["rs123456"]["chr"]        # 1
    rs123_p = variants["rs123456"]["p"]            # 1e-8
    ```

---


### 元组 {#tuples}

元组（tuple）是有序、不可变的序列，适合存放一组固定的元素。

!!! example "元组"
    ```python
    # Create a tuple
    coordinates = (1, 12345)                       # (chromosome, position)
    variant = ("rs123456", 1, 12345, 0.0001)       # (rsid, chr, pos, p)
    
    # Access elements
    chromosome = coordinates[0]                    # 1
    position = coordinates[1]                      # 12345
    
    # Tuples are immutable (cannot be changed)
    # coordinates[0] = 2  # This would cause an error
    
    # Unpacking
    rsid, chr, pos, p = variant
    ```

!!! tip "何时用元组，何时用列表？"
    - **元组**　适用于内容应保持不变的情况，如坐标、固定参数。
    - **列表**　适用于需要修改内容的情况，如添加或删除变异。

---


### 集合 {#sets}

集合（set）中的元素无序且不重复。

!!! example "集合"
    ```python
    # Create a set
    chromosomes = {1, 2, 3, 4, 5}
    unique_variants = {"rs123", "rs456", "rs789"}
    
    # Set operations
    chromosomes.add(6)                             # Add element
    chromosomes.remove(1)                          # Remove element
    len(chromosomes)                               # Get size
    
    # Set operations (union, intersection, difference)
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}
    union = set1 | set2                            # {1, 2, 3, 4, 5, 6}
    intersection = set1 & set2                     # {3, 4}
    difference = set1 - set2                       # {1, 2}
    ```

!!! example "找出不重复的变异"
    ```python
    # Remove duplicates from a list
    variant_list = ["rs123", "rs456", "rs123", "rs789", "rs456"]
    unique_variants = set(variant_list)            # {"rs123", "rs456", "rs789"}
    unique_list = list(unique_variants)            # Convert back to list
    ```

---


## 控制流程 {#control-flow}

流程控制语句可以让代码根据条件执行，或重复执行。

---


### 条件语句 {#conditional-statements}

使用 `if`、`elif` 和 `else` 根据条件执行代码。

!!! example "if 语句"
    ```python
    # Basic if statement
    p_value = 0.0001
    
    if p_value < 5e-8:
        print("Genome-wide significant!")
    elif p_value < 0.05:
        print("Nominally significant")
    else:
        print("Not significant")
    
    # Multiple conditions
    maf = 0.01
    call_rate = 0.98
    
    if maf > 0.01 and call_rate > 0.95:
        print("Passes QC")
    else:
        print("Fails QC")
    ```

!!! example "按显著性筛选变异"
    ```python
    variants = [
        {"rsid": "rs123", "p": 1e-8, "chr": 1},
        {"rsid": "rs456", "p": 0.05, "chr": 2},
        {"rsid": "rs789", "p": 1e-9, "chr": 3}
    ]
    
    significant_variants = []
    for variant in variants:
        if variant["p"] < 5e-8:
            significant_variants.append(variant["rsid"])
    
    print(significant_variants)  # ["rs123", "rs789"]
    ```

---


### 循环 {#loops}

循环可以重复执行代码。Python 支持 `for` 和 `while` 两种循环。

!!! example "for 循环"
    ```python
    # Iterate over a list
    chromosomes = [1, 2, 3, 4, 5]
    for chr in chromosomes:
        print(f"Processing chromosome {chr}")
    
    # Iterate with index
    variants = ["rs123", "rs456", "rs789"]
    for i, variant in enumerate(variants):
        print(f"Index {i}: {variant}")
    
    # Iterate over dictionary
    variant_info = {"rsid": "rs123", "chr": 1, "pos": 12345}
    for key, value in variant_info.items():
        print(f"{key}: {value}")
    
    # Range function
    for i in range(5):              # 0, 1, 2, 3, 4
        print(i)
    
    for i in range(1, 6):            # 1, 2, 3, 4, 5
        print(i)
    ```

!!! example "while 循环"
    ```python
    # While loop
    count = 0
    while count < 5:
        print(count)
        count += 1
    
    # Process until condition is met
    p_value = 1.0
    iterations = 0
    while p_value > 0.05 and iterations < 100:
        # Some calculation that updates p_value
        p_value = p_value * 0.9
        iterations += 1
    ```

!!! example "列表推导式"
    ```python
    # List comprehension (concise way to create lists)
    p_values = [0.1, 0.05, 0.01, 1e-8, 0.001]
    
    # Traditional approach
    significant = []
    for p in p_values:
        if p < 5e-8:
            significant.append(p)
    
    # List comprehension (more Pythonic)
    significant = [p for p in p_values if p < 5e-8]
    
    # More complex example
    variants = ["rs123", "rs456", "rs789"]
    variant_lengths = [len(v) for v in variants]  # [5, 5, 5]
    
    # With transformation
    chromosomes = [1, 2, 3]
    chr_strings = [f"chr{chr}" for chr in chromosomes]  # ["chr1", "chr2", "chr3"]
    ```

!!! example "用循环处理基因组数据"
    ```python
    # Process variants from a file-like structure
    variant_data = [
        ("rs123", 1, 12345, 0.05),
        ("rs456", 1, 23456, 1e-8),
        ("rs789", 2, 34567, 0.001)
    ]
    
    # Count significant variants per chromosome
    chr_counts = {}
    for rsid, chr, pos, p in variant_data:
        if p < 5e-8:
            if chr in chr_counts:
                chr_counts[chr] += 1
            else:
                chr_counts[chr] = 1
    
    print(chr_counts)  # {1: 1}
    ```

---


## 函数 {#functions}

函数可以将代码组织成可重复使用的代码块。

!!! example "定义函数"
    ```python
    # Simple function
    def greet(name):
        return f"Hello, {name}!"
    
    result = greet("Alice")
    print(result)  # "Hello, Alice!"
    
    # Function with multiple parameters
    def calculate_odds_ratio(beta):
        """Calculate odds ratio from beta coefficient."""
        import math
        return math.exp(beta)
    
    or_value = calculate_odds_ratio(0.2)
    print(or_value)  # ~1.22
    ```

!!! example "带默认参数的函数"
    ```python
    def check_significance(p_value, threshold=5e-8):
        """Check if p-value is significant."""
        return p_value < threshold
    
    # Use default threshold
    is_sig1 = check_significance(1e-8)  # True (uses 5e-8)
    
    # Use custom threshold
    is_sig2 = check_significance(0.01, threshold=0.05)  # True
    ```

!!! example "基因组学相关函数"
    ```python
    def calculate_gc_content(sequence):
        """Calculate GC content of a DNA sequence."""
        sequence = sequence.upper()
        gc_count = sequence.count("G") + sequence.count("C")
        return gc_count / len(sequence) if len(sequence) > 0 else 0
    
    def filter_variants(variants, min_maf=0.01, max_p=0.05):
        """Filter variants by MAF and p-value."""
        filtered = []
        for variant in variants:
            if variant["maf"] >= min_maf and variant["p"] <= max_p:
                filtered.append(variant)
        return filtered
    
    # Usage
    seq = "ATGCGATCG"
    gc = calculate_gc_content(seq)
    print(f"GC content: {gc:.2%}")  # GC content: 44.44%
    
    variants = [
        {"rsid": "rs123", "maf": 0.05, "p": 0.01},
        {"rsid": "rs456", "maf": 0.005, "p": 0.03},
        {"rsid": "rs789", "maf": 0.02, "p": 0.1}
    ]
    filtered = filter_variants(variants, min_maf=0.01, max_p=0.05)
    print([v["rsid"] for v in filtered])  # ["rs123"]
    ```

---


## 文件输入与输出 {#file-inputoutput}

读写文件是处理基因组数据的必备技能。

!!! example "读取文件"
    ```python
    # Read entire file
    with open("variants.txt", "r") as f:
        content = f.read()
    
    # Read line by line
    with open("variants.txt", "r") as f:
        for line in f:
            print(line.strip())  # strip() removes newline
    
    # Read all lines into a list
    with open("variants.txt", "r") as f:
        lines = f.readlines()
    
    # More Pythonic: read lines directly
    with open("variants.txt", "r") as f:
        lines = [line.strip() for line in f]
    ```

!!! example "写入文件"
    ```python
    # Write to file
    variants = ["rs123", "rs456", "rs789"]
    with open("output.txt", "w") as f:
        for variant in variants:
            f.write(f"{variant}\n")
    
    # Write multiple lines at once
    data = ["rs123\t1\t12345", "rs456\t2\t23456"]
    with open("output.txt", "w") as f:
        f.write("\n".join(data))
    ```

!!! example "处理基因组学中常见的制表符分隔文件"
    ```python
    # Read TSV file (like sumstats)
    significant_variants = []
    
    with open("sumstats.txt", "r") as f:
        header = f.readline().strip().split("\t")
        print(f"Columns: {header}")
        
        for line in f:
            fields = line.strip().split("\t")
            variant_dict = dict(zip(header, fields))
            
            # Convert p-value to float and check significance
            p_value = float(variant_dict["P"])
            if p_value < 5e-8:
                significant_variants.append(variant_dict)
    
    print(f"Found {len(significant_variants)} significant variants")
    ```

!!! example "写入 TSV 文件"
    ```python
    # Write variant data to TSV
    variants = [
        {"rsid": "rs123", "chr": 1, "pos": 12345, "p": 1e-8},
        {"rsid": "rs456", "chr": 2, "pos": 23456, "p": 1e-9}
    ]
    
    with open("significant_variants.txt", "w") as f:
        # Write header
        f.write("RSID\tCHR\tPOS\tP\n")
        
        # Write data
        for variant in variants:
            f.write(f"{variant['rsid']}\t{variant['chr']}\t{variant['pos']}\t{variant['p']}\n")
    ```

!!! tip "文件打开模式"
    - `"r"`　读取模式（默认）
    - `"w"`　写入模式（覆盖已有文件）
    - `"a"`　追加模式（在文件末尾添加内容）
    - `"r+"`　读写模式

---


## 使用第三方库 {#working-with-libraries}

丰富的库是 Python 的一大优势。下面介绍基因组学和数据分析中的几个重要库。

---


### NumPy {#numpy}

NumPy 提供数组和数值运算功能。

!!! example "NumPy 基础"
    ```python
    import numpy as np
    
    # Create arrays
    p_values = np.array([0.1, 0.05, 0.01, 1e-8, 0.001])
    
    # Array operations
    log_p = -np.log10(p_values)           # -log10(p)
    significant = p_values < 5e-8          # Boolean array
    sig_count = np.sum(significant)        # Count of True values
    
    # Statistical functions
    mean_p = np.mean(p_values)
    min_p = np.min(p_values)
    max_p = np.max(p_values)
    
    # Array indexing
    first_three = p_values[0:3]            # [0.1, 0.05, 0.01]
    significant_p = p_values[significant]   # Get only significant p-values
    ```

---


### Pandas {#pandas}

Pandas 提供数据框（DataFrame）来处理表格型数据，例如 Excel 电子表格。

!!! example "Pandas 基础"
    ```python
    import pandas as pd
    
    # Read TSV file into DataFrame
    df = pd.read_csv("sumstats.txt", sep="\t")
    
    # Basic operations
    print(df.head())                       # First 5 rows
    print(df.shape)                        # (rows, columns)
    print(df.columns)                     # Column names
    print(df.dtypes)                       # Data types
    
    # Access columns
    p_values = df["P"]
    chromosomes = df["CHROM"]
    
    # Filtering
    significant = df[df["P"] < 5e-8]
    chr1_variants = df[df["CHROM"] == 1]
    
    # Multiple conditions
    filtered = df[(df["P"] < 5e-8) & (df["CHROM"] == 1)]
    
    # Add new column
    df["MLOG10P"] = -np.log10(df["P"])
    
    # Group operations
    chr_counts = df.groupby("CHROM").size()
    mean_p_by_chr = df.groupby("CHROM")["P"].mean()
    
    # Write to file
    significant.to_csv("significant.txt", sep="\t", index=False)
    ```

!!! example "GWAS 中常用的 pandas 操作"
    ```python
    import pandas as pd
    import numpy as np
    
    # Read sumstats
    df = pd.read_csv("sumstats.txt", sep="\t")
    
    # Basic QC filters
    qc_passed = df[
        (df["MAF"] > 0.01) &           # Minor allele frequency > 1%
        (df["INFO"] > 0.8) &           # Imputation quality > 0.8
        (df["P"] > 0) &                # Valid p-values
        (df["P"] <= 1)
    ]
    
    # Calculate -log10(p)
    qc_passed["MLOG10P"] = -np.log10(qc_passed["P"])
    
    # Find genome-wide significant variants
    gws = qc_passed[qc_passed["P"] < 5e-8]
    
    # Summary statistics
    print(f"Total variants: {len(df)}")
    print(f"After QC: {len(qc_passed)}")
    print(f"Genome-wide significant: {len(gws)}")
    print(f"Mean p-value: {qc_passed['P'].mean():.2e}")
    
    # Save results
    gws.to_csv("gws_variants.txt", sep="\t", index=False)
    ```

!!! tip "安装库"
    用 `pip` 安装 Python 软件包。
    ```bash
    pip install numpy pandas
    # or
    pip3 install numpy pandas
    ```

---


## 基因组学应用示例 {#examples-for-genomics}

下面通过几个实际例子，把上面学到的内容结合起来。

!!! example "解析类似 VCF 格式的数据"
    ```python
    def parse_vcf_line(line):
        """Parse a line from a VCF file."""
        fields = line.strip().split("\t")
        if len(fields) < 8:
            return None
        
        return {
            "chr": fields[0],
            "pos": int(fields[1]),
            "id": fields[2],
            "ref": fields[3],
            "alt": fields[4],
            "qual": fields[5],
            "filter": fields[6],
            "info": fields[7]
        }
    
    # Read and parse VCF
    variants = []
    with open("variants.vcf", "r") as f:
        for line in f:
            if line.startswith("#"):
                continue  # Skip header lines
            variant = parse_vcf_line(line)
            if variant:
                variants.append(variant)
    
    print(f"Found {len(variants)} variants")
    ```

!!! example "计算等位基因频率"
    ```python
    def calculate_maf(genotype_counts):
        """
        Calculate minor allele frequency from genotype counts.
        genotype_counts: dict with keys 'AA', 'Aa', 'aa' and counts as values
        """
        total = sum(genotype_counts.values())
        if total == 0:
            return 0.0
        
        # Count alleles
        a_count = 2 * genotype_counts.get('AA', 0) + genotype_counts.get('Aa', 0)
        total_alleles = 2 * total
        
        maf = a_count / total_alleles
        # Return the minor (less frequent) allele frequency
        return min(maf, 1 - maf)
    
    # Example usage
    counts = {'AA': 100, 'Aa': 50, 'aa': 10}
    maf = calculate_maf(counts)
    print(f"Minor allele frequency: {maf:.3f}")
    ```

!!! example "筛选和汇总 GWAS 结果"
    ```python
    def process_gwas_results(filename, p_threshold=5e-8):
        """Process GWAS summary statistics."""
        results = {
            "total": 0,
            "invalid_p": 0,
            "significant": 0,
            "by_chromosome": {}
        }
        
        with open(filename, "r") as f:
            header = f.readline().strip().split("\t")
            header = [h.lstrip("#") for h in header]
            chr_idx = header.index("CHROM" if "CHROM" in header else "CHR")
            p_idx = header.index("P")
            
            for line in f:
                fields = line.strip().split("\t")
                if len(fields) <= max(chr_idx, p_idx):
                    results["invalid_p"] += 1
                    continue
                
                chromosome = fields[chr_idx]
                try:
                    p_value = float(fields[p_idx])
                except ValueError:
                    results["invalid_p"] += 1
                    continue
                if not 0 <= p_value <= 1:
                    results["invalid_p"] += 1
                    continue
                results["total"] += 1
                
                if p_value < p_threshold:
                    results["significant"] += 1
                    if chromosome not in results["by_chromosome"]:
                        results["by_chromosome"][chromosome] = 0
                    results["by_chromosome"][chromosome] += 1
        
        return results
    
    # Usage
    results = process_gwas_results("02_Linux_basics/sumstats.txt")  # from repository root
    print(f"Variants with valid P: {results['total']}")
    print(f"Invalid P: {results['invalid_p']}")
    print(f"Genome-wide significant: {results['significant']}")
    print("By chromosome:")
    for chr, count in sorted(results["by_chromosome"].items()):
        print(f"  Chr {chr}: {count}")
    ```

!!! example "转换数据格式"
    ```python
    def convert_sumstats_to_bed(sumstats_file, output_file):
        """Convert sumstats to BED format (chr, start, end, name)."""
        with open(sumstats_file, "r") as infile, open(output_file, "w") as outfile:
            header = infile.readline().strip().split("\t")
            header = [h.lstrip("#") for h in header]
            chr_idx = header.index("CHROM" if "CHROM" in header else "CHR")
            pos_idx = header.index("POS")
            id_idx = header.index("ID")
            
            # BED format: chr, start, end, name
            outfile.write("chr\tstart\tend\tname\n")
            
            for line in infile:
                fields = line.strip().split("\t")
                if len(fields) <= max(chr_idx, pos_idx, id_idx):
                    continue
                
                chromosome = fields[chr_idx]
                position = int(fields[pos_idx])
                variant_id = fields[id_idx]
                
                # BED uses 0-based coordinates, end is exclusive
                # For point variants, use position-1 as start, position as end
                outfile.write(f"{chromosome}\t{position-1}\t{position}\t{variant_id}\n")
    
    # Usage
    convert_sumstats_to_bed("sumstats.txt", "variants.bed")
    ```

---


## 良好实践 {#best-practices}

!!! tip "组织代码"
    - 为变量取有意义的名称。
    - 为复杂逻辑添加注释。
    - 将代码拆分成函数。
    - 让每个函数专注于一项任务。

!!! tip "错误处理"
    ```python
    # Use try-except for error handling
    try:
        p_value = float(variant["P"])
    except (KeyError, ValueError) as e:
        print(f"Error processing variant: {e}")
        p_value = None
    ```

!!! tip "代码风格"
    - 遵循 PEP 8 风格指南。
    - 使用 4 个空格缩进，避免使用制表符。
    - 将每行长度上限设为 79 至 99 个字符。
    - 使用能描述用途的函数名和变量名。

---


## 下一步 {#next-steps}

掌握 Python 基础后，可以继续学习以下内容。

1. **深入学习 pandas**　处理基因组数据表的必备技能。
2. **了解生物信息学库**　如 Biopython、pysam、pyvcf。
3. **使用真实数据练习**　处理实际的 GWAS 汇总统计量。
4. **学习可视化**　用 Matplotlib 和 seaborn 绘图。
5. **学习进阶主题**　如面向对象编程、模块和包。

---


## 参考文献 {#references}

- **Python 官方文档** https://docs.python.org/3/
- **Pandas 文档** https://pandas.pydata.org/docs/
- **NumPy 文档** https://numpy.org/doc/
- Wes McKinney 著，**Python for Data Analysis**

## 更正记录 {#correction}

- **2026-12-21 · A63** 兼容染色体列的不同表头，并处理无效 P 值。
