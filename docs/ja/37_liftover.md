# ゲノム座標の変換（リフトオーバー） {#liftover}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../37_liftover/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


この章では、**リフトオーバー（liftover）** の基礎を学び、ゲノムビルド間で **要約統計量（summary statistics、sumstats）** の座標を変換する方法を紹介します。

!!! note "座標系を理解する"
    リフトオーバーツールを使う前に、**1 始まり**（VCF、UCSC のウェブ画面）と **0 始まり**（BED、UCSC のテーブル）の座標系の違いを理解しておきましょう。これらの間での変換ミスは、リフトオーバーの誤りのよくある原因です。

    詳しい説明と変換規則は[ゲノム座標系](38_coordinate_system.md)を参照してください。

---

**このページの目次**

[TOC]

---

## リフトオーバーとは {#liftover_1}

**リフトオーバー**とは、配列の対応関係をできるだけ保ちながら、ある参照ゲノムビルドの座標を別のビルドの座標に変換する処理です（例　**hg19 → hg38**）。

リフトオーバーが必要になる場面には、次のようなものがあります。

- 異なるゲノムビルドで作成されたデータセットを扱うとき
- GWAS の要約統計量、アノテーション、機能データなどを統合するとき
- 過去の解析を新しい参照ゲノムに合わせて更新するとき

!!! note "重要　配列上の座標に対する操作です"
    リフトオーバーで扱うのは、**配列上の座標**です。

    - 遺伝子アノテーションや生物学的な解釈がそのまま保たれる**保証はありません**。
    - 変換後にアノテーションが分断され、不連続な区間になることがあります。
    - **chain ファイル**に保存された計算済みの全ゲノムアラインメントを利用します。

---

## chain ファイル {#chain-file}

**chain ファイル**は、2 つのゲノムアセンブリの配列がどのように対応するかを記述したファイルです。リフトオーバーの主要な入力です。

- 変換元ゲノムのある領域と変換先ゲノムのある領域の間で、**配列の順序を保った対応関係**を記録します。挿入、欠失、逆位、アセンブリ固有の違い、コピー数変異、配列のギャップ、低複雑度領域などを扱えます。転座などの大きな再編成は、1 本の chain にまとめず別々の chain で表します。


!!! note "順序を保った対応関係（colinear mapping）"
    **Colinear mapping** は、染色体に沿った並び順を保ちながら、2 つのゲノム領域を対応付けることです。変換元で位置 A、B がある順序で並んでいれば、変換先でも鎖の向きを考慮した相対的な順序は同じで、途中で並び替わることはありません。

    模式的に表すと次のようになります。

    変換元　A → B → C

    変換先　A′ → B′ → C′
    （逆鎖の場合は C′ → B′ → A′）


    主な特徴

    - 変換元の 1 区間と変換先の 1 区間が対応します。
    - 鎖の向きの情報を含みます。

    chain ファイルに記録されるのは**配列の対応関係だけ**です。遺伝子、SNP ID、アノテーションは記録されません。

---


### ファイル形式 {#format}

- 拡張子は `.chain` または `.chain.gz` です。
- 1 行ずつ情報を記述するプレーンテキスト形式です。
- UCSC のゲノムアラインメントパイプラインで作成されます。

各 chain は以下の行から構成されます。

- 変換元と変換先の領域を記述するヘッダー行
- 整列した配列区間とギャップを記述する複数のブロック行

---


## chain ファイルの例（簡略版） {#example-of-a-chain-file-simplified}

```text
chain 123456 chr1 249250621 + 100000 100615 chr1 248956422 + 100200 100815 950
300 10 15
200 5  0
100
```

| `chain` | `123456` | `chr1` | `249250621` | `+` | `100000` | `100615` | `chr1` | `248956422` | `+` | `100200` | `100815` | `950` |
| ------- | -------- | ------ | ----------- | --- | -------- | -------- | ------ | ----------- | --- | -------- | -------- | ----- |
| レコードの種類 | chain のスコア | 変換元染色体 | 変換元染色体の長さ | 変換元の鎖 | 変換元の始点（0 始まり） | 変換元の終点 | 変換先染色体 | 変換先染色体の長さ | 変換先の鎖 | 変換先の始点（0 始まり） | 変換先の終点 | chain ID |

