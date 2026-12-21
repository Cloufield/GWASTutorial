# シミュレーションした第 2 染色体の領域のファインマッピング {#fine-mapping-a-simulated-chromosome-2-locus}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../finemapping_susie/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


第 01 章のパネルを展開後、`12_fine_mapping` で実行します。Python 3、PLINK 1.9、susieR を導入した R、pandas、matplotlib を使います。保存済みの 1,128,732 件の検定のうち、220,793 件が失敗しています。原因変異 2:55620927:G:A も失敗したため、ここで評価できるのは代理変異のみです。


```python
import subprocess
import pandas as pd
subprocess.run(["bash", "calculate_ldr.sh"], check=True)
s = pd.read_csv("sig_locus.tsv", sep="\t")
print(len(s), s.N.describe())
s.head()

```

## 効果の向きと LD の整合 {#align-effects-with-ld}

準備スクリプトで各推定値と符号付き Z を BIM A1 にそろえます。R スクリプトはカウント対象のアレルを確認し、欠損を平均値で補完して符号付き LD を計算します。N は変異間で異なるため、中央値を使った推定と両端の値での推定を比較します。二値形質と参照パネルを用いた近似の影響も考慮してください。


```python
subprocess.run(["Rscript", "run_susie.R"], check=True)
pip = pd.read_csv("susie_pip.tsv", sep="\t")
assert pip.SNPID.equals(s.SNPID)
s = s.merge(pip, validate="one_to_one")
s.plot.scatter(x="POS", y="PIP")
s.nlargest(10, "PIP")

```

R が表示した信用集合を確認し、近傍のタグ変異を比較します。包含確率は、モデルで利用可能な変異を条件とした値です。

## 訂正履歴 {#correction}

- **2026-12-21 · A02** 効果、オッズ、頻度、符号付き LD を BIM A1 にそろえました。
- **2026-12-21 · A09** 推定の失敗件数を数え、保存済みデータと新規解析を区別しました。
- **2026-12-21 · A16** 保存済み GWAS から 1 領域を再構成し、マーカーの順序を確認しました。
- **2026-12-21 · A17** SuSiE-RSS でサンプルサイズの中央値と両端の値を比較しました。
