# 计划书：清理公开仓库与本地根目录

- 创建日期：2026-12-17
- 项目：Group 12A2 · Introduction to FinTech 期末论文
- 当前 Python：3.12.14（`.venv\Scripts\python.exe`）
- 执行位置：`D:\UM study life\session 1\Intro Fintec\Final\DSW`
- 新仓库远程：`https://github.com/Cwywwy/Group12A2_System_Implementation.git`
- 状态：已完成（2026-12-17）

## 1. 目标与范围

### 1.1 用户确认的七维信息

| 维度 | 已确认内容 |
| --- | --- |
| 目标 | 以论文和代码为主，把演讲、答辩、展示材料移出 GitHub；根目录瘦身；本地材料统一归档到 `local_archive/` |
| 受众 | 课程评阅老师/助教为主，兼顾组员复现 |
| 输入材料 | 现有仓库及本地文件夹；演示/答辩材料全部移出，保留论文、源码、测试、结果与复现文档 |
| 输出格式 | 保持现有核心目录，根目录只留入口文件；移出物进本地归档；新建干净仓库替换旧仓库 |
| 约束条件 | 直接在 `main` 提交并推送；所有旧分支只留在旧库；新库沿用原名；仅在项目目录内操作 |
| 成功标准 | 新仓库不再追踪任何演讲/答辩/展示材料与历史稿；根目录干净；README、GUIDE 与入口文档路径有效；全量测试无失败；旧仓库已改名并转为私有归档 |
| 风险点 | 接受新建干净仓库；旧提交不进入新仓库；历史版本、其他分支与演示材料仍保存在旧私有归档中，如需曾经记录请联系作者 |

### 1.2 关键决策

1. 旧仓库改名为 `Group12A2_System_Implementation_legacy`，转为私有并归档。
2. 用原名 `Group12A2_System_Implementation` 新建公开仓库；只保留整理后的 `main`，不继承旧提交与其他分支。
3. README 增加中英文说明：历史版本与其他分支曾经存在；新仓库是整理后的快照，如需查阅历史记录请联系作者。
4. 论文最终稿、论文 Markdown 源稿、源码、测试、结果和必要复现文档留在 GitHub。
5. 根目录不再放 Word/PDF/ZIP 交付包；这些文件与所有演示/答辩材料移入 `local_archive/`，该目录不进入 Git。
6. Python 采用虚拟环境现有版本 3.12.14，不升级、不降级依赖。

### 1.3 不做的事

- 不改研究设计、模型、结果数字、图表数据与论文正文结论。
- 不重写历史研究记录；只做与仓库整理直接相关的路径、链接和说明更新。
- 不删除旧仓库中的任何分支或历史；它们随旧库转为私有归档。
- 不清理旧库内部的分支内容；这是用户选择“新库只保留 main”的结果。
- 不提交 `data/`、`.venv/`、`tmp/`、`local_archive/`。

## 2. 模块划分与职责

| 模块 | 职责 | 交互方式 | 状态 |
| --- | --- | --- | --- |
| `local_archive/`（本地） | 保存所有移出 Git 的演示、答辩、旧稿、课程材料、提交包与导出物 | 仅本地访问，会被 `.gitignore` 忽略 | 新增 |
| 根目录 | 只保留入口与配置：`.gitignore`、`README.md`、`GUIDE.md`、`CHANGELOG.md`、`requirements.txt`、`pytest.ini` | README 链接到论文、教程与核心目录 | 修改 |
| `src/` | 现行研究管线 | 读取 `data/`、写入 `outputs/` | 不变 |
| `scripts/` | 现行管线入口、报告与构建脚本 | 调用 `src/` 或读取 `outputs/` | 少量修改（复现打包脚本） |
| `tests/` | 自动化检查 | 导入 `src/` 与 `scripts/` | 少量修改（路径与跳过条件） |
| `docs/` | 论文源稿、方法说明、下载指南、复现教程 | README 与脚本从中读取 | 教程迁移至此，入口文档同步更新 |
| `outputs/` | 论文定稿、图表、结果表与报告 | 由代码生成并供论文引用 | 删除演示目录与历史稿 |
| `.github/plans/` | 计划书与实施记录 | 完成后归档到 `done/` | 新增本计划 |
| GitHub 远程 | 公开干净仓库 | `origin` 指向新库；旧库作为私有归档 | 替换 |

