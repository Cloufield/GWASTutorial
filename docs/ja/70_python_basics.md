# Python の基礎 {#python-basics}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../70_python_basics/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


## はじめに {#introduction}

この章では、ゲノムデータの処理や GWAS に必要な Python プログラミングの基礎を学びます。Python は汎用性の高い高水準プログラミング言語で、バイオインフォマティクス、データサイエンス、遺伝統計学の分野で広く利用されています。

プログラミングが初めての方も、Python でゲノムデータを扱うための基本的な考え方を学べます。

!!! note "初めての方へ"
    プログラミングの予備知識は必要ありません。基礎から始めて、ゲノムデータ解析に必要な少し複雑な概念へと段階的に進みます。

!!! tip "ゲノム解析に Python を使う理由"
    - **読みやすさ**　コードを読み書きしやすい言語です。
    - **豊富なライブラリ**　pandas、NumPy、SciPy など、データ解析用のライブラリが充実しています。
    - **バイオインフォマティクスのツール**　多くのゲノム解析ツールを Python から利用できます。
    - **連携のしやすさ**　コマンドラインツールや他の言語と組み合わせて使えます。
    - **コミュニティ**　利用者が多く、ドキュメントも豊富です。

---


**このページの目次**

[TOC]

---


## 準備 {#getting-started}

---


### インストール {#installation}

Linux や Mac では、Python があらかじめインストールされていることがあります。以下の方法で確認できます。

!!! example "Python のバージョンを確認する"
    ```bash
    $ python --version
    Python 3.9.5
    
    # Or try python3
    $ python3 --version
    Python 3.9.5
    ```

!!! tip "Python 2 と Python 3"
    Python 2 はサポートが終了しています。Python 3（3.9 以降を推奨）を使ってください。多くの環境では `python3` コマンドで Python 3 を起動します。

---


### Python コードの実行 {#running-python-code}

Python のコードを実行する方法はいくつかあります。

1. **対話型 Python（REPL）**　ターミナルで `python` または `python3` と入力します。
2. **Python スクリプト**　コードを拡張子 `.py` のファイルに保存し、`python script.py` で実行します。
3. **Jupyter Notebook**　データ解析用の対話型環境です。

!!! example "Python を対話的に実行する"
    ```python
    $ python3
    Python 3.9.5 (default, ...)
    Type "help", "copyright", "credits" or "license" for more information.
    >>> print("Hello, World!")
    Hello, World!
    >>> exit()
    ```

!!! example "Python スクリプト"
    `hello.py` というファイルを作成します。
    ```python
    # hello.py
    print("Hello, World!")
    ```

    次のように実行します。
    ```bash
    $ python3 hello.py
    Hello, World!
    ```

---


### コメント {#comments}

コメントを使ってコードの説明を残せます。1 行のコメントには `#` を使います。

!!! example "Python のコメント"
    ```python
    # This is a comment
    print("Hello")  # This is also a comment
    
    """
    This is a multi-line comment
    (actually a docstring)
    """
    ```

---


## 基本データ型 {#basic-data-types}

Python に組み込まれているデータ型のうち、よく使うものを紹介します。

---


### 数値 {#numbers}

Python では整数と浮動小数点数を扱えます。

!!! example "数値"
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


### 文字列 {#strings}

文字列は文字を並べたもので、シングルクォートまたはダブルクォートで囲みます。

!!! example "文字列"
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

!!! example "ゲノム配列を扱う"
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


### ブール値 {#booleans}

ブール値は `True`（真）または `False`（偽）という真理値を表します。

!!! example "ブール値"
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


## 変数と演算子 {#variables-and-operators}

---


### 変数 {#variables}

変数には値を格納できます。Python では変数の型を宣言する必要はありません。

!!! example "変数"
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

!!! tip "変数名の付け方"
    - `variant_id` や `p_value` のように、小文字の単語をアンダースコアでつなぎます。
    - 意味の伝わる名前にします。例えば `chr` は `c` よりも、`p_value` は `p` よりもわかりやすい名前です。
    - `if`、`for`、`def`、`class` などの Python の予約語は使えません。

---


### 演算子 {#operators}

Python ではさまざまな演算子を使えます。

!!! info "よく使う演算子"
    | 演算子 | 意味 | 例 |
    |----------|-------------|---------|
    | `+` | 加算 | `3 + 5` → `8` |
    | `-` | 減算 | `10 - 3` → `7` |
    | `*` | 乗算 | `4 * 5` → `20` |
    | `/` | 除算 | `10 / 3` → `3.333...` |
    | `//` | 切り下げ除算 | `10 // 3` → `3` |
    | `%` | 剰余 | `10 % 3` → `1` |
    | `**` | べき乗 | `2 ** 3` → `8` |
    | `==` | 等しい | `5 == 5` → `True` |
    | `!=` | 等しくない | `5 != 3` → `True` |
    | `<` | 未満 | `3 < 5` → `True` |
    | `>` | より大きい | `5 > 3` → `True` |
    | `<=` | 以下 | `3 <= 3` → `True` |
    | `>=` | 以上 | `5 >= 3` → `True` |
    | `and` | 論理積 | `True and False` → `False` |
    | `or` | 論理和 | `True or False` → `True` |
    | `not` | 否定 | `not True` → `False` |

!!! example "ゲノム解析での演算子の使用例"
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


## データ構造 {#data-structures}

Python にはデータを整理するためのデータ構造がいくつか組み込まれています。

---


### リスト {#lists}

リストは要素を順番に並べたもので、作成後も内容を変更できます。

!!! example "リスト"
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

!!! example "リストで変異データを扱う"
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


### 辞書 {#dictionaries}

