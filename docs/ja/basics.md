# 学習前に確認しておきたい知識 {#recommended-prerequisite-knowledge}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../basics/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


## 予備知識を身につけるための教材 {#suggested-background-reading}

人類遺伝学、集団遺伝学、ゲノム科学、統計学を初めて学ぶ方は、GWASTutorial に入る前に入門教材に目を通しておくと理解しやすくなります。

---


### 人類遺伝学とゲノム科学 {#human-genetics-and-genomics}

- **Thompson & Thompson Genetics and Genomics in Medicine**  
  人類遺伝学とゲノム科学の標準的な教科書です。ヒトの遺伝的多様性、疾患の遺伝学、現代のゲノム科学を体系的に学びたい方に適しています。

- **Human Molecular Genetics** (Strachan et al.)  
  遺伝子、ゲノム、遺伝的変異、分子機構をより深く掘り下げた発展的な教科書です。基礎を学んだ後、概念の理解を深めたい方に向いています。

---


### 集団遺伝学 {#population-genetics}
- **A Primer of Population Genetics and Genomics** (Daniel L. Hartl)  
  アレル頻度、ハーディ・ワインベルグ平衡、遺伝的浮動、自然選択、集団構造などの基本を簡潔に解説した入門書です。アレル頻度、連鎖不平衡（LD）、集団の層別化の理解が重要な GWAS の予習に特に役立ちます。

- **[EPI 511, Advanced Population and Medical Genetics](https://alkesgroup.broadinstitute.org/EPI511)** (Alkes Price, Harvard School of Public Health)  
  集団遺伝学、遺伝統計学、ヒトの疾患遺伝学に関連するテーマを扱う大学院の授業で、講義や教材が公開されています。

---


### 統計学 {#statistics}
- **Penn State STAT 501 course notes**  
  回帰分析と統計的推測を実践的に学べる無料の入門教材です。多くの方にとって、GWAS に進む前の準備として十分な内容です。

- **StatQuest**  
  統計学の重要な概念を図や直感的な例で説明する初心者向けの動画です。GWAS で頻出する線形回帰、ロジスティック回帰、P 値、多重検定、主成分分析などをわかりやすく学べます。体系的な統計学の学習と併用すると、解析前に直感を養うのに役立ちます。

---


## GWAS の前に押さえたい基本事項 {#minimal-topics-to-know-before-learning-gwas}

GWASTutorial を始める前に、以下の項目を確認しておきましょう。

---


### 1. 分子生物学とゲノムの基礎 {#1-molecular-and-genome-basics}
分子生物学の基本概念とゲノムの構成を確認します。

- DNA
- RNA
- 遺伝子
- ゲノム
- 染色体
- 常染色体
- 性染色体
- X染色体
- Y染色体
- ミトコンドリア DNA
- ゲノム領域
- 遺伝子座
- ゲノム上の位置

---


### 2. 遺伝的変異 {#2-genetic-variation}
変異の基本的な種類と表記法を確認します。

- 変異
- 多型
- 一塩基多型（SNP）
- 一塩基変異（SNV）
- 挿入・欠失（indel）
- 構造変異
- 突然変異
- アレル
- 参照アレル
- 代替アレル
- rsID

---


### 3. 遺伝子型と遺伝のしくみ {#3-genotypes-and-inheritance}
遺伝子型の構成とその伝わり方を理解するための概念です。

- 遺伝子型
- ハプロタイプ
- 二倍体
- 一倍体
- ホモ接合
- ヘテロ接合
- ヘミ接合
- 組換え
- 連鎖

---


### 4. 形質と集団遺伝学 {#4-traits-and-population-genetics}
集団の中で形質や変異がどのように分布するかを考えるための基礎です。

- 表現型
- 形質
- 二値形質
- 量的形質
- アレル頻度
- 遺伝子型頻度
- ハーディ・ワインベルグ平衡（HWE）
- 遺伝率
- 浸透率
- 遺伝的祖先
- 集団の層別化
- 血縁関係
- 主成分分析（PCA）

---


### 5. 統計学と関連解析 {#5-statistics-and-association-analysis}
GWAS でよく使う統計学の基本概念です。

- 平均
- 分散
- 標準偏差
- 確率分布
- 相関
- 線形回帰
- ロジスティック回帰
- 効果量
- 標準誤差
- 信頼区間
- 仮説検定
- P 値
- 多重検定補正

現在の標準的な GWAS やその後の解析では、次の項目の基礎知識も役立ちます。

- 線形混合モデル（LMM）
- 一般化線形混合モデル（GLMM）
- ランダム効果
- 分散成分
- ベイズ統計学
- 事後確率
- 信用集合
- ファインマッピングの考え方

---


### 6. ジェノタイピングとシーケンシングの技術 {#6-genotyping-and-sequencing-technologies}
遺伝データをどのように取得するかを確認します。

- SNP アレイ
- ジェノタイピング
- インピュテーション
- 次世代シーケンシング（NGS）
- 全ゲノムシーケンシング（WGS）
- 全エクソームシーケンシング（WES）

---


### 7. 研究デザインとデータの扱い {#7-study-design-and-data-handling}
GWAS データの整理や解析に必要な知識です。

- サンプル
- 変異単位のデータ
- 共変量
- 症例対照研究
- 量的形質の研究
- 品質管理（QC）
- 欠損
- マイナーアレル頻度（MAF）
- ゲノムビルド
- 参照ゲノム

---


### 8. ゲノムの参照データとこれまでの主要プロジェクト {#8-genomic-references-and-historical-resources}
人類遺伝学で使われる代表的な参照リソースと関連する概念を確認します。

- HapMap
- 1000 ゲノムプロジェクト（1KG）
- 連鎖不平衡（LD）
- 参照パネル

UMAP などの低次元で可視化する手法が役立つ場面もありますが、標準的な GWAS を学ぶための必須知識ではありません。

## 修正履歴 {#correction}

- **2026-12-21 · B01** YAML のフロントマターと誤認されていた先頭の区切り線を削除しました。
- **2026-12-21** リストが正しく表示されるように Markdown の行間を調整しました。
