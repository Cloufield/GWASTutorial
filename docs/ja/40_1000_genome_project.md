# 1000 ゲノムプロジェクト {#1000-genomes-project}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../40_1000_genome_project/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## 歴史 {#history}

---


### HapMap プロジェクト {#hapmap-project}

![HapMap プロジェクト](https://www.broadinstitute.org/files/styles/large/public/generic-pages/images/circle/031218_hapmap_300_0.png?itok=DesxJ6Fo)

*出典 [Broad Institute](https://www.broadinstitute.org/files/styles/large/public/generic-pages/images/circle/031218_hapmap_300_0.png?itok=DesxJ6Fo)*

**国際 HapMap プロジェクト**は、ヒトゲノムのハプロタイプ地図を作るために 2002 年に始まった共同研究です。関連解析に役立てるため、さまざまな集団でよく見られる遺伝的変異の組み合わせ（ハプロタイプ）を同定し、カタログ化することを目指しました。

- **HapMap フェーズ 1**（2005 年）。4 集団（YRI、CEU、CHB、JPT）の 269 人で約 100 万 SNP を調べました。
- **HapMap フェーズ 2**（2007 年）。同じ集団で約 310 万 SNP に拡張しました。
- **HapMap フェーズ 3**（2010 年）。11 集団の 1,184 人で約 160 万 SNP を調べ、世界の多様な集団をより広く含めました。

HapMap プロジェクトは次の点で重要な役割を果たしました。

- ゲノムワイド関連解析（GWAS）のためのタグ SNP の同定
- 集団ごとの連鎖不平衡パターンの理解
- インピュテーション用の参照データの提供
- 集団遺伝学研究の基盤の整備

---


### 1000 ゲノムプロジェクト {#1000-genomes-project_1}


![1000 ゲノムプロジェクト](https://www.internationalgenome.org/sites/1000genomes.org/files/documents/1000-genomes-map_11-6-12-2_750.jpg)

*出典 [1000 Genomes Project / IGSR](https://www.internationalgenome.org/sites/1000genomes.org/files/documents/1000-genomes-map_11-6-12-2_750.jpg)*

**1000 ゲノムプロジェクト**は、HapMap に続いて 2008 年に始まりました。より高い解像度でヒトの遺伝的変異を網羅的に記録することが目標でした。HapMap はコモン変異を中心に扱いましたが、1000 ゲノムプロジェクトでは多様な集団でコモン変異と希少変異の両方を調べました。

**主な節目を紹介します。**

- **パイロット研究の論文（2010 年）**には 3 集団の 179 人を対象とした低深度シーケンシングが含まれます。
- **フェーズ 1 の論文（2012 年）**では 14 集団の 1,092 人の結果が報告されました。
- **フェーズ 3**（2015 年）。最終段階では 26 集団の 2,504 人を調べ、当時最も包括的なヒト遺伝的変異カタログを作成しました。

1000 ゲノムプロジェクトの主な成果は次のとおりです。

- 希少変異を含む数百万の未知の変異を同定しました。
- 高品質なインピュテーション用参照パネルを提供しました。
- 集団別に変異頻度を推定できるようにしました。
- SNP アレイからシーケンシングに基づく研究への移行を促しました。
- インピュテーション精度を高めるために位相を推定したハプロタイプデータを作成しました。

両プロジェクトの参照データは GWAS の基盤となり、次のような研究を支えています。

- 直接測定していない変異のインピュテーション
- 集団別アレル頻度の把握
- ファインマッピングと機能アノテーション
- 集団構造と遺伝的多様性の研究

---


## 1000 ゲノムプロジェクトを使う理由 {#why-use-1000-genomes-project}

1000 ゲノムプロジェクト（1KG）は今も遺伝学研究で広く使われる参照パネルの一つです。主な理由を紹介します。

---


### 1. **包括的な変異カタログ** {#1-comprehensive-variant-catalog}
- **8,800 万を超える遺伝的変異**（SNP 8,470 万、挿入・欠失 360 万、構造変異 6 万）を含みます。
- コモン変異（頻度 1% 以上）と希少変異（コード領域では 0.1～0.5%）を含みます。
- 多様な集団におけるヒトの遺伝的変異を幅広く収録しています。

---


### 2. **高品質なインピュテーション用参照パネル** {#2-high-quality-imputation-reference}
- **位相推定済みハプロタイプデータ**により、GWAS で未測定の変異を高精度に推定できます。
- 直接測定していない変異も解析でき、検出力の向上が期待できます。
- IMPUTE2、Minimac、Beagle など多くのソフトウェアが対応しています。
- 従来の HapMap よりサンプル数が多く、シーケンシングデータに基づくため、推定精度が向上しました。

---


### 3. **集団の多様性** {#3-population-diversity}
- 5 地域（アフリカ、南北アメリカ、東アジア、ヨーロッパ、南アジア）の **26 集団**を含みます。
- 集団別のアレル頻度を推定できます。
- 集団構造や集団混合の研究に役立ちます。
- 集団別に層別化した解析や祖先集団特異的な変異の発見に利用できます。

---


### 4. **公開データと充実した資料** {#4-publicly-available-and-well-documented}
- **無料で公開**されています。再利用や再配布の際には提供元の条件も確認してください。
- IGSR、EBI、NCBI、AWS などから利用できます。
- 詳細な資料とメタデータがあります。
- コミュニティによる支援や定期的な更新があります。

---


### 5. **他のリソースとの統合** {#5-integration-with-other-resources}
- dbSNP、ClinVar、gnomAD などの主要データベースと互換性があります。
- 多くの集団遺伝学データベースで参照データとして使われています。
- ENCODE、Roadmap Epigenomics などの機能ゲノムデータと組み合わせやすい形式です。

---


### 代表的な用途 {#common-use-cases}

- **GWAS のインピュテーション**。症例対照研究や量的形質の研究で未測定の遺伝子型を推定します。
- **集団遺伝学**。遺伝的多様性、集団構造、集団の歴史を研究します。
- **変異アノテーション**。集団別のアレル頻度を調べ、変異の解釈に役立てます。
- **ファインマッピング**。関連領域内の原因変異を絞り込みます。
- **品質管理**。集団頻度を使って変異を選別し、データの品質を評価します。
- **祖先集団の解析**。遺伝的な祖先集団や集団混合を推定します。

---


## 重要用語 {#key-terms}

HapMap、1000 ゲノムプロジェクト（1KG）、祖先集団

---


## データのダウンロード {#download-data}

---


### HapMap フェーズ 3 {#hapmap-phase-3}

- **NCBI FTP（HapMap の全リリース）** [https://ftp.ncbi.nlm.nih.gov/hapmap/](https://ftp.ncbi.nlm.nih.gov/hapmap/)
- **フェーズ III 遺伝子型（2010 年 5 月版）** [https://ftp.ncbi.nlm.nih.gov/hapmap/genotypes/2010-05_phaseIII/](https://ftp.ncbi.nlm.nih.gov/hapmap/genotypes/2010-05_phaseIII/)
- **概要と資料** [NCBI dbGaP / HapMap](https://www.ncbi.nlm.nih.gov/variation/research/hapmap/)

---


### 1000 ゲノムプロジェクト（1KG） {#1000-genomes-project-1kg}

- **IGSR（サンプルとデータの閲覧）** [https://www.internationalgenome.org/data](https://www.internationalgenome.org/data)
- **EBI FTP（プロジェクトファイル、VCF、パネル）** [https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/)
- **NCBI FTP ミラー** [https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/](https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/)

---


## 参考文献 {#references}

---


### HapMap プロジェクト {#hapmap-project_1}

1. **International HapMap Consortium.** A haplotype map of the human genome. *Nature* **437**, 1299-1320 (2005). [doi:10.1038/nature04226](https://doi.org/10.1038/nature04226)

2. **International HapMap Consortium.** A second generation human haplotype map of over 3.1 million SNPs. *Nature* **449**, 851-861 (2007). [doi:10.1038/nature06258](https://doi.org/10.1038/nature06258)

3. **International HapMap 3 Consortium.** Integrating common and rare genetic variation in diverse human populations. *Nature* **467**, 52-58 (2010). [doi:10.1038/nature09298](https://doi.org/10.1038/nature09298)

---


### 1000 ゲノムプロジェクト {#1000-genomes-project_2}

4. **1000 Genomes Project Consortium.** A map of human genome variation from population-scale sequencing. *Nature* **467**, 1061-1073 (2010). [doi:10.1038/nature09534](https://doi.org/10.1038/nature09534)

5. **1000 Genomes Project Consortium.** An integrated map of genetic variation from 1,092 human genomes. *Nature* **491**, 56-65 (2012). [doi:10.1038/nature11632](https://doi.org/10.1038/nature11632)

6. **1000 Genomes Project Consortium.** A global reference for human genetic variation. *Nature* **526**, 68-74 (2015). [doi:10.1038/nature15393](https://doi.org/10.1038/nature15393)

## 訂正 {#correction}

- **2026-12-21 · A56** パイロット研究とフェーズ 1 の論文を区別しました。
- **2026-12-21** Markdown のリスト表示を修正しました。