辞書にはキーと値のペアを格納します。データの整理に便利です。

!!! example "辞書"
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

!!! example "複数の変異を格納する"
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


### タプル {#tuples}

タプルは要素を順番に並べたもので、作成後に要素を変更できません。要素の組み合わせを固定したい場合に使います。

!!! example "タプル"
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

!!! tip "タプルとリストの使い分け"
    - **タプル**　座標や固定パラメータなど、内容を変更しない場合に使います。
    - **リスト**　変異の追加や削除など、内容を変更する場合に使います。

---


### 集合 {#sets}

集合は、重複する要素を含まず、順序を持たないデータ構造です。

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

!!! example "重複を除いて変異を抽出する"
    ```python
    # Remove duplicates from a list
    variant_list = ["rs123", "rs456", "rs123", "rs789", "rs456"]
    unique_variants = set(variant_list)            # {"rs123", "rs456", "rs789"}
    unique_list = list(unique_variants)            # Convert back to list
    ```

---


## 処理の流れの制御 {#control-flow}

制御文を使うと、条件に応じて処理を分けたり、同じ処理を繰り返したりできます。

---


### 条件分岐 {#conditional-statements}

条件に応じて処理を分けるには、`if`、`elif`、`else` を使います。

!!! example "if 文"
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

!!! example "統計的有意性に基づいて変異を絞り込む"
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


### ループ {#loops}

ループは同じ処理を繰り返すために使います。Python には `for` ループと `while` ループがあります。

!!! example "for ループ"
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

!!! example "while ループ"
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

!!! example "リスト内包表記"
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

!!! example "ループでゲノムデータを処理する"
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


## 関数 {#functions}

関数を使うと、コードを再利用できる単位にまとめられます。

!!! example "関数の定義"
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

!!! example "引数に既定値を設定した関数"
    ```python
    def check_significance(p_value, threshold=5e-8):
        """Check if p-value is significant."""
        return p_value < threshold
    
    # Use default threshold
    is_sig1 = check_significance(1e-8)  # True (uses 5e-8)
    
    # Use custom threshold
    is_sig2 = check_significance(0.01, threshold=0.05)  # True
    ```

!!! example "ゲノム解析に使う関数"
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


## ファイルの入出力 {#file-inputoutput}

ゲノムデータを扱うには、ファイルの読み書きが欠かせません。

!!! example "ファイルの読み込み"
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

!!! example "ファイルへの書き込み"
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

!!! example "ゲノム解析でよく使うタブ区切りファイルの処理"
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

!!! example "TSV ファイルへの書き込み"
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

!!! tip "ファイルのオープンモード"
    - `"r"`　読み込み（既定）
    - `"w"`　書き込み（既存のファイルを上書き）
    - `"a"`　追記（ファイルの末尾に追加）
    - `"r+"`　読み書き

---


## ライブラリの利用 {#working-with-libraries}

Python の強みはライブラリが充実していることです。ゲノム解析やデータ解析で特に重要なライブラリを紹介します。

---


### NumPy {#numpy}

NumPy は配列の操作や数値計算に使います。

!!! example "NumPy の基礎"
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


### pandas {#pandas}

pandas は、Excel のワークシートのような表形式のデータを扱うためのデータフレーム（DataFrame）を提供しています。

!!! example "pandas の基礎"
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

!!! example "GWAS でよく使う pandas の操作"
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

!!! tip "ライブラリのインストール"
    Python のパッケージは `pip` を使ってインストールできます。
    ```bash
    pip install numpy pandas
    # or
    pip3 install numpy pandas
    ```

---


## ゲノム解析の実例 {#examples-for-genomics}

これまでに学んだ内容を組み合わせた実践例を紹介します。

!!! example "VCF に似た形式のデータを読み取る"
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

!!! example "アレル頻度を計算する"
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

!!! example "GWAS の結果を絞り込んで要約する"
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

!!! example "データ形式を変換する"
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


## 実践のポイント {#best-practices}

!!! tip "コードの整理"
    - 意味が伝わる変数名を付けます。
    - 複雑な処理にはコメントを添えます。
    - コードを関数に分けます。
    - 1 つの関数は 1 つの役割に絞ります。

!!! tip "エラー処理"
    ```python
    # Use try-except for error handling
    try:
        p_value = float(variant["P"])
    except (KeyError, ValueError) as e:
        print(f"Error processing variant: {e}")
        p_value = None
    ```

!!! tip "コーディングスタイル"
    - PEP 8 スタイルガイドに従います。
    - インデントにはタブを使わず、半角スペース 4 個を使います。
    - 1 行の長さは 79～99 文字を上限の目安にします。
    - 処理や内容がわかる関数名と変数名を付けます。

---


## 次のステップ {#next-steps}

Python の基礎を理解したら、次の課題に取り組んでみましょう。

1. **pandas をさらに学ぶ**　表形式のゲノムデータを扱うために欠かせません。
2. **バイオインフォマティクスのライブラリを試す**　Biopython、pysam、pyvcf などがあります。
3. **実データで練習する**　実際の GWAS の要約統計量を扱ってみましょう。
4. **可視化を学ぶ**　Matplotlib や seaborn で作図します。
5. **発展的な内容を学ぶ**　オブジェクト指向プログラミング、モジュール、パッケージなどを学びます。

---


## 参考文献 {#references}

- **Python 公式ドキュメント**　https://docs.python.org/3/
- **pandas ドキュメント**　https://pandas.pydata.org/docs/
- **NumPy ドキュメント**　https://numpy.org/doc/
- **Python for Data Analysis**（Wes McKinney 著）

## 訂正履歴 {#correction}

- **2026-12-21 · A63** 染色体を表す列の別名と無効な P 値に対応しました。
