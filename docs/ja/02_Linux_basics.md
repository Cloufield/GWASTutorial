# はじめに {#introduction}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../02_Linux_basics/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


この章では、ゲノムデータを扱うために必要な Linux のコマンドライン操作の基礎を紹介します。すでに Linux コマンドに慣れている方は、この章を飛ばしても構いません。

プログラミングが初めての方は、解析に取りかかる前に基本的なコマンドをいくつか覚えておくと便利です。
Linux のターミナルでコマンドを入力し、ゲノムデータのファイルを扱うための基本操作を学びましょう。

!!! note "**Mac** をお使いの方へ"
    ほとんどの操作はそのまま実行できます。ターミナルを開き、手順に沿って進めてください。macOS では一部のコマンドが異なる場合があります。

!!! note "**Windows** をお使いの方へ"
    WSL をインストールすると Linux 環境を利用できます。インストール方法は[こちら](82_windows_linux_subsystem.md)を参照してください。

---


**このページの目次**

[TOC]

---


## Linux システム入門 {#linux-system-introduction}

---


### Linux とは {#what-is-linux}

|用語|説明|
|-|-|
|**Linux** |**Linux カーネル**を基盤とするオープンソースの Unix 系オペレーティングシステム（OS）の総称|
|**Linux カーネル** |コンピューターのソフトウェアとハードウェアを制御する、自由に利用できるオープンソースの Unix 系 OS の中核部分|
|**Linux ディストリビューション**|Linux カーネルにさまざまなソフトウェアを組み合わせて配布する OS|

!!! info "Linux カーネルの主な機能"
    - システムのメモリ管理
    - ソフトウェアのプロセス管理
    - ハードウェアのデバイスドライバー  
    - ファイルシステムの管理

