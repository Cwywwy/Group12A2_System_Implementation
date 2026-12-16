# 查阅指南 · GUIDE

> 本文件只解决一个问题：**我想找 X，它在哪里。**
> This file answers one question only: **where do I find X?**

- 项目 · Project：Group12A2 · Introduction to FinTech · 财务披露风险筛查
- 维护 · Maintenance：内容变动时同步更新本文件与 [CHANGELOG.md](CHANGELOG.md)
- 最后更新 · Last updated：2026-12-17

> 本仓库是 2026-12-17 整理后的公开快照，只保留论文、代码、测试、结果与复现文档。演讲、答辩、演示、提交包、课程材料和历史论文稿不在公开仓库；如需曾经记录，请联系作者。
>
> This is the clean public snapshot after the 2026-12-17 tidy-up. Speech, defence, presentation, submission, course-material and historical-manuscript files are not part of the public repository. Contact the author if you need an earlier record.

## 0. 一分钟速查 · One-minute lookup

| 你要什么 · You want | 直接打开 · Open |
| --- | --- |
| 英文论文定稿 · final English manuscript | [Word](outputs/manuscript/Group12A2_Final_EN_v0.8.docx) · [PDF](outputs/manuscript/Group12A2_Final_EN_v0.8.pdf) |
| 中文论文定稿 · final Chinese manuscript | [Word](outputs/manuscript/Group12A2_Final_CN.docx) · [PDF](outputs/manuscript/Group12A2_Final_CN.pdf) |
| 从零复现 · reproduce from scratch | [docs/reproduction_tutorial_en_zh.md](docs/reproduction_tutorial_en_zh.md) |
| 结果汇总 · results summary | [outputs/Group12A2_Results_Summary_EN.xlsx](outputs/Group12A2_Results_Summary_EN.xlsx) |
| 完整文件地图 · full file map | [docs/project_layout.md](docs/project_layout.md) |
| 变更记录 · change history | [CHANGELOG.md](CHANGELOG.md) |

## 1. 按目标查 · Find by goal

### 1.1 看结果 · Results

| 我想看 · I want | 文件 · File |
| --- | --- |
| 实验结论摘要 · summary of results | [outputs/reports/experiment_summary.md](outputs/reports/experiment_summary.md) |
| 模型指标与秩相关 · model metrics and rank correlations | [outputs/tables/model_metrics.csv](outputs/tables/model_metrics.csv) |
| top-k 覆盖率与富集率 · top-k coverage and enrichment | [outputs/tables/topk_metrics.csv](outputs/tables/topk_metrics.csv) |
| 外部监管事件检验 · external regulatory-event tests | [outputs/tables/event_ranking_metrics.csv](outputs/tables/event_ranking_metrics.csv) |
| SHAP 全局、组贡献与单条解释 · SHAP outputs | `outputs/tables/shap_*.csv` |
| 图 · figures | `outputs/figures/` |
| 结果工作簿 · results workbooks | [中文](outputs/Group12A2_Results_Summary.xlsx) · [English](outputs/Group12A2_Results_Summary_EN.xlsx) |
| 独立核验报告 · independent audit | [outputs/reports/audit_2026-11-26.md](outputs/reports/audit_2026-11-26.md) |
| 第一版结果归档 · archived first version | `outputs/archive_v0.1/` |

### 1.2 看论文与文字材料 · Manuscript and written material

| 我要 · I want | 文件 · File |
| --- | --- |
| 论文各节 Markdown 源稿 · manuscript source sections | `docs/manuscript_*.md` |
| 论文中文草稿 · Chinese manuscript draft | [docs/manuscript_chinese_draft.md](docs/manuscript_chinese_draft.md) |
| 通俗解读报告（中文）· lay explanation (Chinese) | [docs/interpretation_report_cn.md](docs/interpretation_report_cn.md) |
| 通俗解读报告（英文）· lay explanation (English) | [docs/interpretation_report_en.md](docs/interpretation_report_en.md) |
| 特征公式与字段来源 · feature formulas | [docs/feature_dictionary.md](docs/feature_dictionary.md) |
| 开发期复现记录 · development reproduction notes | [docs/reproducibility_guide.md](docs/reproducibility_guide.md) |
| 组员交接记录（历史）· team handover record (historical) | [docs/team_handoff.md](docs/team_handoff.md) |