## 3. 目标结构

### 3.1 新公开仓库的根目录

```text
.github/
.gitignore
CHANGELOG.md
GUIDE.md
README.md
docs/
outputs/
pytest.ini
requirements.txt
scripts/
src/
tests/
```

`docs/reproduction_tutorial_en_zh.md` 是移入 `docs/` 的复现教程 Markdown 源稿。教程的 Word/PDF 导出物移入本地归档，需要时可由 `scripts/build_reproduction_tutorial.py` 重建。

### 3.2 本地私有目录

```text
local_archive/
├─ presentation/          演示稿、讲稿、答辩手册、问答稿及其构建脚本
├─ manuscript_history/    论文 v0.2–v0.7、系统实现报告与 11.23base 早期稿
├─ course_materials/      课程原始材料与评分要求
├─ submissions/           提交压缩包、可复现代码包与 submit/ 解包副本
├─ tutorial_exports/      教程 Word/PDF
└─ git_history/           旧仓库完整分支与标签的 git bundle 备份
```

`data/`、`.venv/`、`tmp/` 继续留在项目根目录作为本地工作目录，但不入库。`local_archive/` 会加入 `.gitignore`。

### 3.3 论文文件保留规则

| 保留 | 移入 `local_archive/manuscript_history/` |
| --- | --- |
| `outputs/manuscript/Group12A2_Final_EN_v0.8.docx` / `.pdf` | `Group12A2_Final_EN.docx` / `.pdf`（旧 v0.2） |
| `outputs/manuscript/Group12A2_Final_CN.docx` / `.pdf` | `Group12A2_Final_EN_v0.3` 至 `v0.7` 的 docx/pdf |
| `docs/manuscript_*.md` 论文 Markdown 源稿 | `Group12A2_System_Implementation_{EN,CN}` 的 docx/pdf |
| `outputs/manuscript/source/` 两份母版（定稿构建输入） | `11.23base/` 全部早期稿与核对报告 |

## 4. 文件变更清单

### 4.1 新增

- `.github/plans/2026-12-17-repository-cleanup.md`（本文件；完成后移至 `.github/plans/done/`）
- `docs/reproduction_tutorial_en_zh.md`（由根目录 Markdown 教程迁移）
- `tests/reports/<YYYY-MM-DD-HH-mm>.report-<run-times>.md`（最终测试报告）
- 本地不进入 Git：`local_archive/` 及其中文索引 `local_archive/README.md`

### 4.2 修改

- `.gitignore`：加入 `local_archive/` 与教程导出物规则；清理已失效的根目录演示文件规则。
- `README.md`：精简为最终交付入口；删除演示/答辩链接；补充历史版本与其他分支的索取说明。
- `GUIDE.md`：更新为中英双语入口导航，按新目录与最终版本改写，删除幻灯片条目。
- `CHANGELOG.md`：在 2026-12-17 日期下记录本次整理；保留旧日期历史，不撤销既有条目。
- `docs/reproduction_tutorial_en_zh.md`：同步目录、下载与交付物说明，删除演讲/答辩条目。
- `docs/project_layout.md`、`docs/reproducibility_guide.md`：按新目录、新最终稿路径与新教程路径更新。
- `docs/cninfo_download_guide.md`、`docs/csmar_download_guide.md`、`docs/csmar_event_data_guide.md`：同步教程路径。
- `docs/interpretation_report_cn.md`、`docs/interpretation_report_en.md`：校正定稿版本与教程路径。
- `docs/team_handoff.md`、`docs/handoff_for_ai.md`、`docs/manuscript_assembly_checklist.md`：移除或标注已移出的演示与历史稿引用；不改写研究内容。
- `docs/ai_review_brief.md`、`docs/revision/v0.3_consistency_revision.md`：增加历史说明，不修改历史结论。
- `scripts/package_reproducible.py`：移除演示/答辩交付物、幻灯片目录及教程 Word/PDF 依赖；改为复制新版教程 Markdown。
- `scripts/build_reproduction_tutorial.py`：同步教程输入路径与导出目录，默认导出到本地归档。
- `tests/test_reproduction_tutorial.py`：同步教程 Markdown 路径；Word 文件缺失时按设计跳过。
- `tests/test_patch_manuscript_v08.py`：对依赖已归档 v0.7 稿件的构建测试增加跳过条件。

