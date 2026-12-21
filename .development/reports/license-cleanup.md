# 许可与示例数据清理报告

2026-12-21 · 本地工作区

## 变更清单

| 范围 | 原有情况 | 本轮修改与验证 |
| --- | --- | --- |
| 项目许可 | 站点页脚标注 MIT，根目录缺少许可全文 | 补齐 [LICENSE](../../LICENSE)，沿用 2022–2026 年份，将适用范围限定于贡献者有权授权的原创代码与文字。 |
| 第三方材料 | 授权说明分散在各章节 | 新增 [第三方声明](../../THIRD_PARTY_NOTICES.md)，分别说明 1000 Genomes、模拟表型、BBJ、KoGES、LDSC、HapMap3、MAGMA、其他外部工具和插图的来源及使用注意事项。 |
| 站点和自动发布 | 构建没有同步许可原文 | [首页](../../README.md)、[About](../../99_About/README.md)、更新日志和数据页补充入口。调整导航、页脚、导出、链接检查和 Pages 工作流。根目录的许可与声明是源文件，由 [导出脚本](../../scripts/render_notices.py) 同步到站点。 |
| 01 / 10 | 历史模拟权重的再分发条件不明确 | 移出 `01_Dataset/t2d/1kgeas_t2d.par`，保留 504 人的模拟表型 `1kgeas_t2d.txt`。PRS 练习仍读取原表型。仅凭现有文件无法重建历史权重。 |
| 11 | 旧示例含 `DGI_three_regions.txt`、`MAGIC_FUSION_Results.txt.gz` 和 `magic_SARDINIA.tbl` | 三份旧文件与 [METAL 上游示例](https://github.com/statgen/METAL/tree/ab5d19155aa72cef5ca5d2876aea0dd6b9fcba0d/examples/GlucoseExample) 逐字节一致。改用三份原创合成数据，重写 [控制文件](../../11_meta_analysis/GlucoseExample/metal.txt)，补充等位基因方向和加权计算示例。 |
| 09 / 19 / 25 | `19_ld/magma_genloc37/` 下有旧基因表、`README` 和 `REPORT` | 移出三份旧文件，更新 [MAGMA 指引](../../09_Gene_based_analysis/README.md) 和第 25 章链接。注释脚本检查本地文件并支持 `MAGMA_GENE_LOC`。官方 Build 37 表与旧表分别有 19,210 和 19,427 行，结果可能不同。 |
| 数据索引和版本控制 | 缺少新示例和外部基因表的记录 | 更新 [数据清单](../../datasets.yml)、数据页及相关知识图谱，记录官方基因表 SHA-256。忽略历史文件再生成路径及 METAL 结果，避免误提交。 |
| 备份和清理 | 本次工作产生多份临时副本 | 工作区移出的七份文件和原 METAL 控制文件均在仓库外备份，八项 SHA-256 校验通过。清理五个临时目录，清理前合计 9,057,060 KiB。保留六份已有报告、数据缓存和预览环境。 |

## 验收

| 检查 | 结果 |
| --- | --- |
| 离线测试 | `python3 -m unittest discover -s tests -v` 共 24 项通过，包括许可副本一致性、合成数据的双侧 P 值和效应方向。 |
| 实际 METAL 运行 | 从上游提交 `ab5d19155aa72cef5ca5d2876aea0dd6b9fcba0d` 编译，三个位点均有结果。`toy1` 按 A 对 G 计，效应 0.1667，标准误 0.0333，P 值 5.733 × 10⁻⁷。 |
| MAGMA | 核对 [作者提供的基因表](https://github.com/cadeleeuw/MAGMA/blob/main/auxiliary/NCBI37.3.gene.loc)、[面板文件清单](https://zenodo.org/records/24716621) 中的 `g1000_eas.zip` 及两类缺失输入提示。未运行完整 MAGMA 分析。 |
| 站点 | 独立构建与当前预览均检查 79 页、6,912 个按页去重的链接目标，未发现站内链接错误。导出的文档和知识图谱与独立构建一致。 |
| 下载缓存 | 清理后，四份 BBJ GRCh37 文件的大小和 MD5 均与数据清单一致。 |
| 工作区 | `git diff --check` 通过，原暂存区内容保持不变。未重写 Git 历史。 |

## 适用范围

本次检查覆盖列出的教学材料。四个 BBJ 版本的许可记录不适用于历史模拟参数或其他数据。旧文件仍在 Git 历史中。外部数据、工具和图片的再分发需根据具体版本与用途另行核实。本报告不构成对全站第三方材料的授权保证。

## Correction

- **2026-12-21** 记录许可适用范围、示例替换、备份、清理及验收结果。
