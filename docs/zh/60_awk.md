# AWK {#awk}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../60_awk/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


## AWK 简介 {#awk-introduction}
awk 是处理表格型文本文件最强大的工具之一。

---


## AWK 语法 {#awk-syntax}

```
awk OPTION 'CONDITION {PROCESS}' FILENAME
```

awk 中有几个特殊变量。

- `$0` 表示所有列。
- `$n` 表示第 n 列。例如，$1 表示第一列， $4 表示第四列。
- `NR` 表示行号。

---


## 示例 {#examples}

下面以示例汇总统计量（summary statistics，sumstats）为例，演示几个简单实用的单行命令。

```bash
# sample sumstats
head ../02_Linux_basics/sumstats.txt 
#CHROM	POS	ID	REF	ALT	A1	TEST	OBS_CT	OR	LOG(OR)_SE	Z_STAT	P	ERRCODE
1	13273	1:13273:G:C	G	C	C	ADD	503	0.7461490.282904	-1.03509	0.300628	.
1	14599	1:14599:T:A	T	A	A	ADD	503	1.676930.240899	2.14598	0.0318742	.
1	14604	1:14604:A:G	A	G	G	ADD	503	1.676930.240899	2.14598	0.0318742	.
1	14930	1:14930:A:G	A	G	G	ADD	503	1.643590.242872	2.04585	0.0407708	.
1	69897	1:69897:T:C	T	C	T	ADD	503	1.691420.200238	2.62471	0.00867216	.
1	86331	1:86331:A:G	A	G	G	ADD	503	1.418870.238055	1.46968	0.141649	.
1	91581	1:91581:G:A	G	A	A	ADD	503	0.9313040.123644	-0.575598	0.564887	.
1	122872	1:122872:T:G	T	G	G	ADD	503	1.048280.182036	0.259034	0.795609	.
1	135163	1:135163:C:T	C	T	T	ADD	503	0.6766660.242611	-1.60989	0.107422	.
```

---


### 示例 1 {#example-1}

!!! example "选出 2 号染色体上的变异并保留表头"

    ```bash
    awk 'NR==1 ||  $1==2 {print $0}' ../02_Linux_basics/sumstats.txt | head
    #CHROM	POS	ID	REF	ALT	A1	TEST	OBS_CT	OR	LOG(OR)_SE	Z_STAT	P	ERRCODE
    2	22398	2:22398:C:T	C	T	T	ADD	503	1.287540.161017	1.56962	0.116503	.
    2	24839	2:24839:C:T	C	T	T	ADD	503	1.318170.179754	1.53679	0.124344	.
    2	26844	2:26844:C:T	C	T	T	ADD	503	1.3173	0.161302	1.70851	0.0875413	.
    2	28786	2:28786:T:C	T	C	C	ADD	503	1.3043	0.161184	1.64822	0.0993082	.
    2	30091	2:30091:C:G	C	G	G	ADD	503	1.3043	0.161184	1.64822	0.0993082	.
    2	30762	2:30762:A:G	A	G	A	ADD	503	1.099560.158614	0.598369	0.549594	.
    2	34503	2:34503:G:T	G	T	T	ADD	503	1.323720.179789	1.55988	0.118789	.
    2	39340	2:39340:A:G	A	G	G	ADD	503	1.3043	0.161184	1.64822	0.0993082	.
    2	55237	2:55237:T:C	T	C	C	ADD	503	1.314860.161988	1.68983	0.0910614	.
    ```

这里的 `NR` 表示行号。条件 `NR==1 || $1==2` 的意思是，如果当前行是第一行，或者第一列的值等于 2，就执行 `print $0`，即打印该行的所有列。

---


### 示例 2 {#example-2}