### 4.3 移出 Git（转入 `local_archive/`）

**演示、演讲与答辩材料（根目录）**

- `Presentation_Speech_EN_12slides.docx`
- `Group12A2_Presenter_QA_EN.md`
- `Group12A2_Reply_to_Teammate_EN.md`
- `Project_Summary_EN.docx`
- `Group12A2_中英对照_演讲总结与答辩手册.md` / `.docx` / `.pdf`
- `Disclosure_Risk_Presentation_2021_2025_12slides.pptx`
- `Disclosure_Risk_Presentation_2021_2025_rev.pptx`
- `_build_deck.py`、`_build_speech.py`、`_finalise_deck.py`

**演示内容与报告**

- `outputs/slides/Group12A2_Deck.pptx`、`Group12A2_Deck.pdf`
- `outputs/reports/P0_revision_brief_2026-12-06_EN.md`
- `outputs/reports/presentation_check_2026-12-05.md`、`presentation_check_2026-12-05_EN.md`
- `outputs/reports/presentation_revision_check_2026-12-06.md`
- `docs/slides_deck_draft.md`、`docs/slides_deck_spec.md`、`docs/slides_outline.md`
- `scripts/build_slides.py`、`scripts/package_submission.py`

**压缩包与课程材料**

- `Group12A2_Submission_2026-12-13.zip`
- `Group12A2_Supplementary_2026-12-13.zip`
- `Group12A2_Reproducible_Code_Package_2026-12-16.zip`
- `course_materials/README.md` 及该目录下全部本地课程文件
- `REPRODUCTION_TUTORIAL_EN_ZH.docx`、`REPRODUCTION_TUTORIAL_EN_ZH.pdf`
- 根目录 `.univer` 文件、旧演示稿、旧讲稿与 `演讲稿.md`

**历史论文稿**

- `11.23base/` 全部文件
- `outputs/manuscript/Group12A2_Final_EN.docx`、`Group12A2_Final_EN.pdf`
- `outputs/manuscript/Group12A2_Final_EN_v0.3.docx`、`.pdf`
- `outputs/manuscript/Group12A2_Final_EN_v0.4.docx`
- `outputs/manuscript/Group12A2_Final_EN_v0.5.docx`、`.pdf`
- `outputs/manuscript/Group12A2_Final_EN_v0.6.docx`、`.pdf`
- `outputs/manuscript/Group12A2_Final_EN_v0.7.docx`、`.pdf`
- `outputs/manuscript/Group12A2_System_Implementation_EN.docx`、`.pdf`
- `outputs/manuscript/Group12A2_System_Implementation_CN.docx`、`.pdf`

此外，本地的 `submit/` 解包副本、既有 `Group12A2_*.zip` 与课程材料副本一并移入 `local_archive/`。

### 4.4 保留的现行业务代码与历史记录

- `src/`、`tests/`、当前 `scripts/` 中的管线、分析和构建代码保留。
- `outputs/tables/`、`outputs/figures/`、`outputs/branches/`、`outputs/archive_v0.1/` 保留。
- 依赖已归档历史稿的旧修订脚本（如 `patch_manuscript_v0*.py`）保留作代码记录；其端到端运行需要旧稿时，对应用例按缺失输入跳过，不修改现行结果。
- 旧仓库的全部历史、标签与分支保留在旧私有库与本地 git bundle 中。

## 5. 执行阶段与完成标准

