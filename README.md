# Group12A2 · 财务披露风险筛查（文本-财务特征融合 + 可解释异常检测）

> Screening Financial Disclosure Risk through Textual–Financial Feature Fusion and
> Explainable Anomaly Detection: Evidence from Chinese A-share Manufacturing Firms, 2021–2025

Group 12A2《Introduction to FinTech》课程论文（Option 2：Research Manuscript）的公开仓库。本仓库只保留论文定稿与 Markdown 源稿、可复现代码、测试、结果表和必要复现文档。

## 快速入口

| 你想做什么 · What you want | 打开 · Open |
| --- | --- |
| 看论文定稿（英文 v0.8）· final English manuscript | [Word](outputs/manuscript/Group12A2_Final_EN_v0.8.docx) · [PDF](outputs/manuscript/Group12A2_Final_EN_v0.8.pdf) |
| 看中文定稿 · final Chinese manuscript | [Word](outputs/manuscript/Group12A2_Final_CN.docx) · [PDF](outputs/manuscript/Group12A2_Final_CN.pdf) |
| 看论文各节 Markdown 源稿 · Markdown sources | [`docs/manuscript_*.md`](docs/manuscript_experiment_section.md) |
| 从零复核与复现 · reproduce | [`docs/reproduction_tutorial_en_zh.md`](docs/reproduction_tutorial_en_zh.md)（英文在前、中文在后） |
| 找某个文件 · file map | [`docs/project_layout.md`](docs/project_layout.md) |
| 按目标查文件 · lookup guide | [`GUIDE.md`](GUIDE.md) |
| 看结果工作簿 · results workbooks | [中文](outputs/Group12A2_Results_Summary.xlsx) · [English](outputs/Group12A2_Results_Summary_EN.xlsx) |
| 看改了什么 · change history | [`CHANGELOG.md`](CHANGELOG.md) |

## 项目概要

以中国 A 股制造业上市公司 **2021–2025** 年为样本（基期 2020），融合 6 个财务特征与 3 个 MD&A 文本特征，用 Isolation Forest（主模型）与 autoencoder（稳健排名）做无监督异常检测，以 SHAP 提供全局与局部解释；先用 Beneish M-Score 作代理基准，再用 CSMAR 真实监管事件（非标审计意见、违规处理）作外部检验。论文最终样本为 **16,408 个公司-年度、3,773 家公司**；全部头条数字由 `src/` 与 `scripts/` 中的管线从结果表计算，论文、工作簿与图表共用同一数据源。

## 仓库内容

- **论文定稿**：英文 v0.8（19 页，含参考文献与附录）是唯一持续维护的英文版本；中文定稿保留为 [`Group12A2_Final_CN.docx`](outputs/manuscript/Group12A2_Final_CN.docx) / [`.pdf`](outputs/manuscript/Group12A2_Final_CN.pdf)（尚未同步 v0.8 修订）。
- **论文源稿**：`docs/manuscript_*.md` 保存方法、实验、系统实现与结论等 Markdown 源稿；`outputs/manuscript/source/` 保留不含表格的 Word 母版，供 `scripts/build_section5.py` 使用。
- **代码**：`src/` 包含数据接入、特征、模型、评估与报告模块；`scripts/` 提供分阶段入口与一键流程 `run_99_full_pipeline.py`。
- **测试**：`tests/` 为 pytest 测试集；最近一次全量结果为 235 通过、6 跳过、0 失败（跳过项为已归档 v0.6/v0.7 历史稿的可选测试），报告见 [`tests/reports/2026-12-17-01-06.report-1.md`](tests/reports/2026-12-17-01-06.report-1.md)。
- **结果**：`outputs/tables/`、`outputs/figures/`、`outputs/reports/` 与 `outputs/branches/` 保存当前与分支结果；`outputs/archive_v0.1/` 是 v0.1 归档。
- **数据**：原始 CSMAR 三表、事件表与巨潮年报 PDF 受授权限制，**不纳入仓库**（`data/` 已被 `.gitignore` 忽略）。获取方式见 `docs/reproduction_tutorial_en_zh.md` 第 3 节与 `docs/` 下的数据下载指引。
- **复现教程**：Markdown 源稿在 [`docs/reproduction_tutorial_en_zh.md`](docs/reproduction_tutorial_en_zh.md)。Word/PDF 导出物不在公开仓库，可按教程用 `scripts/build_reproduction_tutorial.py` 在本地生成。

## 复现

新手请先读 [`docs/reproduction_tutorial_en_zh.md`](docs/reproduction_tutorial_en_zh.md)。快速验证：

```powershell
python -m venv .venv
& ".venv\Scripts\python.exe" -m pip install -r requirements.txt
& ".venv\Scripts\python.exe" -m pytest -q
```

完整步骤、数据放置路径、预期结果与排错见该教程；开发期命令记录见 [`docs/reproducibility_guide.md`](docs/reproducibility_guide.md)。

## 历史版本与移出材料

本仓库是 2026-12-17 整理后的公开快照，只保留整理后的 `main`。**历史版本与其他分支曾经存在**；此前公开的演讲、答辩、演示材料、提交压缩包、课程材料与历史论文稿已移出本仓库，并保存在作者的私有归档中。如需查阅曾经记录（包括旧稿、旧分支与演示/答辩材料），请联系作者（GitHub: [@Cwywwy](https://github.com/Cwywwy)）。

## English

This is the public repository for the Group 12A2 *Introduction to FinTech* course paper (Option 2: Research Manuscript): *Screening Financial Disclosure Risk through Textual–Financial Feature Fusion and Explainable Anomaly Detection — Evidence from Chinese A-share Manufacturing Firms, 2021–2025*. It contains the final manuscript, Markdown source sections, reproducible code, tests, result tables and the documentation needed to verify the work.

- Final English manuscript: [`Group12A2_Final_EN_v0.8.pdf`](outputs/manuscript/Group12A2_Final_EN_v0.8.pdf) / [`.docx`](outputs/manuscript/Group12A2_Final_EN_v0.8.docx). The final Chinese manuscript is available as [`Group12A2_Final_CN.pdf`](outputs/manuscript/Group12A2_Final_CN.pdf) / [`.docx`](outputs/manuscript/Group12A2_Final_CN.docx).
- Reproduce: start with the bilingual tutorial [`docs/reproduction_tutorial_en_zh.md`](docs/reproduction_tutorial_en_zh.md). Raw licensed CSMAR exports and CNINFO annual-report PDFs are not included.
- Results: workbooks at [`outputs/Group12A2_Results_Summary_EN.xlsx`](outputs/Group12A2_Results_Summary_EN.xlsx) and [`outputs/Group12A2_Results_Summary.xlsx`](outputs/Group12A2_Results_Summary.xlsx); released tables, figures and reports are under `outputs/`.
- Code and tests: `src/`, `scripts/` and `tests/`.

**Historical versions and other branches once existed.** This repository is a clean snapshot of the maintained `main` branch after the 2026-12-17 tidy-up. Presentation, defence, speech, submission, course-material and historical-manuscript files have been removed from this public repository and are kept in the author's private archive. If you need an earlier record, please contact the author (GitHub: [@Cwywwy](https://github.com/Cwywwy)).
