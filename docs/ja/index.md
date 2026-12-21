# GWASTutorial 日本語版 {#gwastutorial}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


<a href="https://sites.google.com/edu.k.u-tokyo.ac.jp/kamatanilab/"><img width="400" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/3a188b0f-b693-4cd1-819f-50c4e9ebf816" style="float: left; margin-right: 20px; margin-bottom: 10px;"></a>


このチュートリアルは、東京大学の [Laboratory of Complex Trait Genomics](https://sites.google.com/edu.k.u-tokyo.ac.jp/kamatanilab/) が大学院の授業 `Basic Seminar II` で使用する、複雑形質のゲノム解析の実習教材です。詳しくは[この教材について](99_About.md)をご覧ください。ご質問やご提案は [GitHub Issues](https://github.com/Cloufield/GWASTutorial/issues) にお寄せください。

---

<div class="gwas-intro" markdown="1">
<div markdown="1">

## GWAS とは？ {#what-is-gwas}

ゲノムワイド関連解析（Genome-Wide Association Study、GWAS）では、ゲノム全体にわたって**遺伝的変異**（主に一塩基多型、SNP）と**形質**の**関連**を調べ、複雑な形質や疾患に関わる遺伝的要因を探ります。

[![GWAS のワードクラウド](../images/wordcloud.png)](../images/wordcloud.png)

</div>
<div markdown="1">

## なぜ GWAS と遺伝統計学を学ぶのでしょうか？ {#why-study-gwas-and-statistical-genetics}

GWAS と遺伝統計学は、ヒトの生物学や医学に対する私たちの理解を大きく変えてきました。現代の遺伝学研究の基盤として、頻度の高い疾患の遺伝的リスク因子の発見、発症機序の解明、多遺伝子リスク予測による個別化医療の推進、新たな創薬標的の探索に役立っています。

遺伝データの規模が急速に拡大し、精密医療が普及するにつれて、ゲノム科学、医学、公衆衛生、バイオテクノロジーに携わる研究者にとって、これらの専門知識はますます重要になっています。

</div>
<div markdown="1">

## AI 時代になぜ GWAS を学ぶのでしょうか？ {#why-learn-gwas-in-the-era-of-ai}

AI を使うと遺伝解析の多くの作業を自動化できます。GWAS と遺伝統計学の基礎を身につけておくと、AI が出した結果を批判的に吟味し、既存の手法の限界を理解できます。

その理解は、新しい AI 手法を開発するヒントにもなります。個々の手法を改良することから、将来、遺伝統計解析の一連の工程をすべて置き換えられるかもしれないエンドツーエンドモデルを探究することまで、さまざまな可能性があります。

</div>
</div>

---

## 学習目標 {#study-aim}

この教材では、解説と実習を通じて GWAS と複雑形質のゲノム解析を体系的に学びます。次のことができるようになるのが目標です。

- GWAS の基本概念と解析手法を理解する
- データの品質管理と関連検定を行う
- GWAS の結果を解釈し、可視化する
- 遺伝率の推定、ファインマッピング、ポリジェニックリスクスコアの算出など、GWAS 後の解析を行う
- 現代の遺伝学研究に必要な計算ツールと統計手法を使いこなす

**初めての GWAS** · [環境構築](80_miniconda.md#first-gwas) → [サンプルデータ](01_Dataset.md#download) → [品質管理](04_Data_QC.md#sample-script) → [PCA](05_PCA.md#sample-script) → [関連解析](06_Association_tests.md#sample-script) → [可視化](Visualization.md)

---


## 目次 {#contents}

<div class="gwas-map" role="navigation" aria-label="GWAS の学習の流れ" markdown="1">

[コマンドラインの基礎](02_Linux_basics.md)

<div markdown="1">

**[GWAS の準備](#pre-gwas)**

- [品質管理](04_Data_QC.md)
- [PCA](05_PCA.md)
- [フェージング](Phasing.md)
- [インピュテーション](Imputation.md)

</div>
<div markdown="1">

**[GWAS](#gwas)**

- [線形モデル](06_Association_tests.md#association-testing-basics)
- [可視化](Visualization.md)
- [線形混合モデル](33_linear_mixed_model.md)
- [全ゲノム回帰](32_whole_genome_regression.md)

</div>
<div markdown="1">

**[GWAS 後の解析](#post-gwas)**

- [LD スコア回帰](08_LDSC.md)
- [共局在解析](17_colocalization.md)
- [ファインマッピング](12_fine_mapping.md)
- [PRS](10_PRS.md)

</div>

[GWAS 関連トピック](#topics)

</div>

<div class="course-index" markdown="1">

### ホーム {#home}

- [はじめに](00_Introduction.md)<br>GWAS と複雑形質のゲノム解析を理解するための基礎知識を学びます。
- [データセットと参照パネル](datasets.md)<br>GWAS 要約統計量、LD 参照パネル、ゲノムビルド、検証済みのダウンロード先を章ごとに確認できます。

### コマンドラインツールと Linux {#command-line-tools-linux}

- [Linux コマンドラインの基礎](02_Linux_basics.md)<br>初めてコマンドラインを使う方に向けて、Linux の基本とよく使うコマンドを紹介します。

### GWAS の準備 {#pre-gwas}

- [1000 ゲノムプロジェクト](40_1000_genome_project.md)<br>ヒトの遺伝的変異を網羅的に収録したカタログで、GWAS やインピュテーションの参照データとして利用できます。
- [サンプルデータ](01_Dataset.md)<br> 1000 ゲノムプロジェクトの東アジア集団 504 人のデータを使って実習します。
- [データ形式](03_Data_formats.md)<br>解析を始める前に、データの中身を把握しましょう。配列、遺伝子型、アレルのドサージを保存する代表的な形式を紹介します。
- [データの品質管理](04_Data_QC.md)<br>未処理の遺伝子型データには、誤りや無効な値、欠測値がよく含まれます。PLINK を使って品質管理を行います。
- [主成分分析（PCA）](05_PCA.md)<br>主成分分析で集団構造を調べます。
- [フェージング](Phasing.md)<br>変異が父母のどちらに由来する染色体上にあるかを推定し、ハプロタイプを決めます。
- [インピュテーション](Imputation.md)<br>参照パネルと連鎖不平衡のパターンから、直接測定していない変異の遺伝子型を予測します。

### GWAS {#gwas}

- [関連検定](06_Association_tests.md)<br>品質管理の後、シミュレーションで作った二値形質（症例・対照）について、PLINK のロジスティック回帰モデルで初めての関連検定を行います。
- [可視化](Visualization.md)<br>関連検定で得た要約統計量から、Python パッケージ gwaslab を使ってマンハッタンプロット、Q-Q プロット、領域別関連プロットを描きます。
- [線形混合モデル（LMM）](33_linear_mixed_model.md)<br>GWAS で集団構造、潜在的な血縁関係、交絡を考慮する統計モデルです。
- [GWAS における非線形モデル](43_nonlinear_gwas.md)<br>遺伝的相互作用や変異集合の検定を通じて、非線形効果をどう捉えるかを学びます。
- [REGENIE を使った全ゲノム回帰](32_whole_genome_regression.md)<br>複数の表現型を対象とする大規模 GWAS に適した、計算効率の高い手法です。
- [希少変異の関連検定](34_rare_variant.md)<br>遺伝子や領域ごとに複数の変異の情報をまとめて、希少変異と形質との関連を検定します。
- [鞍点近似（SAIGE）](35_saddlepoint_approximation.md)<br>症例数と対照数の偏りが大きい二値形質の検定で、鞍点近似により P 値を精度よく計算します。

### GWAS 後の解析 {#post-gwas}

- [ANNOVAR と VEP による変異アノテーション](07_Annotation.md)<br>遺伝子上の位置、機能への影響、集団内の頻度などの情報を変異に付与します。
- [GCTA-GREML による SNP 遺伝率の推定](14_gcta_greml.md)<br>解析対象の全 SNP で説明できる表現型分散の割合を線形混合モデルで推定します。
- [LDSC による LD スコア回帰（単一形質・形質間・層別）](08_LDSC.md)<br>GWAS 要約統計量から遺伝率、遺伝相関、細胞種特異性を推定します。
- [MAGMA による遺伝子・遺伝子セット解析](09_Gene_based_analysis.md)<br>遺伝子内の変異のシグナルをまとめ、遺伝子や遺伝子セット単位で関連を検定します。
- [SuSiE によるファインマッピング](12_fine_mapping.md)<br>有意な関連を示すゲノム領域から、原因である可能性の高い変異を一つまたは複数絞り込みます。
- [メタ解析](11_meta_analysis.md)<br>複数の GWAS の結果を統合し、検出力と効果量の推定精度を高めます。
- [ポリジェニックリスクスコア](10_PRS.md)<br>形質に関連する変異のアレル数を効果量で重み付けして足し合わせ、遺伝的リスクをスコア化します。
- [メンデルランダム化](16_mendelian_randomization.md)<br>遺伝的変異を操作変数として用い、曝露とアウトカムの因果関係を推論します。
- [条件付き解析](18_Conditioning_analysis.md)<br>最も強い関連を示す変異をモデルに加え、同じ遺伝子座で独立した関連シグナルを探します。
- [共局在解析](17_colocalization.md)<br>あるゲノム領域で二つの形質が同じ原因変異を共有するかを調べ、因果推論の手がかりを得ます。
- [TWAS](21_twas.md)<br>トランスクリプトームワイド関連解析では、予測した遺伝子発現量を用いて形質に関連する遺伝子を探します。

### トピック {#topics}

- [連鎖不平衡（LD）](19_ld.md)<br>異なる遺伝子座のアレルの組み合わせが独立でない現象です。GWAS の結果を理解するうえで重要な概念です。
- [chrX、chrY、chrMT](57_chrX.md)<br>倍数性、偽常染色体領域、性別の確認、ドサージの符号化を扱います。
- [遺伝率の考え方](13_heritability.md)<br>表現型のばらつきのうち、遺伝的な違いでどの程度を説明できるかを学びます（広義・狭義の遺伝率）。
- [GWAS の検出力解析](20_power_analysis.md)<br>サンプルサイズ、効果量、アレル頻度、有意水準から、関連を検出できる確率を計算します。
- [勝者の呪い](15_winners_curse.md)<br>有意性の閾値で変異を選ぶと、遺伝的効果の大きさが系統的に過大評価される現象です。
- [研究デザインと表現型の定義](../27_study_design/)<br>症例と対照の選び方、共変量、形質の変換、表現型の品質管理を学びます。
- [血縁関係とサンプル構成](28_relatedness.md)<br>血縁のあるサンプルの同定や重複の扱いを学び、家系ベースと集団ベースの GWAS をどう使い分けるか考えます。
- [効果の指標](55_measure_of_effect.md)<br>オッズ比、相対リスク、ハザード比など、遺伝的効果を表すさまざまな指標を学びます。

### その他 {#others}

- [推薦図書・文献](90_Recommended_Reading.md)<br>さらに学びたい方のために、教科書、総説、各トピックの論文を厳選しました。

</div>

---

© 2022–2026 GWASTutorial の貢献者。独自のコードと文章には [MIT ライセンス](../LICENSE.txt) が適用されます。データ、ツール、図版については[第三者の権利に関する注意事項](THIRD_PARTY_NOTICES.md)をご覧ください。

<!-- Correction 2026-12-21 Linked the nonlinear models and chromosome chapters. -->
<!-- Correction 2026-12-21 Grouped the dataset reference under Home in the guide. -->
<!-- Correction 2026-12-21 Clarified the scope of the MIT License. -->
<!-- Correction 2026-12-21 Connected the three opening questions and linked the full-size word cloud. -->
<!-- Correction 2026-12-21 Restored the original wording of all three questions and answers while retaining the numbered layout. -->
<!-- Correction 2026-12-21 Added a one-line route through the first GWAS exercise. -->
<!-- Correction 2026-12-21 Grouped the contents by category without changing the topic descriptions. -->
<!-- Correction 2026-12-21 Kept the original color blocks and added links to the chapters in the workflow. -->
