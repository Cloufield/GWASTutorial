# 简介 {#introduction}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../02_Linux_basics/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


本节简要介绍在 Linux 系统中通过命令行处理基因组数据的基本方法。如果你已经熟悉 Linux 命令，完全可以跳过本节。

如果你是刚接触编程的初学者，在开始分析前先学几条基本命令会很有帮助。
本节介绍的基础命令能让你在 Linux 系统的终端里通过命令行处理基因组文件。

!!! note "给 **Mac** 用户的提示"
    直接打开终端，跟着教程操作，一般就能顺利完成练习。注意，macOS 上的少数命令可能有所不同。

!!! note "给 **Windows** 用户的提示"
    安装 WSL 即可获得 Linux 环境。[这里](82_windows_linux_subsystem.md)介绍了如何安装 WSL。

---


**本页目录**

[TOC]

---


## Linux 系统简介 {#linux-system-introduction}

---


### 什么是 Linux？ {#what-is-linux}

|术语|说明|
|-|-|
|**Linux** |一系列基于 **Linux 内核**的开源类 Unix 操作系统。|
|**Linux 内核** |一种自由、开源的类 Unix 操作系统内核，负责管理计算机的软件和硬件。|
|**Linux 发行版**|将 Linux 内核与一组软件组合而成的操作系统。|

!!! info "Linux 内核的主要功能"
    - 管理系统内存
    - 管理软件进程
    - 驱动硬件设备  
    - 管理文件系统