### 1.3 看代码与测试 · Code and tests

| 我要 · I want | 位置 · Location |
| --- | --- |
| 核心源码 · core source code | `src/` |
| 分阶段脚本与一键流程 · stage scripts and full pipeline | `scripts/`；一键入口 `scripts/run_99_full_pipeline.py` |
| pytest 测试 · pytest suite | `tests/` |
| 测试报告 · test reports | `tests/reports/` |
| 建议的 Python 版本 · recommended Python | 3.12（开发环境 3.12.14） |
| 依赖 · dependencies | [requirements.txt](requirements.txt) |

快速运行：

```powershell
& ".venv\Scripts\python.exe" -m pytest -q
& ".venv\Scripts\python.exe" scripts\run_07_experiment.py
```

### 1.4 看数据 · Data

| 我要 · I want | 位置或指引 · Location or guide |
| --- | --- |
| 可直接建模的派生特征表 · analysis-ready feature table | `data/processed/feature_table.csv` |
| 事件标签表 · event-label table | `data/processed/event_table.csv` |
| 原始数据 · raw data | `data/raw/`（本地私有，受许可限制，不入库） |
| 数据获取步骤 · how to obtain the data | [docs/reproduction_tutorial_en_zh.md](docs/reproduction_tutorial_en_zh.md) 第 3 节 |
| CSMAR 财务三表 · CSMAR financial statements | [docs/csmar_download_guide.md](docs/csmar_download_guide.md) |
| CSMAR 事件表 · CSMAR event tables | [docs/csmar_event_data_guide.md](docs/csmar_event_data_guide.md) |
| 巨潮年报 PDF · CNINFO annual reports | [docs/cninfo_download_guide.md](docs/cninfo_download_guide.md) |

## 2. 根目录地图 · Top-level map

| 路径 · Path | 内容 · Contents | 是否公开 · Public |
| --- | --- | --- |
| `README.md`、`GUIDE.md`、`CHANGELOG.md` | 入口、查阅指南与变更记录 | 是 · yes |
| `docs/` | 论文源稿、复现教程、方法说明与下载指南 | 是 · yes |
| `outputs/` | 论文定稿、结果表、图、报告与工作簿 | 是 · yes |
| `src/`、`scripts/`、`tests/` | 源码、脚本与测试 | 是 · yes |
| `requirements.txt`、`pytest.ini`、`.gitignore` | 环境、测试与忽略规则 | 是 · yes |
| `data/`、`.venv/`、`tmp/` | 本地数据、虚拟环境与暂存区 | 否 · no（被 `.gitignore` 忽略） |
| `local_archive/` | 本地归档：演示/答辩材料、历史稿、课程材料与提交包 | 否 · no（被 `.gitignore` 忽略） |

## 3. 历史版本与其他分支 · Historical versions and branches

公开仓库只保留整理后的 `main`，不继承旧提交历史，也不包含其他分支。旧仓库已改名并转为私有归档；历史版本、其他分支以及已移出的演示/答辩材料仍然存在。**如需查阅曾经记录，请联系作者（GitHub: [@Cwywwy](https://github.com/Cwywwy)）。**

The public repository contains only the tidied `main` branch and does not carry the former commit history or other branches. The previous repository has been renamed and archived privately. Earlier versions, other branches and the removed presentation/defence materials still exist. **Contact the author (GitHub: [@Cwywwy](https://github.com/Cwywwy)) if you need an earlier record.**
