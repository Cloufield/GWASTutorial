# 对模拟性状的 2 号染色体位点做精细定位 {#fine-mapping-a-simulated-chromosome-2-locus}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../finemapping_susie/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


解压第 01 章面板后，在 `12_fine_mapping` 中运行。使用 Python 3、PLINK 1.9、安装了 susieR 的 R、pandas 和 matplotlib。固定归档的 1,128,732 次检验中有 220,793 次失败。因果变异 2:55620927:G:A 检验失败，因此这里只能评估代理变异。


```python
import subprocess
import pandas as pd
subprocess.run(["bash", "calculate_ldr.sh"], check=True)
s = pd.read_csv("sig_locus.tsv", sep="\t")
print(len(s), s.N.describe())
s.head()

```

## 将效应与连锁不平衡（LD）方向对齐 {#align-effects-with-ld}

准备脚本将每个估计值和带符号的 Z 分数对齐到 BIM A1。R 脚本核实计数等位基因，用均值填补缺失基因型并计算带符号的 LD。样本量 N 随变异而异。请比较取 N 的中位数和两个端点时的拟合结果。仍需考虑二分类性状和参考面板带来的近似误差。


```python
subprocess.run(["Rscript", "run_susie.R"], check=True)
pip = pd.read_csv("susie_pip.tsv", sep="\t")
assert pip.SNPID.equals(s.SNPID)
s = s.merge(pip, validate="one_to_one")
s.plot.scatter(x="POS", y="PIP")
s.nlargest(10, "PIP")

```

查看 R 输出的可信集，比较邻近的标签变异。纳入概率以该模型可用的变异为条件。

## 更正记录 {#correction}

- **2026-12-21 · A02** 将效应、优势、频率和带符号的 LD 对齐到 BIM A1。
- **2026-12-21 · A09** 统计拟合失败次数，区分归档数据与新分析。
- **2026-12-21 · A16** 从归档 GWAS 重建一个位点并核对标记顺序。
- **2026-12-21 · A17** 在 SuSiE-RSS 中比较样本量中位数与端点值。