!!! example "几种常见的 Linux 发行版"
    ![常见 Linux 发行版](https://user-images.githubusercontent.com/40289485/210223071-b9d3de64-a2ac-4785-95a5-6a30fdfd7ed4.png)

    - Ubuntu [https://ubuntu.com/](https://ubuntu.com/)
    - CentOS [https://www.centos.org/](https://www.centos.org/)
    - Fedora [https://getfedora.org/](https://getfedora.org/)
    - Linux Mint [https://linuxmint.com/](https://linuxmint.com/)

!!! tip "Linux 和 Linus"
    Linux 得名于芬兰软件工程师 **Linus** Benedict Torvalds。他主导了 Linux 内核的开发，还开发了广受欢迎的版本控制软件 **Git**。

参考资料 [https://en.wikipedia.org/wiki/Linux](https://en.wikipedia.org/wiki/Linux)

---


### 我们如何与计算机交互？ {#how-do-we-interact-with-computers}

- 图形用户界面（Graphical User Interface，GUI）允许用户通过图标与计算机交互。
- 字符用户界面（Character User Interface，CUI）允许用户通过命令行与计算机交互。

!!! example "GUI 和 CUI"
    ![图形界面和字符界面的对比](https://user-images.githubusercontent.com/40289485/210223188-5b8fd313-5081-40ee-9c4c-d60c1115de8d.png)

!!! tip "Shell"
    - **Shell** 是与 Linux 系统交互的实际接口。你在 shell 中输入命令后，它会接收并执行这些命令。
    - `$` 是 Bash shell 的**提示符**，表示你可以在 `$` 后面输入命令。
    - 不同 shell 的提示符可能不同。例如，Mac 默认的 zsh 使用 `%`，C shell 使用 `>`。
    - 可供选择的 shell 有很多，各有特点。典型 Linux 系统的默认 shell 是 `bash`。  

---


### CUI 和 GUI 的一般性比较 {#a-general-comparison-between-cui-and-gui}

||GUI|CUI|
|-|-|-|
|交互方式|图形|命令行|
|操作精度|低|高|
|速度|低|高|
|内存需求|高|低|
|操作难度|较低|较高|
|灵活性|较高|较低|

!!! tip
    大规模数据分析常采用 CUI，因为它在操作精度、内存占用和处理速度方面有优势。

---


## Linux 基本命令概览 {#overview-of-the-basic-commands-in-linux}

在 Windows 或 macOS 中，我们常通过点击和拖动来操作文件。在 Linux 中，我们通常在终端里输入命令来处理文件。

![终端中的文件操作](https://user-images.githubusercontent.com/40289485/161308638-18a0efbf-92df-4795-87be-72080db316c6.png)

这份简明教程会介绍以下基本命令。

!!! info "Linux 基本命令"

    |功能类别|命令|说明|
    |-|-|-|
    | 目录 | `pwd`、`ls`、`mkdir`、`rmdir`| 查看、创建和删除目录 |
    | 文件 |`touch`、`cp`、`mv`、`rm` | 创建、复制、移动和删除文件 |
    | 查看文件 | `cat`、`zcat`、`head`、`tail`、`less`、`more`、`wc` | 检查文件内容 |
    | 归档和压缩 | `tar`、`gzip`、`gunzip`、`zip`、`unzip` | 归档和压缩文件 |
    | 文本处理 | `sort`、`uniq`、`cut`、`join`、`tr` | 处理文本文件 |
    | 权限管理 | `chmod`、`chown`、`chgrp` | 修改文件和目录的权限及归属 |
    | 链接 | `ln` | 创建符号链接和硬链接 |
    | 管道、重定向等 | 管道、`>`、`>>`、`*`、`.`、`..` | 其他常用操作和符号 |
    | 高级文本编辑 | `awk`、`sed` | 完成更复杂的文本处理和编辑 |

---


### 如何用 `man` 查看命令用法 {#how-to-check-the-usage-of-a-command-using-man}

我们先学 `man`，它能显示指定命令的使用手册。忘了某条命令怎么用时，随时可以用 `man` 查询。

用 `man` 查看命令手册（如 `man chmod`），或使用 `--help` 选项（如 `chmod --help`）查看帮助。

例如，我们想查看 `pwd` 的用法。

!!! example "用 `man` 查看命令手册"
    ```Bash
    $ man pwd
    
    ```
    运行后，终端中就会显示 `pwd` 的使用手册。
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

    也可以通过下面这个网站了解命令的含义。

    网址 [https://explainshell.com/](https://explainshell.com/)

    <img width="800" alt="image" src="https://user-images.githubusercontent.com/40289485/212846599-99b599e7-e3dc-4cae-8e8b-0a481ed94263.png">

!!! info "在 AI 时代使用大语言模型"

    在 AI 时代，ChatGPT、Claude、GitHub Copilot 等基于**大语言模型（Large Language Models，LLM）**的工具可以帮助你学习和理解 Linux 命令。例如，你可以这样提问。

    - “`chmod 755 file.txt` 这条命令有什么作用？”
    - “怎样找出过去 7 天内修改过的所有文件？”
    - “请解释 `grep` 和 `awk` 的区别。”

    大语言模型可以提供解释和示例，还能帮助排查命令报错。不过，它有时会给出不正确或过时的信息，请务必核实回答，尤其是涉及关键操作时。

---



## 命令详解 {#commands}

---

### 目录 {#directories}

第一组命令包括 `pwd`、`cd`、`ls`、`mkdir` 和 `rmdir`，都与目录（类似于 Windows 系统中的文件夹）有关。

---

#### `pwd` {#pwd}

`pwd` 是 print working directory 的缩写，用于打印当前目录（工作目录）的路径。

!!! example "用 `pwd` 打印当前所在目录"
    ```Bash
    $ pwd
    /home/he/work/GWASTutorial/02_Linux_basics
    ```

这条命令输出绝对路径。

!!! example "Linux 文件系统和文件路径示例"
    ![绝对路径和相对路径示意图](https://user-images.githubusercontent.com/40289485/210223719-890626d0-a502-4399-8ed3-e016338b51cb.png)

|类型|说明|示例|
|-|-|-|
|**绝对路径**|从根目录开始的路径（图中橙色路径）|`/home/User3/GWASTutorial/02_Linux_basics/README.md`|
|**相对路径**|从当前目录开始的路径（图中蓝色路径）|`./GWASTutorial/02_Linux_basics/README.md`|

!!! tip "用 `readlink` 获取文件的绝对路径"
    可以用 `readlink -f [filename]` 获取文件的绝对路径。

    ```
    $ readlink -f README.md 
    /home/he/work/GWASTutorial/02_Linux_basics/README.md
    ```

---

#### `cd` {#cd}

`cd` 用来切换当前工作目录。

!!! example "用 `cd` 切换到 `02_Linux_basics` 目录，再打印当前目录"
    ```Bash
    $ cd 02_Linux_basics
    $ pwd
    /home/he/work/GWASTutorial/02_Linux_basics
    ```

---

#### `ls` {#ls}

`ls` 列出工作目录中的内容。

`ls` 的常用选项如下。

- `-l`　以详细列表形式显示
- `-h`　用便于阅读的单位显示文件大小（KB、MB、GB 等）
- `-a`　列出所有文件，包括隐藏文件（文件名以点号开头的文件）

!!! example "列出当前目录中的文件和目录"
    ```Bash
    $ ls
    README.md  sumstats.txt
    ```

!!! example "用 `-lha` 选项列出文件和目录"
    ```
    $ ls -lha
    drwxr-xr-x   4 he  staff   128B Dec 23 14:07 .
    drwxr-xr-x  17 he  staff   544B Dec 23 12:13 ..
    -rw-r--r--   1 he  staff     0B Oct 17 11:24 README.md
    -rw-r--r--   1 he  staff    31M Dec 23 14:07 sumstats.txt
    ```

!!! tip "用 `tree` 显示目录结构"

    可以用 `tree` 命令以树状图显示目录结构。

    ```
    $ tree ./02_Linux_basics/
    ./02_Linux_basics/
    ├── README.md
    └── sumstats.txt
    
    0 directories, 2 files
    ```

---

#### `mkdir` 和 `rmdir` {#mkdir-rmdir}

- `mkdir`　创建空目录
- `rmdir`　删除空目录

!!! example "创建一个目录，然后将其删除"
    ```Bash
    $ mkdir new_directory
    $ ls
    new_directory  README.md  sumstats.txt
    $ rmdir new_directory/
    $ ls
    README.md  sumstats.txt
    ```

---


### 文件操作 {#manipulating-files}

这组命令包括 `touch`、`mv`、`rm` 和 `cp`。

---

#### `touch` {#touch}
可以用 `touch` 命令创建一个新的空文件。

!!! example "在当前目录创建名为 `newfile.txt` 的空文本文件"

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
`mv` 有两个用途。

- （1）将文件移动到其他路径
- （2）重命名文件

以下命令新建一个名为 `new_directory` 的目录，然后将 `sumstats.txt` 移入其中。这就像在 Windows 中将文件拖入文件夹。

!!! example "将文件移到另一个目录"
    ```Bash
    # make a new directory
    $ mkdir new_directory
    
    #move sumstats to the new directory
    $ mv sumstats.txt new_directory/
    
    # list the item in new_directory
    $ ls new_directory/
    sumstats.txt
    ```

现在，把它移回当前目录并重命名为 `sumstats_new.txt`。

!!! example "用 `mv` 重命名文件"
    ```Bash
    $ mv ./new_directory/sumstats.txt ./
    ```
    注意，`./` 表示当前目录。
    也可以直接用 `mv` 重命名文件。
    ```Bash
    #rename
    $ mv sumstats.txt sumstats_new.txt 
    ```

---

#### `rm` {#rm}

`rm` 用于删除文件或目录。

!!! example "删除文件和目录"
    ```Bash
    # remove a file
    $ rm file
    
    #remove files in a directory (recursive mode)
    $ rm -r directory/
    ```

!!! warning "Linux 命令行没有回收站"
    用 `rm` 删除文件后很难恢复。使用 `rm` 时请务必小心。

---

#### `cp` {#cp}

`cp` 命令用于复制文件或目录。

!!! example "复制文件和目录"
    ```Bash
    #cp files
    $ cp file1 file2
    
    # copy directory
    $ cp -r directory1/ directory2/
    ```

---


### 查找文件 {#finding-files}

#### `find` {#find}

`find` 可以在文件系统中查找文件和目录，功能很强。在处理分散于多个目录的大型基因组数据集时，它尤其有用。

基本语法为 `find [path] [expression]`。

常用选项

- `-name`　按文件名查找（支持通配符）
- `-type`　指定文件类型（`f` 表示文件，`d` 表示目录）
- `-size`　按文件大小查找
- `-mtime`　按修改时间查找
- `-exec`　对找到的文件执行命令

!!! example "按名称查找文件"
    ```Bash
    # Find all .txt files in current directory and subdirectories
    $ find . -name "*.txt"
    
    # Find files named exactly "sumstats.txt"
    $ find . -name "sumstats.txt"
    
    # Case-insensitive search
    $ find . -iname "*.TXT"
    ```

!!! example "按类型和大小查找文件"
    ```Bash
    # Find all files (not directories) larger than 100MB
    $ find . -type f -size +100M
    
    # Find all directories
    $ find . -type d
    
    # Find files between 1MB and 10MB
    $ find . -type f -size +1M -size -10M
    ```

!!! example "查找文件并执行命令"
    ```Bash
    # Find all .gz files and show their sizes
    $ find . -name "*.gz" -exec ls -lh {} \;
    
    # Find and delete old log files (be careful!)
    $ find . -name "*.log" -mtime +30 -delete
    ```

!!! tip "如何选择 find 和 locate"
    - `find`　实时搜索，结果更准确，但速度较慢。
    - `locate`　查询数据库，速度较快，但信息可能过时。
    如果需要最新结果，尤其是查找最近创建的文件，请使用 `find`。

---


### 链接 {#links}

符号链接是一种指向另一个文件的特殊文件，类似于 Windows 系统中的快捷方式。

在整理工具或工作区时，符号链接非常实用。

可以用 `ln -s pathA pathB` 创建符号链接。

!!! example "为 plink 创建符号链接"
    先为 plink 创建一个符号链接。
    ```Bash
    # /home/he/tools/plink/plink is the original file
    # /home/he/tools/bin is the path for the symbolic link 
    ln -s /home/he/tools/plink/plink /home/he/tools/bin
    ```

    然后检查链接。

    ```Bash
    cd /home/he/tools/bin
    ls -lha
    lrwxr-xr-x  1 he  staff    27B Aug 30 11:30 plink -> /home/he/tools/plink/plink
    ```

---


### 归档和压缩 {#archiving-and-compression}

数百万个变异的分析结果通常非常大，有时超过 10 GB，也可能分散在多个文件中。

为了节省空间、方便传输，需要归档并压缩这些文件。

- **归档**　将多个文件打包成一个文件。
- **压缩**　通过二进制编码减小文件大小，同时保留全部信息。

!!! example "归档和压缩"
    ![归档与压缩的区别](https://user-images.githubusercontent.com/40289485/160957877-9148b34a-93e8-40cc-9acc-7c5bb9435b71.png)

常用的归档和压缩命令如下。

| 扩展名 | 创建 | 解包或解压 | 功能 |
|-|-|-|-|
| `file.gz` | `gzip` | `gunzip` | 压缩 |
| `files.tar` | `tar -cvf` | `tar -xvf` | 归档 |
| `files.tar.gz` 或 `files.tgz` | `tar -czvf` | `tar -xvzf` | 归档并压缩 |
| `file.zip` | `zip` | `unzip` | 归档并压缩 |

!!! example "用 `gzip` 和 `gunzip` 压缩和解压文件"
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

!!! example "创建并解开 tar 归档文件"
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

!!! info "tar 选项说明"
    - `-c`　创建归档
    - `-x`　解开归档
    - `-v`　显示详细信息（列出正在处理的文件）
    - `-f`　指定文件名
    - `-z`　使用 gzip 压缩
    - `-t`　列出归档内容

---


### 读取和检查文件 {#read-and-check-files}
要查看部分或全部文件内容，可以使用一组方便的命令，包括 `cat`、`zcat`、`less`、`more`、`head`、`tail`、`wc` 和 `grep`。

---

#### `cat` {#cat}

`cat` 命令可以打印文件内容，也可以拼接文件。

!!! example "用 `cat` 查看刚创建的文件 `a_text_file.txt`"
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
    对行数非常多的文本文件，慎用 `cat`。你可以试试 `cat sumstats.txt`，看看会发生什么。

顺便说明一下，这里的 `> a_text_file.txt` 表示将输出重定向到文件 ` a_text_file.txt`。

---

#### `zcat` {#zcat}

`zcat` 类似于 `cat`，但只用于压缩文件。

!!! example "分别用 `cat` 和 `zcat` 查看 gzip 压缩的文本文件"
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
    如果你使用 macOS，请使用 `gzcat` 代替 `zcat`。

---

#### `less` 和 `more` {#less-and-more}

`less` 和 `more` 是分页查看文件的工具，比 `cat` 更适合查看大文件。其中 `less` 功能更丰富，推荐使用。

- `less`　分页查看文件内容（可上下滚动）
- `more`　分页查看文件内容（只能向前翻页）

`less` 中的常用操作

- `Space` 或 `Page Down`　向下翻一页
- `b` 或 `Page Up`　向上翻一页
- `q`　退出
- `/pattern`　按模式搜索（按 `n` 跳到下一处匹配）
- `G`　跳至文件末尾
- `g`　跳至文件开头

!!! example "用 `less` 查看大文件"
    ```Bash
    $ less sumstats.txt
    ```
    文件会在 `less` 查看器中打开，按 `q` 退出。

!!! tip "为什么用 `less` 而不用 `cat`？"
    对于大型基因组文件，`cat` 会将所有内容输出到终端，既难以浏览，又耗时。`less` 无需一次加载全部内容，可以高效地在文件中查阅。

---

#### `head` {#head}

`head` 默认打印前 10 行。

用 `-n` 选项更改打印的行数。

!!! example "查看 `sumstats.txt ` 的前 10 行，再单独查看第一行"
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

与 `head` 类似，`tail` 默认显示最后 10 行。`-n` 的用法相同。

!!! example "查看 `sumstats.txt ` 的最后 10 行"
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

`wc` 是 word count 的缩写，用于统计文件的行数、单词数和字节数。

例如，试试下面的命令。

!!! example "统计 `sumstats.txt` 中的行数、单词数和字节数"
    ```Bash
    $ wc sumstats.txt 
      445933  5797129 32790417 sumstats.txt
    ```
    结果表明 `sumstats.txt` 有 445933 行、5797129 个单词，大小为 32790417 字节。

---

#### `grep` {#grep}

`grep` 是在文件中搜索匹配模式的常用命令之一，功能强大，是筛选基因组数据的必备工具。

基本语法为 `grep [options] pattern [file(s)]`。

常用选项

- `-i`　搜索时忽略大小写
- `-v`　反向匹配（显示不匹配的行）
- `-n`　显示行号
- `-c`　统计匹配的行数
- `-r` 或 `-R`　在目录中递归搜索
- `-l`　只显示包含匹配内容的文件名

!!! example "在文件中搜索指定模式"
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

!!! example "在多个文件中搜索"
    ```Bash
    # Search for "variant" in all .txt files
    $ grep "variant" *.txt
    
    # Recursive search in all subdirectories
    $ grep -r "pattern" /path/to/directory/
    ```

!!! example "结合管道使用 grep"
    ```Bash
    # Find lines containing "ADD" and count them
    $ grep "ADD" sumstats.txt | wc -l
    
    # Find lines with P-value less than 0.05 (assuming tab-separated)
    $ grep -E "0\.0[0-4][0-9]" sumstats.txt | head
    ```

!!! tip "在 grep 中使用正则表达式"
    `grep` 支持正则表达式。用 `-E` 启用扩展正则表达式。
    ```Bash
    # Find lines starting with "1\t" (chromosome 1)
    $ grep -E "^1\t" sumstats.txt | head
    ```

---


### 编辑文件 {#edit-files}

**Vim** 是一款方便实用的命令行文本编辑器。

!!! example "文本编辑器 Vim"

    ```bash
    vim README.md
    ```

    ![Vim 编辑界面](https://user-images.githubusercontent.com/40289485/210224368-f29809e0-d72f-4a82-95ce-abfce59fa7d7.png)


!!! example "使用 Vim 的基本流程"
    1. `vim file_to_edit.txt`
    2. 按 `i` 进入插入模式（INSERT）。
    3. 编辑文件。
    4. 编辑完成后，按 `Esc` 退出插入模式。
    5. 输入 `:wq` 保存文件并退出。

初学 Vim 有一定难度，熟悉以后你会发现它既强大又方便。
更详细的 Vim 教程见 [Learn-Vim](https://github.com/iggredible/Learn-Vim)。

!!! info "其他常用命令行文本编辑器"
    - [nano](https://www.nano-editor.org/)
    - [emacs](https://www.gnu.org/software/emacs/)

---


### 权限 {#permission}

文件或目录的类型和权限用一个由 10 个字符组成的字符串表示（1+3+3+3）。

下面的例子表示一个目录（开头的 d）。所有者（第一组 rwx）、同组用户（中间的 rwx）以及其他用户（最后的 rwx）对该目录都具有读、写和执行权限。

`drwxrwxrwx`

→ `d (directory or file) rwx (permissions for owner) rwx (permissions for users in the same group) rwx (permissions for other users)`

|符号|含义|
|-|-|
|`r`|可读|
|`w`|可写|
|`x`|可执行|
|`d`|目录|
|`-`|普通文件|

用 `ls -l` 查看当前目录下文件的权限。

用 `chmod`、`chown` 和 `chgrp` 修改权限及归属。

语法
```Bash
chmod [3-digit Binary notation] [path]
```

|数字表示|权限|三位二进制表示|
|-|-|-|
|7|`rwx`|111|
|6|`rw-`|110|
|5|`r-x`|101|
|4|`r--`|100|
|3|`-wx`|011|
|2|`-w-`|010|
|1|`--x`|001|
|0|`---`|000|

!!! example "将 `README.md` 文件的权限改为 `660`"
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
    这些命令非常重要。我们处理的是基因组数据，一旦泄露，可能引发严重的伦理和隐私问题。

!!! warning
    处理人类基因组数据时，请始终保持谨慎。

---


### 磁盘空间管理 {#disk-space-management}

基因组文件可能非常大，因此监控磁盘空间使用情况十分重要。常用的两个命令是 `df` 和 `du`。

#### `df` {#df}

`df`（disk free）显示文件系统的磁盘空间使用情况。

常用选项

- `-h`　以便于阅读的格式显示（KB、MB、GB）
- `-T`　显示文件系统类型

!!! example "查看磁盘空间使用情况"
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

`du`（disk usage）显示目录和文件占用的磁盘空间。

常用选项

- `-h`　以便于阅读的格式显示
- `-s`　汇总（仅显示总量）
- `-d` 或 `--max-depth`　限制目录遍历深度
- `-a`　同时显示文件和目录

!!! example "查看目录大小"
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

!!! tip "管理大型基因组文件"
    定期用 `df -h` 检查磁盘空间，用 `du -sh *` 找出占用空间较大的目录，以免在分析过程中耗尽存储空间。

---


### 进程管理 {#process-management}

运行耗时较长的基因组分析时，需要有效地管理进程。下面介绍进程管理的基本命令。

#### `ps` {#ps}

`ps` 显示正在运行的进程信息。

常用选项

- `ps aux`　显示所有进程的详细信息
- `ps -ef`　以完整格式显示所有进程
- `ps -u username`　显示指定用户的进程

!!! example "查看运行中的进程"
    ```Bash
    # Show all processes
    $ ps aux
    
    # Show processes for current user
    $ ps -u $USER
    
    # Find a specific process
    $ ps aux | grep plink
    ```

#### `top` 和 `htop` {#top-and-htop}

`top` 实时显示正在运行的进程、CPU 使用率和内存信息。

- `top`　系统自带的进程监控工具
- `htop`　增强版进程监控工具（可能需要运行 `sudo apt install htop` 安装）

`top` 中的常用操作

- `q`　退出
- `k`　终止进程（输入进程号 PID）
- `M`　按内存使用量排序
- `P`　按 CPU 使用率排序

!!! example "监控系统资源"
    ```Bash
    $ top
    # or
    $ htop
    ```

#### 在后台运行进程 {#running-processes-in-the-background}

耗时较长的分析可以放到后台运行。

- `&`　在后台运行命令
- `nohup`　让命令忽略挂断信号（注销后继续运行）
- `jobs`　列出后台作业
- `fg`　将后台作业调回前台
- `bg`　在后台恢复已暂停的作业

!!! example "让进程在后台运行"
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

!!! tip "长时间分析的建议"
    - 对需要运行数小时甚至数天的分析，使用 `nohup`。
    - 将输出重定向到日志文件，例如 `nohup command > output.log 2>&1 &`。
    - 定期用 `ps` 或 `top` 检查进程状态。
    - 监控磁盘空间，确保有足够的存储容量。

---


### 其他常用操作 {#others}

有一组灵活实用的符号可以大幅提高你的工作效率，包括 `|`、`>`、`>>`、`*`、`.`、`..`、`~` 和 `-`。

#### `|`（管道） {#pipe}

管道将上一条命令的输出直接传给下一条命令作为输入，省去在终端中打印中间结果的步骤。
组合使用管道可以完成很复杂的文件处理操作。

!!! example "管道示例"
    ```Bash
    cat sumstats.txt | sort | uniq | wc
    ```
    这条命令依次完成四步。（1）输出汇总统计量，（2）将输出排序，（3）去除重复行，（4）统计行数和单词数。

#### `>` {#_1}

`>` 将输出重定向到新文件。如果该文件已经存在，原有内容会被覆盖。

!!! example "将 `cat sumstats.txt | sort | uniq | wc` 的输出重定向到 `count.txt`"
    ```Bash
    cat sumstats.txt | sort | uniq | wc > count.txt
    ```

#### `>>` {#_2}

`>>` 将输出追加到文件末尾。如果文件已存在，原有内容会保留。

!!! example "将 `cat sumstats.txt | sort | uniq | wc` 的输出追加到 `count.txt`"
    ```Bash
    cat sumstats.txt | sort | uniq | wc >> count.txt
    ```

其他实用符号如下。

|符号|含义|示例代码|代码说明|
|-|-|-|-|
|`*` |代表零个或多个字符|-|-|
|`?` |代表一个字符|-|-|
|`.` |当前目录|-|-|
|`..`|当前目录的上一级目录|`cd ..`|切换到上一级目录|
|`~` |用户主目录|`cd ~`|切换到当前用户的主目录|
|`-` |上一次所在的工作目录|`cd -`|切回上一次所在的工作目录|

!!! tip "通配符"
    在 Linux 中，星号 `*` 和问号 `?` 称为通配符。它们是能代表其他普通字符的特殊符号。在处理多个名称相似的文件时，通配符尤其有用。

#### `which` {#which}

`which` 显示命令对应的可执行文件的完整路径。它可以帮助你找到程序的安装位置，或者检查 PATH 中是否有该命令。

!!! example "查找命令的位置"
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

!!! tip "which 和 whereis 的区别"
    - `which`　显示将被执行的可执行文件（PATH 中第一个匹配项）
    - `whereis`　显示找到的各类文件位置（二进制文件、源代码、手册页）

#### `md5sum` 和校验值 {#md5sum-and-checksums}

校验值用于验证文件的完整性，这对下载或传输大型基因组文件至关重要。`md5sum` 可以计算文件的 MD5 哈希值。

常用的校验命令如下。

|命令|用途|主要区别|
|-|-|-|
|`md5sum`|计算 MD5 校验值|计算快，哈希值为 128 位，但存在已知的碰撞问题。适合快速检查文件完整性。|
|`sha256sum`|计算 SHA-256 校验值|安全性更高，哈希值为 256 位。虽然比 MD5 慢，但推荐用于对安全性要求较高的场景。|
|`sha1sum`|计算 SHA-1 校验值|哈希值为 160 位，计算比 SHA-256 快，但也有已知的安全问题，目前较少使用。|

!!! example "计算并验证校验值"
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

!!! example "验证下载的文件"
    ```Bash
    # Download a file and its checksum
    $ wget https://example.com/data.vcf.gz
    $ wget https://example.com/data.vcf.gz.md5
    
    # Verify the download
    $ md5sum -c data.vcf.gz.md5
    data.vcf.gz: OK
    ```

!!! tip "为什么使用校验值？"
    - 验证下载或传输后的文件是否完整
    - 发现大型基因组文件是否损坏
    - 确认文件是否被修改过
    - 无需逐一比对文件的全部内容即可比较文件

!!! warning
    同时使用 rm 和 * 时要格外小心。误输入 `rm *` 可能造成灾难性后果。

---


## Bash 脚本 {#bash-scripts}

如果需要运行很多条命令，或想自动执行复杂的操作，Bash 脚本就能派上用场。

我们可以用 Vim 创建一个名为 `hello.sh` 的 Bash 脚本。

下面是一个简单的 Bash 脚本示例。

!!! example
    ```Bash title="hello.sh"
    #!/bin/bash
    echo "Hello, world1"
    echo "Hello, world2"
    ```

`#!` 称为 shebang，它告诉系统使用哪个解释器来执行 shell 脚本。

接着用 `chmod` 赋予脚本执行权限。

```Bash
chmod +x hello.sh 
```

现在可以通过 `./hello.sh` 运行脚本。

```Bash
./hello.sh
"Hello, world1" 
"Hello, world2" 
```

---


## 高级文本编辑 {#advanced-text-editing}

（选学内容包括 awk、sed、cut、sort、join、uniq）

- `cut`　从文件中截取指定列。
- `sort`　对文件中的行进行排序。
- `uniq`　过滤文件中的相邻重复行。
- `join`　按指定的键连接两个表格文件。

进阶命令

- `awk` [awk 教程](60_awk.md)
- `sed` [sed 教程](61_sed.md)

---


## Git 和 GitHub {#git-and-github}

**Git** 是一款功能强大的版本控制软件，**GitHub** 是分享代码的平台。

目前只需学会 `git clone`，用它就可以下载已有的仓库。

`git clone https://github.com/Cloufield/GWASTutorial.git`

更多信息可以参考[这里](83_git_and_github.md)。

!!! quote

    - Git 参考手册 [https://git-scm.com/doc](https://git-scm.com/doc)
    - Git 速查表 [https://training.github.com/downloads/github-git-cheat-sheet/](https://training.github.com/downloads/github-git-cheat-sheet/)

---


## 下载 {#download}

可以用 `wget [option] [url]` 命令将文件下载到本机。

用 `-O` 选项为下载的文件指定新的文件名。

!!! example "用 wget 从 UCSC 下载 hg19 参考基因组"
    ```Bash
    # Download hg19 reference genome from UCSC
    wget https://hgdownload.soe.ucsc.edu/goldenPath/hg19/bigZips/hg19.fa.gz
    
    # Download hg19 reference genome from UCSC and rename it to  my_refgenome.fa.gz
    wget -O my_refgenome.fa.gz https://hgdownload.soe.ucsc.edu/goldenPath/hg19/bigZips/hg19.fa.gz
    ```

---


## 关键术语 {#key-terms}

Linux 内核、Linux 发行版、图形用户界面（GUI）、命令行界面（CLI）、Git、GitHub、Docker、Conda、Slurm

## 更正记录 {#correction}

- **2026-12-21** 补充空行，确保 Markdown 正确渲染列表。
