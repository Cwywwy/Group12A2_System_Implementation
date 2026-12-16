# 项目文件地图（Project Layout）

> 最后更新：2026-12-17（公开仓库整理后）。
> 目的：一眼看清论文、代码、结果与本地归档分别在哪里。

## 一、公开仓库结构

| 位置 | 内容 | 是否入库 |
| --- | --- | --- |
| `README.md`、`GUIDE.md`、`CHANGELOG.md` | 项目入口、查阅指南与变更记录 | 是 |
| `docs/` | 论文 Markdown 源稿、复现教程、下载指南、方法说明与解释报告 | 是 |
| `outputs/` | 论文定稿、结果表、图、报告与工作簿 | 是 |
| `src/`、`scripts/`、`tests/` | 源码、分阶段脚本、测试及测试报告 | 是 |
| `requirements.txt`、`pytest.ini`、`.gitignore` | 环境、测试与忽略规则 | 是 |
| `data/` | 受许可限制的原始数据、派生表与中间产物 | 否（`.gitignore`） |
| `.venv/`、`tmp/` | 本地虚拟环境与暂存区 | 否（`.gitignore`） |
| `local_archive/` | 演示、答辩、旧稿、课程材料、提交包与本地备份 | 否（`.gitignore`） |

## 二、论文定稿与源稿

`outputs/manuscript/`：

| 文件 | 说明 |
| --- | --- |
| `Group12A2_Final_EN_v0.8.docx` / `.pdf` | **英文定稿**（唯一持续维护的英文版本，19 页） |
| `Group12A2_Final_CN.docx` / `.pdf` | **中文定稿**（尚未同步 v0.8 修订） |
| `source/Group12A2_Final_EN.docx`、`source/Group12A2_Final_CN.docx` | 不含表格的 Word 母版，供 `build_section5.py` 使用 |

论文 Markdown 源稿在 `docs/`：

- `docs/manuscript_methodology_section.md`
- `docs/manuscript_implementation_section.md`
- `docs/manuscript_experiment_section.md`
- `docs/manuscript_conclusion_section.md`
- `docs/manuscript_chinese_draft.md`、`docs/manuscript_chinese_experiment_section.md`
- `docs/manuscript_assembly_checklist.md`

v0.2–v0.7 历史稿、系统实现报告与 `11.23base/` 已移入本地 `local_archive/manuscript_history/`，不在公开仓库。

## 三、结果与分支

- `outputs/tables/`：当前模型指标、富集率、SHAP、事件检验与审计表。
- `outputs/figures/`：当前图件；`outputs/figures/manuscript/` 为论文插图。
- `outputs/reports/`：实验摘要、描述统计、结果叙事、独立核验与修订记录。
- `outputs/branches/`：换结果变量、Beneish 分量探针、问询函爬虫规格与真实事件检验。
- `outputs/archive_v0.1/`：v0.1 结果表、旧图与旧一轮运行归档。
- `outputs/Group12A2_Results_Summary*.xlsx`：中英文结果工作簿。

## 四、数据源

```text
data/
├─ raw/                 巨潮年报 PDF、CSMAR 三表与事件表、公司信息表
├─ external/            金融情感与不确定性词典、BSE 代码映射
├─ interim/             特征与文本提取中间产物
├─ processed/           特征表、事件表、下载审计与 QC
└─ archive_v0.1/        v0.1 数据归档
```

原始数据受 CSMAR 与巨潮许可限制，**不入库**。现行数据为 2021–2025 年（2020 为基期）；获取与放置步骤见 [`reproduction_tutorial_en_zh.md`](reproduction_tutorial_en_zh.md) 第 3 节以及 `csmar_download_guide.md`、`csmar_event_data_guide.md`、`cninfo_download_guide.md`。

## 五、代码与文档

- `src/`：`config.py`、`pipeline.py`、`data_ingestion/`、`features/`、`models/`、`evaluation/`、`reporting/`。
- `scripts/`：`run_00`–`run_18` 分阶段入口、`run_99_full_pipeline.py` 一键流程，以及报告、图表与工作簿构建脚本。
- `scripts/archive/`：早期一次性脚本，仅作历史参考。
- `tests/`：pytest 测试集；`tests/reports/` 保存测试报告。
- `docs/reproduction_tutorial_en_zh.md`：面向新手的复现教程（英文在前、中文在后）。
- `docs/reproducibility_guide.md`：开发期命令与设计记录。
- `docs/feature_dictionary.md`：特征公式与来源字段。
- `docs/interpretation_report_cn.md`、`docs/interpretation_report_en.md`：通俗解读报告。
- `docs/team_handoff.md`、`docs/handoff_for_ai.md`、`docs/ai_review_brief.md`、`docs/revision/`：开发期记录，保留作历史参考。

## 六、本地归档与历史记录

`local_archive/` 只在本机存在，不进入 Git：

| 子目录 | 内容 |
| --- | --- |
| `presentation/` | 演示稿、讲稿、答辩手册、问答稿、幻灯片报告与构建脚本 |
| `manuscript_history/` | v0.2–v0.7 历史论文稿、系统实现报告与 `11.23base/` |
| `course_materials/` | 课程要求、评分表、原始 Univer 文档与版权声明 |
| `submissions/` | 提交压缩包、可复现代码包与 `submit/` 解包副本 |
| `tutorial_exports/` | 教程 Word/PDF 导出物 |
| `git_history/` | 旧仓库全部引用与标签的 git bundle 备份 |

旧仓库已更名为 `Group12A2_System_Implementation_legacy` 并转为私有归档；其 `main`、`main2`、`main3` 分支、全部历史与标签（`v0.1-baseline`、`v0.2-calibrated`、`v0.3-events`）保留在那里。本地曾存在但未推送的 `feature/panel-2021-2025` 与 `dsh-c79d9edd-f142` 分支保存在本地归档的旧 Git 备份中。公开仓库只保留整理后的 `main`。**如需查阅曾经记录，请联系作者（GitHub: [@Cwywwy](https://github.com/Cwywwy)）。**

## 七、文档勘误约定

公开仓库的入口数字与命令以 `README.md`、`docs/reproduction_tutorial_en_zh.md` 和 `outputs/tables/` 为准；开发期文档若与当前代码冲突，以代码和教程为准。