!!! example "选出所有达到全基因组显著性水平的变异（p<5e-8）"

    ```bash
    awk 'NR==1 ||  $13 <5e-8 {print $0}' ../02_Linux_basics/sumstats.txt | head
    #CHROM	POS	ID	REF	ALT	A1	TEST	OBS_CT	OR	LOG(OR)_SE	Z_STAT	P	ERRCODE
    1	13273	1:13273:G:C	G	C	C	ADD	503	0.7461490.282904	-1.03509	0.300628	.
    1	14599	1:14599:T:A	T	A	A	ADD	503	1.676930.240899	2.14598	0.0318742	.
    1	14604	1:14604:A:G	A	G	G	ADD	503	1.676930.240899	2.14598	0.0318742	.
    1	14930	1:14930:A:G	A	G	G	ADD	503	1.643590.242872	2.04585	0.0407708	.
    1	69897	1:69897:T:C	T	C	T	ADD	503	1.691420.200238	2.62471	0.00867216	.
    1	86331	1:86331:A:G	A	G	G	ADD	503	1.418870.238055	1.46968	0.141649	.
    1	91581	1:91581:G:A	G	A	A	ADD	503	0.9313040.123644	-0.575598	0.564887	.
    1	122872	1:122872:T:G	T	G	G	ADD	503	1.048280.182036	0.259034	0.795609	.
    1	135163	1:135163:C:T	C	T	T	ADD	503	0.6766660.242611	-1.60989	0.107422	.
    
    ```

---


### 示例 3 {#example-3}

!!! example "生成类似 BED 的格式，用于变异注释"

    ```bash
    awk 'NR>1 {print $1,$2,$2,$4,$5}' ../02_Linux_basics/sumstats.txt | head
    1 13273 13273 G C
    1 14599 14599 T A
    1 14604 14604 A G
    1 14930 14930 A G
    1 69897 69897 T C
    1 86331 86331 A G
    1 91581 91581 G A
    1 122872 122872 T G
    1 135163 135163 C T
    1 233473 233473 C G
    ```

---


## AWK 工作流程 {#awk-workflow}

下图概括了 awk 的工作流程。