**訳注**　英語版の表ではスコアと ID の列が入れ替わっています。[UCSC の chain 形式の仕様](https://genome.ucsc.edu/goldenPath/help/chain.html)に合わせ、上の表では第 2 列をスコア（score）、最終列を識別子（id）としています。

---


### ブロック行 {#block-lines}

各ブロック行は、整列した配列区間と、その直後のギャップを表します。

```
chain 123456 chr1 249250621 + 100000 100615 chr1 248956422 + 100200 100815 950
300 10 15  <- this line
200 5  0
100
```

| `300` | `10` | `15` |
| ----- | ---- | ---- |
| アラインメントされたブロックの長さ（bp） | 変換元ゲノムのギャップ（bp） | 変換先ゲノムのギャップ（bp） |


```
chain 123456 chr1 249250621 + 100000 100615 chr1 248956422 + 100200 100815 950
300 10 15  
200 5  0  <- this line
100
```

| `200` | `5` | `0` |
| ----- | --- | --- |
| アラインメントされたブロックの長さ | 変換元のギャップ | 変換先にはギャップなし |

```
chain 123456 chr1 249250621 + 100000 100615 chr1 248956422 + 100200 100815 950
300 10 15  
200 5  0  
100 <- this line
```

| `100` |
| ----- |
| 最後のアラインメントブロック（後続のギャップなし） |


```
Source: chr1:100000 ──300bp── gap10 ──200bp── gap5 ──100bp──
Target: chr1:100200 ──300bp── gap15 ──200bp── gap0 ──100bp──
```

---

!!! info "chain ファイルの作成方法"

    chain ファイルの作成は、大きく **BLAT によるアラインメント**と **chain/net の構築**の 2 段階に分かれます。ここでは UCSC で同一種のアセンブリ間のリフトオーバーに使う手順を紹介します。

    ### ステップ 1　BLAT によるアラインメント {#step-1-blat-alignment}

    1. **ゲノムの準備**
        - 変換元と変換先のゲノムを **2bit 形式**（`.2bit`）に変換します。
        - `twoBitInfo` を使って染色体のサイズを記録したファイルを作成します。

    2. **ゲノムの分割**
        - 両ゲノムを通常約 1,000 万塩基ずつの区間（チャンク）に分割します。
        - 小さなゲノムでは染色体 1 本を 1 チャンクとします。
        - 大きなゲノムでは 1 本の染色体を複数のチャンクに分ける場合があります。
        - ツールには kent ソースツリーの `partitionSequence.pl` を使います。
        - 座標範囲のリスト（`.lst` ファイル）が出力されます。

    3. **BLAT の準備**
        - 対象ゲノム用の **11.ooc ファイル**を作成します。
        - このファイルを使うと BLAT は反復領域を効率よくスキップできます。
        - ゲノムサイズや反復配列の割合に応じて計算します。

    4. **BLAT によるペアワイズアラインメント**
        - 各クエリチャンクと各ターゲットチャンクの組み合わせについて BLAT を実行します。
        - パラメータは `-tileSize=11`、`-minScore=100`、`-minIdentity=98`、`-fastMap` です。
        - 大きなクエリチャンクは、さらに約 5000 bp ずつに分けてアラインメントを行います。
        - **PSL ファイル**（Pairwise Sequence Alignment 形式）が出力されます。
        - 各 PSL ファイルには、クエリとターゲットの 1 組のチャンク間のアラインメントが含まれます。

    ### ステップ 2　chain/net の構築 {#step-2-chainnet-construction}

    5. **ブロックの連結**（`axtChain`）
        - PSL アラインメントを処理し、**初期の chain ファイル**に変換します。
        - PSL ファイルから**配列の順序を保つ**アラインメントブロックをまとめます。
        - 挿入や欠失によるギャップを許容します。
        - 鎖の向きと並び順の情報を保持します。
        - パラメータには `-linearGap=medium` を使います（ゲノムの類似度に応じて `loose` や `tight` も使います）。
        - 染色体またはチャンクごとに初期の chain ファイルが出力されます。

    6. **chain の結合と並べ替え**
        - `chainMergeSort` ですべてのチャンクから得られた chain を結合します。
        - chain ごとに一意の ID を割り当てます。
        - 結合した chain を扱いやすいサイズのファイルに分けます（例　1 ファイル 100 本）。
        - 結合して並べ替えた chain ファイルが出力されます。

    7. **net の作成**（`chainNet`）
        - chain 間の重なりを解消します。
        - ゲノム領域ごとに、スコアに基づき**最適な chain（primary chain）**を選びます。
        - 重複領域やパラログの領域では、副次的な chain も保持します。
        - 両ゲノムの染色体サイズのファイルが必要です。
        - chain 間の階層関係を記録した **net ファイル**（`.net`）が出力されます。

    8. **primary chain の抽出**（`netChainSubset`）
        - net から primary chain を抽出します。
        - `chainStitchId` で同じ ID を持つ chain をつなぎ合わせます。
        - リフトオーバー用の primary chain ファイルが出力されます。

    9. **最終的な chain ファイルの作成**
        - すべての primary chain を連結します。
        - `.chain.gz` 形式に圧縮します。
        - **リフトオーバーに使える chain ファイル**（例　`hg19ToHg38.over.chain.gz`）が出力されます。

    ### 主なツールとプログラム {#key-tools-and-programs}

    - **BLAT**　類似領域を高速に探す配列アラインメントツールです。
    - **axtChain**　アラインメント（PSL/AXT）を chain 形式に変換します。
    - **chainMergeSort**　chain ファイルを結合して並べ替えます。
    - **chainNet**　net を作成して chain の重なりを解消します。
    - **netChainSubset**　net から primary chain を抽出します。
    - **chainStitchId**　つなぎ合わせた chain に一貫した ID を付けます。

    ### 注意点 {#notes}

    - **同一種**のリフトオーバーでは、高い一致率の閾値（98% 以上）を設定して BLAT を使います。
    - **異種間**のリフトオーバーでは、別のパラメータを設定して LASTZ などを使います。
    - 計算負荷が高く、大きなゲノムでは計算クラスターが必要になることがあります。
    - UCSC の `DoSameSpeciesLiftOver.pl` を使えば、一連の処理を自動化できます。

    ### 参考文献 {#references}

    - UCSC Genome Browser Wiki: **Chains and Nets**
      https://genomewiki.ucsc.edu/index.php/Chains_Nets
    - UCSC Genome Browser Wiki: **Same species lift over construction**
      https://genomewiki.ucsc.edu/index.php?title=Same_species_lift_over_construction
    - UCSC Genome Browser Wiki　**SameSpeciesChainNet.sh**（chain/net 構築スクリプト）
      https://genomewiki.ucsc.edu/images/d/d3/SameSpeciesChainNet.sh.txt
    - UCSC Genome Browser Wiki　**SameSpeciesBlatSetup.sh**（BLAT の設定スクリプト）
      https://genomewiki.ucsc.edu/images/9/91/SameSpeciesBlatSetup.sh.txt
    - UCSC Genome Browser Wiki　**BlatJob.csh**（BLAT ジョブの実行スクリプト）
      https://genomewiki.ucsc.edu/images/f/fa/BlatJob.csh.txt

---


## リフトオーバーの仕組み {#how-liftover-is-performed}

入力として、次の 2 つを用意します。

- 変換する座標（例　要約統計量の SNP の位置）
- 変換元ゲノムから変換先ゲノムへのアラインメントを記述した chain ファイル

リフトオーバーツールは次の順に処理します。

1. 変換元の座標を含む chain を探します。
2. その chain 内で該当するアラインメントブロックを特定します。
3. 必要に応じて位置のずれ、鎖の向きの変化、逆位などを考慮して座標を調整します。
4. 変換先ゲノム上の対応する座標を出力します。

次のいずれかに当てはまると、座標を変換できません。

- 対応する適切な chain がありません。
- 座標がアラインメントされていない領域にあります。  

**リフトオーバーに失敗**した位置は、報告するか解析から除外してください。

代表的なツール

- UCSC `liftOver`
- CrossMap
- Picard `LiftoverVcf`

---




## スコア {#scores}

各 chain には、アラインメントの信頼性の目安となる**スコア**があります。

スコアには通常、以下の要素が反映されます。

- アラインメントされた塩基数
- 一致・不一致の程度
- ギャップや再編成に対するペナルティ

スコアが重要な理由

- 重複などにより、同じ領域が複数の chain に現れることがあります。
- リフトオーバーでは、条件に合う中で**最もスコアの高い chain** が優先されます。
- スコアの低い chain は副次的な対応として扱われます。

スコアが高くても、生物学的に正しいとは限りません。  
スコアが反映するのは**配列レベルの類似性**です。

---

## リフトオーバーが失敗する主な原因 {#common-reasons-for-liftover-failures}

| 観察される結果 | 主な仕組み | hg19 と hg38 の違い | 典型的なゲノム領域 | GWAS での影響 |
| ------------------------------------------------ | -------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------- | ---------------------------------------------- |
| **変換失敗（出力座標なし）** | 有効な chain がない | hg19 の領域に対応する相同配列や連続した chain が hg38 にない | テロメア、セントロメア周辺、アセンブリのギャップ | 変換時に変異が除外される |
| | セントロメアやギャップの再定義 | hg38 でセントロメアやギャップが再構成または再配置された | セントロメアの両側 | 要約統計量の変換失敗率が高くなる |
| | 曖昧な対応を除外 | hg19 の座標が hg38 の複数の座位に対応し、保守的なツールでは除外される | 分節重複、免疫関連座位、嗅覚受容体（OR）遺伝子クラスター | 変換後のデータから変異が抜ける |
| | ALT コンティグを無視 | ツールが使わない ALT やデコイのコンティグにのみ対応先がある | HLA、多型の多い領域 | UCSC liftOver では変換できなくても dbSNP に登録がある |
| | 座標系の誤り | 0 始まりと 1 始まりの取り違えや区間の解釈ミス | どの座位でも起こる | 見かけ上の変換失敗やアレルの不一致 |
| **1 対多の対応（曖昧）** | 分節重複の解消 | hg38 では重複配列やパラログの配列がより明確に区別される | 免疫関連遺伝子クラスター、サブテロメア領域 | ツールが候補を除外するか、任意の 1 つを選ぶことがある |
| | 染色体間の重複 | 重複配列が複数の染色体に再配置された | セントロメア周辺の重複 | 染色体が変わって見える、または対応が曖昧になる |
| **多対 1 の対応（座標の集約）** | アセンブリの修正・統合 | hg19 で冗長だった配列や誤って組み立てられた配列が hg38 で除かれた | 分節重複、反復配列 | hg19 の複数の変異が hg38 の同じ位置に対応する |
| | 挿入・欠失に伴う座標の圧縮 | hg38 の欠失により hg19 の隣接位置が同じアンカーに対応して見える | 挿入・欠失の多い領域 | 変換後に座標が重複する |
| | 変異の正規化 | hg19 で表記が異なる変異が hg38 で正規化され、同じ変異になる | 挿入・欠失、左寄せで正規化された座位 | 重複の除去が必要になる |
| **染色体の変更** | 誤ったアセンブリの修正 | hg19 で誤った染色体に置かれた配列が hg38 で修正された | 反復・重複領域 | 変異が別の染色体に対応する |
| **区間の分割・除外** | 区間内に chain の切れ目がある | 区間の一部しか連続して対応しない | 構造変異の境界 | minMatch を満たさない区間は除外される |
| **明確な 1 対 1 の対応** | 一意で安定した配列 | 領域に変化がなく、一意にアラインメントできる | ユークロマチン領域の大部分 | 後続の GWAS で利用しやすい |



hg19 から hg38 への変換を例に、実際に何が起きるかを考えます。

chain ファイルを使って hg19 から hg38 に座標や区間を対応付けるとき、
**一意で信頼できる一貫した対応**が得られないと、リフトオーバーに失敗することがあります。
以下では、特に GWAS で問題になりやすい hg19 から hg38 への変換の例を取り上げます。

---

## UCSC liftOver と NCBI Genome Remapping の違い {#ucsc-liftover-vs-ncbi-genome-remapping}

**（1）手法の違い**　UCSC liftOver は、あらかじめ計算されたゲノム間のアラインメントを chain として利用し、座標を変換します。NCBI Genome Remapping（ReMap）は NCBI のゲノムアラインメントに基づいて、あるアセンブリ上の領域を別のアセンブリに対応付けます。GRCh37 から GRCh38 への移行時には、dbSNP の再マッピングに変異の両側の配列情報も使われました。

**（2）変換結果が異なる理由**　UCSC liftOver の既定の設定は保守的です。例えば、同一種内では高い一致率と一意の対応を要求し、明確な 1 対 1 の対応を残すために曖昧な対応や複数箇所への対応を除外することがあります。一方、GRCh38 などで代替配列（ALT）を考慮する方法では、複数の配置や ALT 上の配置を残して曖昧さを明示する場合があります。この違いは、UCSC liftOver で変換できなかった変異にも dbSNP では GRCh38 の座標が付いていることがある理由の一つです。

---


### 主な参考資料 {#key-references}

- **NCBI Insights: NCBI Remap**　ゲノムアラインメントに基づいて、ある配列上の領域を別の配列に対応付ける方法を説明しています。  
   https://ncbiinsights.ncbi.nlm.nih.gov/2014/01/16/ncbis-genome-remapping-service-assists-in-the-transition-to-the-new-human-genome-reference-assembly-grch38/

- **Ensembl blog（dbSNP と GRCh38）**　GRCh37 から GRCh38 への移行時に、複数の位置に対応した変異を **dbSNP に登録された両側の配列情報**を用いて再マッピングしたことを説明しています。  
   https://www.ensembl.info/2014/07/30/variation-annotation-for-grch38/

---

## hg19 の複数の位置が hg38 の同じ位置に変換される理由 {#why-multiple-hg19-positions-liftover-to-the-same-hg38-position}

これはアセンブリ間の実際の違いを反映した**想定される結果**で、
ソフトウェアのバグとは限りません。主な仕組みを**簡単な例**で説明します。

> 表記について
>
> - hg19 の位置は 1 始まりの 1 塩基の座標で示します。
> - 「→」の右側は hg38 への変換結果です。
> - いずれも説明用の模式例で、特定の座位を示したものではありません。

---

### 1. hg38 で統合または短縮された領域（アセンブリの修正） {#1-collapsed-or-shortened-regions-in-hg38-assembly-correction}

hg38 では次のような領域が修正されました。

- 過剰に伸長していた領域
- 冗長な領域
- 誤って組み立てられていた領域

hg19 に余分な塩基や重複した塩基があり、hg38 でそれらが除去された場合、
その部分は実質的に hg38 の方が短くなります。
このため、hg19 の複数の座標が hg38 の同じ座標に対応することがあります。

**模式例（重複した区間の統合）**

```text
hg19 sequence (misassembled / duplicated):
... A B C [D E F] [D E F] G H ...
        ^ copy1    ^ copy2

hg38 sequence (corrected, only one copy retained):
... A B C [D E F] G H ...
```

座標の対応例を示します。

- hg19:pos=1000（コピー 1 の D）→ hg38:pos=2000（D）
- hg19:pos=1003（コピー 2 の D）→ hg38:pos=2000（D）　✅ 多対 1

**結果**　hg19 にあった余分な塩基や区間が hg38 では独立した位置として存在しないため、
多対 1 の対応が生じます。

---

### 2. 反復配列の圧縮と重複の解消（複数コピーから 1 座位へ） {#2-repeat-compression-and-duplication-resolution-multi-copy-ambiguity-one-locus}

hg19 には次のような問題がありました。

- 反復配列がまとめられている、またはコピー数が正確でない
- 重複配列の配置が難しい

hg38 では次のような変化があります。

- 反復配列の表現とアラインメントが改善されています。
- 一部の chain で最も支持される対応先が一つにまとまることがあります。
  また、後続の処理で正規化や重複除去によって一つにまとめられる場合もあります。

特に反復配列が同程度によくアラインメントされるときに、
見かけ上の多対 1 の対応が生じることがあります。

**模式例（hg19 のほぼ同じ 2 つの反復配列が、hg38 で同じ最適な座位に対応する場合）**

```text
hg19:
... [ATATATAT] ........ [ATATATAT] ...
    R1                  R2

hg38 (or the chain’s best-supported mapping):
... [ATATATAT] ...
    R
```

座標の対応例

- hg19:pos=50010（R1 の A）→ hg38:pos=80010（A）
- hg19:pos=90010（R2 の A）→ hg38:pos=80010（A）　✅ 多対 1

**実務上の注意**

- ツールによっては、このような対応を**曖昧なマッピング**（複数箇所への対応）と判定し、
  一方または両方を除外する場合があります。

- ツールの出力段階で結果が異なっていても、
  **変換後の重複除去や正規化**によって多対 1 になることがあります。

---

### 3. 挿入・欠失と座標の圧縮（hg19 の隣接する塩基が hg38 の 1 塩基に対応する場合） {#3-indels-and-coordinate-compression-adjacent-hg19-bases-map-onto-one-hg38-base}

ビルド間の挿入や欠失は、次のような現象を引き起こすことがあります。

- hg19 で隣接する複数の塩基が hg38 の同じ塩基に対応して見えます。
- 挿入・欠失の近傍や低複雑度配列でよく見られます。

chain に基づくアラインメントにはギャップが含まれます。
ギャップの境界をアンカーで表す模式図では、変換元の複数の位置が同じ変換先のアンカーに対応することがあります。
ただし、ギャップ内の各塩基を変換先の配列に直接アラインメントできるという意味ではありません。

#### 3.1 hg38 側の欠失（hg19 に余分な塩基がある場合） {#31-deletion-in-hg38-hg19-has-extra-bases}

```text
hg19:
... A C T [G G G] T A ...
        ^ extra in hg19

hg38 (deletion of "GGG"):
... A C T T A ...
```

欠失したブロック付近の対応を模式的に示します。

- hg19:pos=1200（欠失ブロック直前の塩基）→ hg38:pos=3400
- hg19:pos=1201 (G) → hg38:pos=3400
- hg19:pos=1202 (G) → hg38:pos=3400
- hg19:pos=1203 (G) → hg38:pos=3400
- hg19:pos=1204（ブロック直後の塩基）→ hg38:pos=3401

この例では、hg19 の複数の位置がアラインメントのアンカーを示す
同じ hg38 座標に集まっています。✅ 多対 1

#### 3.2 異なる表記の変異が正規化後に一つにまとまる場合 {#32-different-variant-representations-collapse-after-normalization}

hg19 での同じ挿入・欠失の 2 通りの表記を考えます。

- 変異 A　pos=100, REF=AT, ALT=A（T の欠失）
- 変異 B　pos=101, REF=T, ALT=-（同じ欠失を別の方法で表記）

hg38 に変換し、左寄せで正規化します。

- どちらも pos=500, REF=AT, ALT=A になる場合があります。

見かけ上は「hg19 の 2 つの位置 → hg38 の 1 つの位置」ですが、この例の原因は
**変異の表記と正規化**にあります。必ずしも chain 上での座標の圧縮が原因とは限りません。

---

## UCSC の LiftOver ツール {#ucsc-liftover-tool}

UCSC の LiftOver ツールのインストール方法、使い方、実行例は [LiftOver.md](LiftOver.md) を参照してください。

---


## 参考文献 {#references_1}

- Kent WJ et al. *The Human Genome Browser at UCSC*. Genome Research, 2002.  
- Kent WJ et al. *The UCSC Genome Browser Database: update papers*. Nucleic Acids Research.  
- UCSC Genome Browser Wiki: **Chains and Nets**  
  https://genomewiki.ucsc.edu/index.php/Chains_Nets  
- UCSC Genome Browser Wiki: **Same species lift over construction**  
  https://genomewiki.ucsc.edu/index.php?title=Same_species_lift_over_construction  
- UCSC Genome Browser Wiki　**SameSpeciesChainNet.sh**（chain/net 構築スクリプト）  
  https://genomewiki.ucsc.edu/images/d/d3/SameSpeciesChainNet.sh.txt  
- UCSC Genome Browser Wiki　**SameSpeciesBlatSetup.sh**（BLAT の設定スクリプト）  
  https://genomewiki.ucsc.edu/images/9/91/SameSpeciesBlatSetup.sh.txt  
- UCSC Genome Browser Wiki　**BlatJob.csh**（BLAT ジョブの実行スクリプト）  
  https://genomewiki.ucsc.edu/images/f/fa/BlatJob.csh.txt  
- Zhao H et al. *A comprehensive evaluation of genome coordinate liftover tools*. NAR Genomics and Bioinformatics, 2020.

## 訂正履歴 {#correction}
- **2026-12-21 · B02** リポジトリでは章のディレクトリ、サイトでは各ページにリンクするようにしました。
- **2026-12-21** リストが正しく表示されるよう Markdown の空行を調整しました。