| 阶段 | 工作 | 预期产出 | 完成标准 |
| --- | --- | --- | --- |
| P0 | 用户审阅本计划 | 本计划书 | 用户确认后再执行 |
| P1 | 备份旧库；建立 `local_archive/`；把上述移出物搬家；更新 `.gitignore` | `local_archive/` 与清理后的本地根目录 | 移出物全部可在本地归档找到；根目录只剩入口文件、核心目录和本地工作目录；移出物不再被 Git 追踪 |
| P2 | 更新 README、GUIDE、CHANGELOG、教程与文档；调整打包脚本与测试 | 修改后的文档和脚本 | 入口文档无演示/答辩导航；必需路径存在；脚本不再强依赖已移出文件 |
| P3 | 运行链接检查、文件白名单检查和全量 pytest | 测试报告与检查结果 | 全量测试无失败；只允许因归档输入缺失的预期跳过；无坏链接 |
| P4 | 旧库改名并转私有归档；新建同名公开库；重建全新的干净 `main` 并推送 | 新的公开仓库 | 新库只有 `main`；历史只有本次整理的干净提交；根目录符合 3.1；README 历史说明存在 |
| P5 | 归档本计划到 `.github/plans/done/`；更新 CHANGELOG 与测试报告；复核远程 | 完成记录 | 本地与远程一致；测试报告已归档；旧库和新库状态均可复核 |

## 6. 测试策略

- 基线：现有测试报告记录 2026-12-16 23:25 全量 241 项通过；整理前保留该基线，不改写旧报告。
- 最终：使用 `& ".venv\Scripts\python.exe" -m pytest -q` 运行全量测试，按实际结果新增报告。
- 重点覆盖：复现教程 Markdown 结构、打包校验、v0.8 定稿结构、结果表与脚本导入图；因 v0.3–v0.7 或教程 Word 被移出而产生的跳过必须显式记录。
- 链接检查：扫描仓库内所有 Markdown 的相对链接与仓库内路径引用，确保入口文档无失效目标。
- Git 检查：`git ls-files` 白名单确认无演示/答辩材料、旧稿、结果压缩包、课程材料；确认 `main` 之外无新库分支。
- 远程检查：用 `gh repo view` 与 `git ls-remote` 核对新仓库公开、旧仓库私有归档、远端只有 `main`。

## 7. 风险与限制

1. **旧记录不可在新库中直接查看**：新建历史后，旧提交哈希、旧提交链接与旧分支不会出现在新库；旧库为私有归档，README 已说明联系作者索取。若要求旧历史公开可查，需改变方案。
2. **旧分支清理范围**：本方案不再逐个改写旧库分支，而是整体隔离到私有归档；这与“新库只保留 main”的选择一致。若仍需对旧库每个分支的当前内容做清理，应在执行前追加要求。
3. **旧版修订脚本不再可端到端重跑**：历史稿件移出后，相关脚本仍保留，但其输入需要从 `local_archive/` 手动恢复；测试对缺失输入跳过。
4. **文件句柄占用**：根目录 `.univer` 课程材料可能被 Univer 服务占用而无法移动；若发生，保留原处并记录阻塞，不强制结束系统进程。
5. **GitHub 改名与重定向**：旧库改名后，旧链接可能重定向到私有库；新库使用原名。原克隆需要重新绑定新远程，组员需重新克隆。
6. **隐私边界**：旧库转为私有只能阻止公开访问；公有云 Git 历史仍完整保存在旧库中。需要彻底销毁历史时应另行走“删除仓库”或历史重写方案，本计划不做该操作。

## 8. 执行结果（2026-12-17）

- 用户确认后完成 P1–P5；新公开仓库 `https://github.com/Cwywwy/Group12A2_System_Implementation` 只保留整理后的 `main`，无旧提交与标签，首个干净提交为 `0e8c6a9`（289 个文件）。
- 旧仓库已更名为 `Group12A2_System_Implementation_legacy`，设为私有并归档；远程保留 `main`、`main2`、`main3` 分支与 `v0.1-baseline`、`v0.2-calibrated`、`v0.3-events` 标签。
- 本地曾存在但未推送的 `feature/panel-2021-2025` 与 `dsh-c79d9edd-f142` 分支保存在 `local_archive/git_history/` 的完整 bundle 与旧 `.git` 元数据备份中。
- 公开仓库根目录仅有 `.gitignore`、`README.md`、`GUIDE.md`、`CHANGELOG.md`、`requirements.txt`、`pytest.ini` 及核心目录；`local_archive/`、`data/`、`.venv/`、`tmp/` 均不入库。
- 验证：全量 pytest 235 通过、6 跳过、0 失败；Markdown 相对链接 0 失效；代码包暂存构建与教程 Word 重建通过；报告见 `tests/reports/2026-12-17-01-06.report-1.md`。
- 本计划书已按约定归档到 `.github/plans/done/`。