!!! example "代表的な Linux ディストリビューション"
    ![代表的な Linux ディストリビューション](https://user-images.githubusercontent.com/40289485/210223071-b9d3de64-a2ac-4785-95a5-6a30fdfd7ed4.png)

    - Ubuntu : [https://ubuntu.com/](https://ubuntu.com/)
    - CentOS : [https://www.centos.org/](https://www.centos.org/)
    - Fedora : [https://getfedora.org/](https://getfedora.org/)
    - Linux Mint : [https://linuxmint.com/](https://linuxmint.com/)

!!! tip "Linux と Linus"
    Linux の名前は、Linux カーネルの開発を主導したフィンランドの著名なソフトウェア技術者、**Linus** Benedict Torvalds に由来します。バージョン管理ソフトウェア **Git** を開発したのも彼です。

参考　[Linux（Wikipedia）](https://en.wikipedia.org/wiki/Linux)

---


### コンピューターを操作する方法 {#how-do-we-interact-with-computers}

- グラフィカルユーザーインターフェース（GUI）では、画面上のアイコンなどを使って操作します。
- キャラクターユーザーインターフェース（CUI）では、コマンドを入力して操作します。

!!! example "GUI と CUI"
    ![GUI と CUI の例](https://user-images.githubusercontent.com/40289485/210223188-5b8fd313-5081-40ee-9c4c-d60c1115de8d.png)

!!! tip "シェル"
    - **シェル**は利用者と Linux システムをつなぐ窓口です。入力されたコマンドを受け取り、実行します。
    - `$` は Bash の**プロンプト**で、`$` の後にコマンドを入力できることを示します。
    - プロンプトの記号はシェルによって異なります。例えば Mac で標準の zsh では `%`、C シェルでは `>` が使われます。
    - シェルにはさまざまな種類があり、それぞれ機能が異なります。一般的な Linux 環境では `bash` が標準のシェルです。  

---


### CUI と GUI の一般的な比較 {#a-general-comparison-between-cui-and-gui}

||GUI|CUI|
|-|-|-|
|操作方法|グラフィックス|コマンドライン|
|操作の精度|低い|高い|
|処理速度|遅い|速い|
|必要なメモリ量|多い|少ない|
|操作のしやすさ|比較的簡単|比較的難しい|
|柔軟性|比較的高い|比較的低い|

!!! tip
    大規模データの解析で CUI を使うのは、操作の精度、メモリ使用量、処理速度の面で有利なことが多いためです。

---


## Linux の基本コマンドの概要 {#overview-of-the-basic-commands-in-linux}

Windows や macOS ではファイルをクリックしたりドラッグしたりしますが、Linux ではターミナルでコマンドを入力してファイルを操作することがよくあります。

![ターミナルでのファイル操作](https://user-images.githubusercontent.com/40289485/161308638-18a0efbf-92df-4795-87be-72080db316c6.png)

この章で扱う基本コマンドを以下に示します。

!!! info "Linux の基本コマンド"

    |分類|コマンド|説明|
    |-|-|-|
    | ディレクトリ | `pwd`、`ls`、`mkdir`、`rmdir` | ディレクトリの確認、作成、削除 |
    | ファイル | `touch`、`cp`、`mv`、`rm` | ファイルの作成、コピー、移動、削除 |
    | ファイルの確認 | `cat`、`zcat`、`head`、`tail`、`less`、`more`、`wc` | ファイルの内容の確認 |
    | アーカイブと圧縮 | `tar`、`gzip`、`gunzip`、`zip`、`unzip` | ファイルをまとめて圧縮 |
    | テキスト処理 | `sort`、`uniq`、`cut`、`join`、`tr` | テキストファイルの加工 |
    | アクセス権の変更 | `chmod`、`chown`、`chgrp` | ファイルやディレクトリのアクセス権や所有者の変更 |
    | リンク | `ln` | シンボリックリンクとハードリンクの作成 |
    | パイプ、リダイレクトなど | パイプ、`>`、`>>`、`*`、`.`、`..` | さまざまな操作に使う記号 |
    | 高度なテキスト編集 | `awk`、`sed` | より複雑なテキストの加工と編集 |

---


### `man` でコマンドの使い方を確認する {#how-to-check-the-usage-of-a-command-using-man}

まず覚えておきたいのが、コマンドのマニュアルを表示する `man` です。コマンドの使い方を忘れたときは、いつでも `man` で調べられます。

マニュアルは `man`（例　`man chmod`）で確認できます。コマンドに `--help` オプションを付ける方法（例　`chmod --help`）もあります。

例として `pwd` の使い方を調べてみましょう。

!!! example "`man` でコマンドのマニュアルを表示する"
    ```Bash
    $ man pwd
    
    ```
    ターミナルに `pwd` のマニュアルが表示されます。
    ```Bash
    
    PWD(1)                                              User     Commands                                              PWD(1)
    
    NAME
           pwd - print name of current/working directory
    
    SYNOPSIS
           pwd [OPTION]...
    
    DESCRIPTION
           Print the full filename of the current working directory.
    ....
    ```

!!! tip "Explain Shell"

    以下のサイトでも、入力したコマンドの説明を確認できます。

    URL : [https://explainshell.com/](https://explainshell.com/)

    <img width="800" alt="image" src="https://user-images.githubusercontent.com/40289485/212846599-99b599e7-e3dc-4cae-8e8b-0a481ed94263.png">

!!! info "AI 時代の大規模言語モデルの活用"

    ChatGPT や Claude、GitHub Copilot など、**大規模言語モデル（LLM）** を使ったツールは Linux コマンドの学習に役立ちます。例えば次のように質問できます。

    - 「`chmod 755 file.txt` は何をするコマンドですか？」
    - 「過去 7 日間に更新されたファイルをすべて探すにはどうすればよいですか？」
    - 「`grep` と `awk` の違いを説明してください」

    LLM はコマンドの解説や使用例の提示、エラーの原因調査にも役立ちます。ただし、誤った情報や古い情報を示すことがあります。特に重要な操作では、回答の内容を必ず確認してください。

---



## コマンドの使い方 {#commands}

---

### ディレクトリ {#directories}

最初に、ディレクトリ（Windows のフォルダーに相当します）を扱う `pwd`、`cd`、`ls`、`mkdir`、`rmdir` を学びます。

---

#### `pwd` {#pwd}

`pwd`（print working directory）は、現在の作業ディレクトリのパスを表示します。

!!! example "`pwd` で現在のディレクトリを表示する"
    ```Bash
    $ pwd
    /home/he/work/GWASTutorial/02_Linux_basics
    ```

このコマンドで表示されるのは絶対パスです。

!!! example "Linux のファイルシステムとパスの例"
    ![絶対パスと相対パス](https://user-images.githubusercontent.com/40289485/210223719-890626d0-a502-4399-8ed3-e016338b51cb.png)

|種類|説明|例|
|-|-|-|
|**絶対パス**|ルートから始まるパス（図のオレンジ色の経路）|`/home/User3/GWASTutorial/02_Linux_basics/README.md`|
|**相対パス**|現在のディレクトリから始まるパス（図の青色の経路）|`./GWASTutorial/02_Linux_basics/README.md`|

!!! tip "`readlink` でファイルの絶対パスを取得する"
    ファイルの絶対パスを調べるには `readlink -f [filename]` を使います。

    ```
    $ readlink -f README.md 
    /home/he/work/GWASTutorial/02_Linux_basics/README.md
    ```

---

#### `cd` {#cd}

`cd` は現在の作業ディレクトリを変更します。

!!! example "`cd` で `02_Linux_basics` に移動して現在のディレクトリを表示する"
    ```Bash
    $ cd 02_Linux_basics
    $ pwd
    /home/he/work/GWASTutorial/02_Linux_basics
    ```

---

#### `ls` {#ls}

`ls` は作業ディレクトリの内容を一覧表示します。

`ls` でよく使うオプションです。

- `-l`　詳細な一覧形式で表示します。
- `-h`　ファイルサイズを読みやすい単位（KB、MB、GB など）で表示します。
- `-a`　隠しファイル（名前がピリオドで始まるファイル）も含めてすべて表示します。

!!! example "現在のディレクトリ内のファイルとディレクトリを一覧表示する"
    ```Bash
    $ ls
    README.md  sumstats.txt
    ```

!!! example "`-lha` オプションを付けてファイルとディレクトリを一覧表示する"
    ```
    $ ls -lha
    drwxr-xr-x   4 he  staff   128B Dec 23 14:07 .
    drwxr-xr-x  17 he  staff   544B Dec 23 12:13 ..
    -rw-r--r--   1 he  staff     0B Oct 17 11:24 README.md
    -rw-r--r--   1 he  staff    31M Dec 23 14:07 sumstats.txt
    ```

!!! tip "`tree` でディレクトリ構造を可視化する"

    `tree` コマンドでディレクトリ構造をツリー形式で表示できます。

    ```
    $ tree ./02_Linux_basics/
    ./02_Linux_basics/
    ├── README.md
    └── sumstats.txt
    
    0 directories, 2 files
    ```

---

#### `mkdir` と `rmdir` {#mkdir-rmdir}

- `mkdir`　新しい空のディレクトリを作成します。
- `rmdir`　空のディレクトリを削除します。

!!! example "ディレクトリを作成して削除する"
    ```Bash
    $ mkdir new_directory
    $ ls
    new_directory  README.md  sumstats.txt
    $ rmdir new_directory/
    $ ls
    README.md  sumstats.txt
    ```

---


### ファイル操作 {#manipulating-files}

ここでは `touch`、`mv`、`rm`、`cp` を使います。

---

#### `touch` {#touch}
`touch` コマンドで新しい空のファイルを作成できます。

!!! example "このディレクトリに `newfile.txt` という空のテキストファイルを作成する"

    ```Bash
    $ ls -l
    total 64048
    -rw-r--r--  1 he  staff         0 Oct 17 11:24 README.md
    -rw-r--r--  1 he  staff  32790417 Dec 23 14:07 sumstats.txt
    
    touch newfile.txt
    
    $ touch newfile.txt
    $ ls -l
    total 64048
    -rw-r--r--  1 he  staff         0 Oct 17 11:24 README.md
    -rw-r--r--  1 he  staff         0 Dec 23 14:14 newfile.txt
    -rw-r--r--  1 he  staff  32790417 Dec 23 14:07 sumstats.txt
    ```

---

#### `mv` {#mv}
`mv` には次の 2 つの用途があります。

- （1）ファイルを別の場所に移動します。
- （2）ファイル名を変更します。

次のコマンドでは、`new_directory` というディレクトリを作成して `sumstats.txt` をその中に移動します。Windows でファイルをフォルダーにドラッグするのと同じ操作です。

!!! example "別のディレクトリにファイルを移動する"
    ```Bash
    # make a new directory
    $ mkdir new_directory
    
    #move sumstats to the new directory
    $ mv sumstats.txt new_directory/
    
    # list the item in new_directory
    $ ls new_directory/
    sumstats.txt
    ```

次に、現在のディレクトリに戻し、名前を `sumstats_new.txt` に変更してみましょう。

!!! example "`mv` でファイル名を変更する"
    ```Bash
    $ mv ./new_directory/sumstats.txt ./
    ```
    `./` は現在のディレクトリを表します。
    `mv` で次のように名前を変更することもできます。
    ```Bash
    #rename
    $ mv sumstats.txt sumstats_new.txt 
    ```

---

#### `rm` {#rm}

`rm` はファイルやディレクトリを削除します。

!!! example "ファイルとディレクトリの削除"
    ```Bash
    # remove a file
    $ rm file
    
    #remove files in a directory (recursive mode)
    $ rm -r directory/
    ```

!!! warning "Linux のコマンドラインにはごみ箱がありません"
    `rm` で削除したファイルを復元するのは非常に困難です。`rm` を使うときは十分注意してください。

---

#### `cp` {#cp}

`cp` コマンドでファイルやディレクトリをコピーできます。

!!! example "ファイルとディレクトリのコピー"
    ```Bash
    #cp files
    $ cp file1 file2
    
    # copy directory
    $ cp -r directory1/ directory2/
    ```

---


### ファイルを探す {#finding-files}

#### `find` {#find}

`find` は、ファイルシステム内でファイルやディレクトリを検索できる高機能なコマンドです。複数のディレクトリに分散した大規模なゲノムデータを扱う際に特に便利です。

基本書式　`find [path] [expression]`

よく使うオプション

- `-name`　ファイル名で検索します。ワイルドカードも使えます。
- `-type`　種類を指定します（`f` はファイル、`d` はディレクトリ）。
- `-size`　ファイルサイズで検索します。
- `-mtime`　更新日時で検索します。
- `-exec`　見つかったファイルに対してコマンドを実行します。

!!! example "名前でファイルを探す"
    ```Bash
    # Find all .txt files in current directory and subdirectories
    $ find . -name "*.txt"
    
    # Find files named exactly "sumstats.txt"
    $ find . -name "sumstats.txt"
    
    # Case-insensitive search
    $ find . -iname "*.TXT"
    ```

!!! example "種類とサイズでファイルを探す"
    ```Bash
    # Find all files (not directories) larger than 100MB
    $ find . -type f -size +100M
    
    # Find all directories
    $ find . -type d
    
    # Find files between 1MB and 10MB
    $ find . -type f -size +1M -size -10M
    ```

!!! example "検索結果に対してコマンドを実行する"
    ```Bash
    # Find all .gz files and show their sizes
    $ find . -name "*.gz" -exec ls -lh {} \;
    
    # Find and delete old log files (be careful!)
    $ find . -name "*.log" -mtime +30 -delete
    ```

!!! tip "find と locate の使い分け"
    - `find` はその場で検索するため、時間はかかりますが最新の結果を得られます。
    - `locate` はデータベースを使うため高速ですが、情報が古いことがあります。
    作成したばかりのファイルなど、最新の検索結果が必要な場合は `find` を使いましょう。

---


### リンク {#links}

シンボリックリンクは、別のファイルを指す特殊なファイルです。Windows のショートカットに似ています。

ツールや作業スペースを整理するのに便利です。

`ln -s pathA pathB` でシンボリックリンクを作成できます。

!!! example "PLINK のシンボリックリンクを作成する"
    まず PLINK のシンボリックリンクを作成しましょう。
    ```Bash
    # /home/he/tools/plink/plink is the original file
    # /home/he/tools/bin is the path for the symbolic link 
    ln -s /home/he/tools/plink/plink /home/he/tools/bin
    ```

    次にリンクを確認します。

    ```Bash
    cd /home/he/tools/bin
    ls -lha
    lrwxr-xr-x  1 he  staff    27B Aug 30 11:30 plink -> /home/he/tools/plink/plink
    ```

---


### アーカイブと圧縮 {#archiving-and-compression}

数百万の変異を解析した結果は、10 GB を超える大容量になることや、複数のファイルに分かれることがあります。

容量を節約し、転送しやすくするため、ファイルをまとめて圧縮します。

- **アーカイブ**　複数のファイルを 1 つのファイルにまとめます。
- **圧縮**　ここでは、元の情報を失わずにデータをより短い形式で表してファイルサイズを小さくします。

!!! example "アーカイブと圧縮"
    ![アーカイブと圧縮の違い](https://user-images.githubusercontent.com/40289485/160957877-9148b34a-93e8-40cc-9acc-7c5bb9435b71.png)

アーカイブと圧縮によく使うコマンドは以下のとおりです。

| 拡張子 | 作成 | 展開 | 機能 |
|-|-|-|-|
| `file.gz` | `gzip` | `gunzip` | 圧縮 |
| `files.tar` | `tar -cvf` | `tar -xvf` | アーカイブ |
| `files.tar.gz` または `files.tgz` | `tar -czvf` | `tar -xvzf` | アーカイブと圧縮 |
| `file.zip` | `zip` | `unzip` | アーカイブと圧縮 |

!!! example "`gzip` と `gunzip` でファイルを圧縮、展開する"
    ```Bash
    $ ls -lh
    -rw-r--r--  1 he  staff    31M Dec 23 14:07 sumstats.txt
    
    $ gzip sumstats.txt
    $ ls -lh
    -rw-r--r--  1 he  staff   9.9M Dec 23 14:07 sumstats.txt.gz
    
    $ gunzip sumstats.txt.gz
    $ ls -lh
    -rw-r--r--   1 he  staff    31M Dec 23 14:07 sumstats.txt
    ```

!!! example "tar アーカイブの作成と展開"
    ```Bash
    # Create a tar archive (archive only, no compression)
    $ tar -cvf archive.tar file1.txt file2.txt directory/
    
    # Extract a tar archive
    $ tar -xvf archive.tar
    
    # Create a compressed tar archive (.tar.gz)
    $ tar -czvf archive.tar.gz file1.txt file2.txt directory/
    
    # Extract a compressed tar archive
    $ tar -xzvf archive.tar.gz
    
    # List contents of a tar archive without extracting
    $ tar -tzvf archive.tar.gz
    ```

!!! info "tar のオプション"
    - `-c`　アーカイブを作成
    - `-x`　アーカイブを展開
    - `-v`　処理するファイルを詳しく表示
    - `-f`　ファイル名を指定
    - `-z`　gzip 圧縮を使用
    - `-t`　内容を一覧表示

---


### ファイルを読んで確認する {#read-and-check-files}
ファイルの一部や全体を調べるには、`cat`、`zcat`、`less`、`more`、`head`、`tail`、`wc`、`grep` などが便利です。

---

#### `cat` {#cat}

`cat` はファイルの内容を表示したり、複数のファイルを連結したりするコマンドです。

!!! example "`a_text_file.txt` を作成し、`cat` で内容を確認する"
    ```Bash
    $ ls -lha > a_text_file.txt
    $ cat a_text_file.txt 
    total 32M
    drwxr-x---  2 he staff 4.0K Apr  2 00:37 .
    drwxr-x--- 29 he staff 4.0K Apr  1 22:20 ..
    -rw-r-----  1 he staff    0 Apr  2 00:37 a_text_file.txt
    -rw-r-----  1 he staff 5.0K Apr  1 22:20 README.md
    -rw-r-----  1 he staff  32M Mar 30 18:17 sumstats.txt
    ```

!!! warning
    行数の非常に多いテキストファイルに `cat` を使うときは注意してください。`cat sumstats.txt` を試すと、どのようなことが起こるかわかります。

ここで `> a_text_file.txt` は、出力先をファイル ` a_text_file.txt` に変更（リダイレクト）することを意味します。

---

#### `zcat` {#zcat}

`zcat` は `cat` と似ていますが、圧縮されたファイルの内容を表示するために使います。

!!! example "gzip 圧縮したテキストファイルを `cat` と `zcat` で表示する"
    ```Bash
    $ gzip a_text_file.txt 
    $ cat a_text_file.txt.gz
    (Binary output - compressed file content)
    
    $ zcat a_text_file.txt.gz 
    total 32M
    drwxr-x---  2 he staff 4.0K Apr  2 00:37 .
    drwxr-x--- 29 he staff 4.0K Apr  1 22:20 ..
    -rw-r-----  1 he staff    0 Apr  2 00:37 a_text_file.txt
    -rw-r-----  1 he staff 5.0K Apr  1 22:20 README.md
    -rw-r-----  1 he staff  32M Mar 30 18:17 sumstats.txt
    ```

!!! info "gzcat"
    macOS をお使いの場合は `gzcat` を `zcat` の代わりに使います。

---

#### `less` と `more` {#less-and-more}

`less` と `more` はファイルを 1 画面ずつ表示できるビューアーです。大きなファイルを読むときは `cat` より便利です。特に多機能な `less` をおすすめします。

- `less`　1 画面ずつ表示し、前後にスクロールできます。
- `more`　1 画面ずつ先に進みます。

`less` でよく使う操作です。

- `Space` または `Page Down`　1 画面進む
- `b` または `Page Up`　1 画面戻る
- `q`　終了する
- `/pattern`　パターンを検索する（`n` で次の一致箇所へ）
- `G`　ファイルの末尾へ移動する
- `g`　ファイルの先頭へ移動する

!!! example "`less` で大きなファイルを確認する"
    ```Bash
    $ less sumstats.txt
    ```
    ファイルが `less` で開きます。終了するには `q` を押します。

!!! tip "`less` が `cat` より便利な場面"
    大きなゲノムデータファイルを `cat` で表示すると、全内容がターミナルに流れて読みにくく、時間もかかります。`less` ならすべてを一度に読み込まず、必要な箇所へ移動できます。

---

#### `head` {#head}

`head` は先頭の 10 行を表示します。

`-n` オプションで表示する行数を変更できます。

!!! example "`sumstats.txt ` の先頭 10 行と 1 行目だけをそれぞれ表示する"
    ```Bash
    $ head sumstats.txt 
    CHROM	POS	ID	REF	ALT	A1	TEST	OBS_CT	OR	LOG(OR)_SE	Z_STAT	P	ERRCODE
    1	319	17	2	1	1	ADD	10000	1.04326	0.0495816	0.854176	0.393008	.
    1	319	22	1	2	2	ADD	10000	1.03347	0.0493972	0.666451	0.505123	.
    1	418	23	1	2	2	ADD	10000	1.02668	0.0498185	0.528492	0.597158	.
    1	537	30	1	2	2	ADD	10000	1.01341	0.0498496	0.267238	0.789286	.
    1	546	31	2	1	1	ADD	10000	1.02051	0.0336786	0.60284	0.546615	.
    1	575	33	2	1	1	ADD	10000	1.09795	0.0818305	1.14199	0.25346	.
    1	752	44	2	1	1	ADD	10000	1.02038	0.0494069	0.408395	0.682984	.
    1	913	50	2	1	1	ADD	10000	1.07852	0.0493585	1.53144	0.12566	.
    1	1356	77	2	1	1	ADD	10000	0.947521	0.0339805	-1.5864	0.112649	.
    
    $ head -n 1 sumstats.txt 
    CHROM	POS	ID	REF	ALT	A1	TEST	OBS_CT	OR	LOG(OR)_SE	Z_STAT	P	ERRCODE
    ```

---

#### `tail` {#tail}

`head` と同様に、`tail` を使うと末尾の 10 行を確認できます。`-n` の使い方も同じです。

!!! example "`sumstats.txt ` の末尾 10 行を確認する"
    ```Bash
    $ tail sumstats.txt 
    22	99996057	9959945	2	1	1	ADD	10000	1.03234	0.0335547	0.948413	0.342919	.
    22	99996465	9959971	2	1	1	ADD	10000	1.04755	0.0337187	1.37769	0.1683	.
    22	99997041	9960013	2	1	1	ADD	10000	1.01942	0.0937548	0.205195	0.837419	.
    22	99997608	9960051	2	1	1	ADD	10000	0.969928	0.0397711	-0.767722	0.442652	.
    22	99997629	9960055	2	1	1	ADD	10000	0.986949	0.0395305	-0.332315	0.739652	.
    22	99997742	9960061	2	1	1	ADD	10000	0.990829	0.0396614	-0.232298	0.816307	.
    22	99998121	9960086	2	1	1	ADD	10000	1.04448	0.0335879	1.29555	0.19513	.
    22	99998455	9960106	2	1	1	ADD	10000	0.880953	0.152754	-0.829771	0.406668	.
    22	99999208	9960146	2	1	1	ADD	10000	0.944604	0.065187	-0.874248	0.381983	.
    22	99999382	9960164	2	1	1	ADD	10000	0.970509	0.033978	-0.881014	0.37831	.
    ```

---

#### `wc` {#wc}

`wc` は word count の略です。既定ではファイルの改行数、単語数、バイト数を数えます。文字数を数える場合は -m を指定します。

例を見てみましょう。

!!! example "`sumstats.txt` の改行数、単語数、バイト数を数える"
    ```Bash
    $ wc sumstats.txt 
      445933  5797129 32790417 sumstats.txt
    ```
    この結果から、`sumstats.txt` には 445933 個の改行と 5797129 個の単語があり、サイズは 32790417 バイトだとわかります。

---

#### `grep` {#grep}

`grep` はファイル内でパターンを検索するときによく使う高機能なコマンドです。ゲノムデータの絞り込みに欠かせません。

基本書式　`grep [options] pattern [file(s)]`

よく使うオプション

- `-i`　大文字と小文字を区別せず検索
- `-v`　一致しない行を表示
- `-n`　行番号を表示
- `-c`　一致した行数を表示
- `-r` または `-R`　ディレクトリを再帰的に検索
- `-l`　一致したファイルの名前だけを表示

!!! example "ファイル内のパターンを検索する"
    ```Bash
    # Search for lines containing "CHROM" in sumstats.txt
    $ grep "CHROM" sumstats.txt
    CHROM	POS	ID	REF	ALT	A1	TEST	OBS_CT	OR	LOG(OR)_SE	Z_STAT	P	ERRCODE
    
    # Search with line numbers
    $ grep -n "CHROM" sumstats.txt
    1:CHROM	POS	ID	REF	ALT	A1	TEST	OBS_CT	OR	LOG(OR)_SE	Z_STAT	P	ERRCODE
    
    # Count how many lines contain "ADD"
    $ grep -c "ADD" sumstats.txt
    445932
    
    # Case-insensitive search
    $ grep -i "chrom" sumstats.txt
    ```

!!! example "複数のファイルを検索する"
    ```Bash
    # Search for "variant" in all .txt files
    $ grep "variant" *.txt
    
    # Recursive search in all subdirectories
    $ grep -r "pattern" /path/to/directory/
    ```

!!! example "grep とパイプを組み合わせる"
    ```Bash
    # Find lines containing "ADD" and count them
    $ grep "ADD" sumstats.txt | wc -l
    
    # Find lines with P-value less than 0.05 (assuming tab-separated)
    $ grep -E "0\.0[0-4][0-9]" sumstats.txt | head
    ```

!!! tip "grep で正規表現を使う"
    `grep` は正規表現に対応しています。拡張正規表現には `-E` を使います。
    ```Bash
    # Find lines starting with "1\t" (chromosome 1)
    $ grep -E "^1\t" sumstats.txt | head
    ```

---


### ファイルの編集 {#edit-files}

**Vim** はコマンドラインで使える便利なテキストエディターです。

!!! example "テキストエディター Vim"

    ```bash
    vim README.md
    ```

    ![Vim の画面](https://user-images.githubusercontent.com/40289485/210224368-f29809e0-d72f-4a82-95ce-abfce59fa7d7.png)


!!! example "Vim でファイルを編集する手順"
    1. `vim file_to_edit.txt`
    2. `i` を押して挿入モードに入ります。
    3. ファイルを編集します。
    4. 編集が終わったら `Esc` を押して挿入モードを抜けます。
    5. `:wq` と入力して保存し、終了します。

Vim は初心者には少し難しく感じられますが、慣れると便利で頼りになるツールです。
より詳しい使い方は [Learn-Vim](https://github.com/iggredible/Learn-Vim) を参照してください。

!!! info "その他の代表的なコマンドライン用テキストエディター"
    - [nano](https://www.nano-editor.org/)
    - [emacs](https://www.gnu.org/software/emacs/)

---


### アクセス権 {#permission}

ファイルやディレクトリの種類とアクセス権は、10 文字（1+3+3+3）の文字列で表されます。

下の例では先頭の d がディレクトリを表します。所有者（次の 3 文字が rwx）、同じグループのユーザー（中央の 3 文字が rwx）、その他のユーザー（最後の 3 文字が rwx）のすべてに読み取り、書き込み、実行の権限があります。

`drwxrwxrwx`

-> `d (directory or file) rwx (permissions for owner) rwx (permissions for users in the same group) rwx (permissions for other users)`

|表記|意味|
|-|-|
|`r`|読み取り可|
|`w`|書き込み可|
|`x`|実行可|
|`d`|ディレクトリ|
|`-`|通常のファイル|

現在のディレクトリにあるファイルのアクセス権は `ls -l` で確認できます。

アクセス権、所有者、グループを変更するには、それぞれ `chmod`、`chown`、`chgrp` を使います。

書式
```Bash
chmod [3-digit Binary notation] [path]
```

|数値表記|アクセス権|3 桁の 2 進数表記|
|-|-|-|
|7|`rwx`|111|
|6|`rw-`|110|
|5|`r-x`|101|
|4|`r--`|100|
|3|`-wx`|011|
|2|`-w-`|010|
|1|`--x`|001|
|0|`---`|000|

!!! example "`README.md` のアクセス権を `660` に変更する"
    ```Bash
    # there is a readme file in the directory, and its permissions are -rw-r----- 
    $ ls -lh
    total 4.0K
    -rw-r----- 1 he staff 2.1K Feb 24 01:16 README.md
    
    # let's change the permissions to 660, which is a numeric notation of -rw-rw---- based on the     table above
    $ chmod 660 README.md 
    
    # check again, and it was changed.
    $ ls -lh
    total 4.0K
    -rw-rw---- 1 he staff 2.1K Feb 24 01:16 README.md
    
    ```

!!! note
    ゲノムデータの漏えいは、倫理やプライバシーに関わる重大な問題を招きかねません。そのため、こうしたアクセス権の管理が重要です。

!!! warning
    ヒトのゲノムデータを扱うときは常に十分注意してください。

---


### ディスク容量の管理 {#disk-space-management}

ゲノムデータのファイルは非常に大きくなることがあるため、ディスク使用量の監視が重要です。代表的なコマンドに `df` と `du` があります。

#### `df` {#df}

`df`（disk free）はファイルシステムごとにディスクの使用状況を表示します。

よく使うオプション

- `-h`　読みやすい単位（KB、MB、GB）で表示
- `-T`　ファイルシステムの種類を表示

!!! example "ディスクの使用状況を確認する"
    ```Bash
    # Show disk space in human-readable format
    $ df -h
    Filesystem      Size  Used Avail Use% Mounted on
    /dev/sda1       500G  200G  275G  43% /
    /dev/sdb1       1.0T  800G  150G  80% /data
    
    # Show file system types
    $ df -hT
    ```

#### `du` {#du}

`du`（disk usage）はディレクトリやファイルが使用するディスク容量を表示します。

よく使うオプション

- `-h`　読みやすい単位で表示
- `-s`　合計のみを表示
- `-d` または `--max-depth`　ディレクトリをたどる深さを制限
- `-a`　ディレクトリに加えてファイルも表示

!!! example "ディレクトリのサイズを確認する"
    ```Bash
    # Show size of current directory and subdirectories
    $ du -h
    
    # Show total size of current directory only
    $ du -sh .
    
    # Show sizes up to 2 levels deep
    $ du -h -d 2
    
    # Find largest directories
    $ du -h | sort -hr | head -10
    ```

!!! tip "大きなゲノムデータファイルの管理"
    解析中に容量が不足しないように、`df -h` で定期的に空き容量を確認し、`du -sh *` で容量の大きなディレクトリを特定しましょう。

---


### プロセスの管理 {#process-management}

長時間のゲノム解析では、プロセスを適切に管理する必要があります。ここでは基本的なコマンドを紹介します。

#### `ps` {#ps}

`ps` は実行中のプロセスの情報を表示します。

よく使うオプション

- `ps aux`　すべてのプロセスの詳細を表示
- `ps -ef`　すべてのプロセスを完全形式で表示
- `ps -u username`　特定のユーザーのプロセスを表示

!!! example "実行中のプロセスを確認する"
    ```Bash
    # Show all processes
    $ ps aux
    
    # Show processes for current user
    $ ps -u $USER
    
    # Find a specific process
    $ ps aux | grep plink
    ```

#### `top` と `htop` {#top-and-htop}

`top` は実行中のプロセスや CPU 使用率、メモリの情報をリアルタイムで表示します。

- `top`　標準的なプロセス監視ツール
- `htop`　機能を拡張したツール（`sudo apt install htop` でのインストールが必要な場合があります）

`top` でよく使う操作

- `q`　終了する
- `k`　プロセスを終了する（PID を入力）
- `M`　メモリ使用量順に並べ替える
- `P`　CPU 使用率順に並べ替える

!!! example "システム資源を監視する"
    ```Bash
    $ top
    # or
    $ htop
    ```

#### プロセスをバックグラウンドで実行する {#running-processes-in-the-background}

時間のかかる解析は、バックグラウンドで実行できます。

- `&`　コマンドをバックグラウンドで実行
- `nohup`　切断時のハングアップ信号を無視して実行（ログアウト後も継続）
- `jobs`　バックグラウンドのジョブを一覧表示
- `fg`　バックグラウンドのジョブをフォアグラウンドに移動
- `bg`　停止中のジョブをバックグラウンドで再開

!!! example "バックグラウンドでプロセスを実行する"
    ```Bash
    # Run a command in background
    $ plink --file data --out results &
    [1] 12345  # job number and process ID
    
    # Run with nohup (survives terminal closure)
    $ nohup plink --file data --out results > plink.log 2>&1 &
    
    # Check background jobs
    $ jobs
    
    # Bring job to foreground
    $ fg %1
    
    # Check if process is still running
    $ ps aux | grep plink
    ```

!!! tip "長時間の解析のポイント"
    - 数時間から数日かかる解析には `nohup` を使います。
    - 出力をログファイルに記録します。例　`nohup command > output.log 2>&1 &`
    - `ps` や `top` で定期的にプロセスの状態を確認します。
    - ディスクの空き容量が十分にあるか監視します。

---


### その他の操作 {#others}

作業を効率化する便利な記号として `|`、`>`、`>>`、`*`、`.`、`..`、`~`、`-` があります。

#### `|`（パイプ） {#pipe}

パイプは、直前のコマンドの出力をターミナルに表示せず、次のコマンドの入力として渡します。
パイプを組み合わせると、複雑なファイル処理も行えます。

!!! example "パイプの使用例"
    ```Bash
    cat sumstats.txt | sort | uniq | wc
    ```
    この例では（1）要約統計量を出力し、（2）並べ替え、（3）重複行を除いてから、（4）行数や単語数を数えます。

#### `>` {#_1}

`>` はファイルに出力をリダイレクトします。同名のファイルがあれば上書きします。

!!! example "`cat sumstats.txt | sort | uniq | wc` の出力を `count.txt` に書き込む"
    ```Bash
    cat sumstats.txt | sort | uniq | wc > count.txt
    ```

#### `>>` {#_2}

`>>` は出力をファイルの末尾に追記します。既存の内容は上書きしません。

!!! example "`cat sumstats.txt | sort | uniq | wc` の出力を `count.txt` に追記する"
    ```Bash
    cat sumstats.txt | sort | uniq | wc >> count.txt
    ```

ほかにも便利な記号があります。

|記号|説明|使用例|使用例の意味|
|-|-|-|-|
|`*`|0 文字以上の任意の文字列を表す|-|-|
|`?`|任意の 1 文字を表す|-|-|
|`.`|現在のディレクトリ|-|-|
|`..`|現在のディレクトリの親ディレクトリ|`cd ..`|親ディレクトリに移動する|
|`~`|ホームディレクトリ|`cd ~`|現在のユーザーのホームディレクトリに移動する|
|`-`|直前に作業していたディレクトリ|`cd -`|直前に作業していたディレクトリに移動する|

!!! tip "ワイルドカード"
    アスタリスク `*` と疑問符 `?` は、他の文字を表すことができる特殊な記号で、Linux ではワイルドカードと呼びます。名前に共通のパターンがある複数のファイルを扱うときに便利です。

#### `which` {#which}

`which` は実行ファイルのフルパスを表示します。プログラムのインストール先を調べたり、PATH 上でコマンドが見つかるか確認したりするときに便利です。

!!! example "コマンドの場所を調べる"
    ```Bash
    # Find where plink is located
    $ which plink
    /usr/local/bin/plink
    
    # Find where python is located
    $ which python
    /usr/bin/python
    
    # Check if a command exists
    $ which nonexistent_command
    # (no output means command not found)
    ```

!!! tip "which と whereis の違い"
    - `which` は PATH で最初に見つかる実行ファイルを表示します。
    - `whereis` はバイナリ、ソース、マニュアルなどの場所を表示します。

#### `md5sum` とチェックサム {#md5sum-and-checksums}

チェックサムはファイルの内容が壊れていないことを確認するために使います。大きなゲノムデータファイルをダウンロードまたは転送するときに特に重要です。`md5sum` はファイルの MD5 ハッシュ値を計算します。

よく使うチェックサムのコマンド

|コマンド|説明|主な違い|
|-|-|-|
|`md5sum`|MD5 チェックサムの計算|高速な 128 ビットのハッシュです。既知の衝突の問題があるため、転送エラーの簡易確認などに使います。|
|`sha256sum`|SHA-256 チェックサムの計算|256 ビットのハッシュです。MD5 より時間がかかりますが、安全性を重視する場合に推奨されます。|
|`sha1sum`|SHA-1 チェックサムの計算|160 ビットのハッシュです。SHA-256 より高速な場合がありますが、既知の脆弱性があり、現在では利用が減っています。|

!!! example "チェックサムを計算して照合する"
    ```Bash
    # Calculate MD5 checksum of a file
    $ md5sum sumstats.txt
    a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6  sumstats.txt
    
    # Save checksum to a file
    $ md5sum sumstats.txt > sumstats.txt.md5
    
    # Verify file integrity using saved checksum
    $ md5sum -c sumstats.txt.md5
    sumstats.txt: OK
    
    # Calculate SHA-256 checksum (more secure)
    $ sha256sum sumstats.txt
    ```

!!! example "ダウンロードしたファイルを検証する"
    ```Bash
    # Download a file and its checksum
    $ wget https://example.com/data.vcf.gz
    $ wget https://example.com/data.vcf.gz.md5
    
    # Verify the download
    $ md5sum -c data.vcf.gz.md5
    data.vcf.gz: OK
    ```

!!! tip "チェックサムを使う目的"
    - ダウンロードや転送後にファイルの整合性を確認する
    - 大きなゲノムデータファイルの破損を検出する
    - ファイルが変更されていないかを確認する
    - ファイルの全内容を直接比較せずに照合する

!!! warning
    rm と * を組み合わせるときは十分注意してください。誤って `rm *` と入力すると、多くのファイルを一度に失いかねません。

---


## Bash スクリプト {#bash-scripts}

多数のコマンドを実行する場合や複雑な作業を自動化したい場合は、Bash スクリプトが便利です。

Vim を使って `hello.sh` という Bash スクリプトを作成しましょう。

簡単な Bash スクリプトの例です。

!!! example
    ```Bash title="hello.sh"
    #!/bin/bash
    echo "Hello, world1"
    echo "Hello, world2"
    ```

`#!` はシバン（shebang）と呼ばれ、スクリプトをどのインタープリターで実行するかをシステムに伝えます。

次に `chmod` で実行権限を付与します。

```Bash
chmod +x hello.sh 
```

これで `./hello.sh` を入力してスクリプトを実行できます。

```Bash
./hello.sh
"Hello, world1" 
"Hello, world2" 
```

---


## 高度なテキスト編集 {#advanced-text-editing}

（任意学習　awk、sed、cut、sort、join、uniq）

- `cut`　ファイルから列を切り出します。
- `sort`　ファイルの行を並べ替えます。
- `uniq`　連続する重複行を取り除きます。
- `join`　指定したキーを使って 2 つの表形式ファイルを結合します。

より高度なコマンド

- `awk`　[awk の使い方](60_awk.md)
- `sed`　[sed の使い方](61_sed.md)

---


## Git と GitHub {#git-and-github}

**Git** は高機能なバージョン管理ソフトウェアです。**GitHub** はコードを共有できるプラットフォームです。

まずは、既存のリポジトリを手元にコピーする `git clone` を覚えましょう。

`git clone https://github.com/Cloufield/GWASTutorial.git`

詳しくは[こちら](83_git_and_github.md)も参照してください。

!!! quote

    - Git のリファレンス　[https://git-scm.com/doc](https://git-scm.com/doc)
    - 早見表　[https://training.github.com/downloads/github-git-cheat-sheet/](https://training.github.com/downloads/github-git-cheat-sheet/)

---


## ダウンロード {#download}

`wget [option] [url]` コマンドを使って、手元のコンピューターにファイルをダウンロードできます。

`-O` オプションでダウンロード先のファイル名を指定できます。

!!! example "wget で UCSC から hg19 参照ゲノムをダウンロードする"
    ```Bash
    # Download hg19 reference genome from UCSC
    wget https://hgdownload.soe.ucsc.edu/goldenPath/hg19/bigZips/hg19.fa.gz
    
    # Download hg19 reference genome from UCSC and rename it to  my_refgenome.fa.gz
    wget -O my_refgenome.fa.gz https://hgdownload.soe.ucsc.edu/goldenPath/hg19/bigZips/hg19.fa.gz
    ```

---


## 重要用語 {#key-terms}

Linux カーネル、Linux ディストリビューション、GUI、CLI、Git、GitHub、Docker、Conda、Slurm

## 訂正履歴 {#correction}

- **2026-12-21** リストが正しく表示されるよう Markdown の空行を調整しました。