!!! info "awk 工作流程"
    ![awk 工作流程示意图](https://user-images.githubusercontent.com/40289485/217223344-233fd8fc-d734-4559-b32b-ce94acab37b9.png)

---


## AWK 变量 {#awk-variables}

!!! info "常用 awk 变量"
    |变量|含义|
    |-|-|
    |NR|已读取的输入记录总数|
    |NF|当前输入记录的字段数|
    |FS|输入字段分隔符，默认值为 `" "`|
    |OFS|输出字段分隔符，默认值为 `" "`|
    |RS|输入记录分隔符，默认值为 `"\n"`|
    |ORS|输出记录分隔符，默认值为 `"\n"`|
    |FILENAME|当前输入文件名|
    |FNR|当前记录在当前文件中的序号|

!!! example "处理 CSV 和 TSV 文件"
    ```bash
    head ../03_Data_formats/sample_data.csv
    #CHROM,POS,ID,REF,ALT,A1,FIRTH?,TEST,OBS_CT,OR,LOG(OR)_SE,Z_STAT,P,ERRCODE
    1,13273,1:13273:G:C,G,C,C,N,ADD,503,0.750168,0.280794,-1.02373,0.305961,.
    1,14599,1:14599:T:A,T,A,A,N,ADD,503,1.80972,0.231595,2.56124,0.0104299,.
    1,14604,1:14604:A:G,A,G,G,N,ADD,503,1.80972,0.231595,2.56124,0.0104299,.
    1,14930,1:14930:A:G,A,G,G,N,ADD,503,1.70139,0.240245,2.21209,0.0269602,.
    1,69897,1:69897:T:C,T,C,T,N,ADD,503,1.58002,0.194774,2.34855,0.0188466,.
    1,86331,1:86331:A:G,A,G,G,N,ADD,503,1.47006,0.236102,1.63193,0.102694,.
    1,91581,1:91581:G:A,G,A,A,N,ADD,503,0.924422,0.122991,-0.638963,0.522847,.
    1,122872,1:122872:T:G,T,G,G,N,ADD,503,1.07113,0.180776,0.380121,0.703856,.
    1,135163,1:135163:C:T,C,T,T,N,ADD,503,0.711822,0.23908,-1.42182,0.155079,.
    ```

    ```bash
    awk -v FS=',' -v OFS="\t" '{print $1,$2}' sample_data.csv
    #CHROM  POS
    1       13273
    1       14599
    1       14604
    1       14930
    1       69897
    1       86331
    1       91581
    1       122872
    1       135163
    ```

!!! example "将 CSV 转换为 TSV"
    ```
    awk 'BEGIN { FS=","; OFS="\t" } {$1=$1; print}' sample_data.csv
    ```
!!! example "跳过并替换表头"

    ```bash
    awk -v FS=',' -v OFS="\t" 'BEGIN{print "CHR\tPOS"} NR>1 {print $1,$2}' sample_data.csv
    
    CHR     POS
    1       13273
    1       14599
    1       14604
    1       14930
    1       69897
    1       86331
    1       91581
    1       122872
    1       135163
    ```

!!! example "提取某一行"

    ```bash
    awk 'NR==4' sample_data.csv

    1,14604,1:14604:A:G,A,G,G,N,ADD,503,1.80972,0.231595,2.56124,0.0104299,.
    ```

!!! example "打印最后两列"
    ```bash
    awk -v FS=',' '{print $(NF-1),$(NF)}' sample_data.csv
    P ERRCODE
    0.305961 .
    0.0104299 .
    0.0104299 .
    0.0269602 .
    0.0188466 .
    0.102694 .
    0.522847 .
    0.703856 .
    0.155079 .
    ```

---


## AWK 运算符 {#awk-operators}

!!! info "算术运算符"
    |算术运算符|含义|
    |-|-|
    |`+` |加|
    |`-` |减|
    |`*` |乘|
    |`/` |除|
    |`%` |取余|
    |`**`|x**y 表示 x 的 y 次幂|

!!! info "逻辑运算符"
    |逻辑运算符|含义|
    |-|-|
    |`\|\|`|或|
    |`&&`|与|
    |`!`|非|

---


## AWK 函数 {#awk-functions}

!!! info "awk 中的数值函数"
    - int(x)　截去 x 的小数部分，保留整数部分
    - log(x)　求 x 的自然对数
    - exp(x)　求自然指数函数值
    - sqrt(x)　求 x 的平方根

!!! example "将 OR 和 P 转换为 BETA 和 -log10(P)"
    ```bash
    awk -v FS=',' -v OFS="\t" 'BEGIN{print "SNPID\tBETA\tMLOG10P"}NR>1{print $3,log($10),-log($13)/log(10)}' sample_data.csv
    SNPID   BETA    MLOG10P
    1:13273:G:C     -0.287458       0.514334
    1:14599:T:A     0.593172        1.98172
    1:14604:A:G     0.593172        1.98172
    1:14930:A:G     0.531446        1.56928
    1:69897:T:C     0.457438        1.72477
    1:86331:A:G     0.385303        0.988455
    1:91581:G:A     -0.0785866      0.281625
    1:122872:T:G    0.0687142       0.152516
    1:135163:C:T    -0.339927       0.809447
    ```

!!! info "awk 中的字符串处理函数"

    - length([string])
    - split(string, array [, fieldsep [, seps ] ])
    - sub(regexp, replacement [, target])
    - gsub(regexp, replacement [, target])
    - substr(string, start [, length ])
    - tolower(string)
    - toupper(string)

---


## AWK 选项 {#awk-options}

```bash
$ awk --help
Usage: awk [POSIX or GNU style options] -f progfile [--] file ...
Usage: awk [POSIX or GNU style options] [--] 'program' file ...
POSIX options:          GNU long options: (standard)
        -f progfile             --file=progfile
        -F fs                   --field-separator=fs
        -v var=val              --assign=var=val
Short options:          GNU long options: (extensions)
        -b                      --characters-as-bytes
        -c                      --traditional
        -C                      --copyright
        -d[file]                --dump-variables[=file]
        -D[file]                --debug[=file]
        -e 'program-text'       --source='program-text'
        -E file                 --exec=file
        -g                      --gen-pot
        -h                      --help
        -i includefile          --include=includefile
        -l library              --load=library
        -L[fatal|invalid]       --lint[=fatal|invalid]
        -M                      --bignum
        -N                      --use-lc-numeric
        -n                      --non-decimal-data
        -o[file]                --pretty-print[=file]
        -O                      --optimize
        -p[file]                --profile[=file]
        -P                      --posix
        -r                      --re-interval
        -S                      --sandbox
        -t                      --lint-old
        -V                      --version

To report bugs, see node `Bugs' in `gawk.info', which is
section `Reporting Problems and Bugs' in the printed version.

gawk is a pattern scanning and processing language.
By default it reads standard input and writes standard output.

Examples:
        gawk '{ sum += $1 }; END { print sum }' file
        gawk -F: '{ print $1 }' /etc/passwd
```

---


## 参考文献 {#references}
- https://www.gnu.org/software/gawk/manual/gawk.html
