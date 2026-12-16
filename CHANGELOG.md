# 变更日志

## 2026-12-17

- 整理公开仓库与本地根目录：新建同名公开仓库替换旧仓库，旧库更名为 `Group12A2_System_Implementation_legacy` 并转为私有归档；新仓库只保留整理后的 `main`。
- 移出公开仓库：全部演讲、答辩、演示材料及其构建脚本、提交压缩包、课程材料、历史论文稿（v0.2–v0.7、系统实现报告与 `11.23base/`）与教程 Word/PDF 导出物；移出物统一保存在本地 `local_archive/`，该目录已加入 `.gitignore`。
- 根目录精简为入口与配置文件；复现教程 Markdown 迁移到 `docs/reproduction_tutorial_en_zh.md`；更新 `README.md`、`GUIDE.md`、入口文档与复现打包脚本，并在 README 增加历史版本与其他分支的索取说明。
- 论文定稿保留 `outputs/manuscript/Group12A2_Final_EN_v0.8.docx` / `.pdf` 与 `Group12A2_Final_CN.docx` / `.pdf`；论文 Markdown 源稿、结果表、图表、源码与测试保留。
- 验证：全量 pytest **235 通过 / 6 跳过 / 0 失败**；6 项跳过均为已归档 v0.6/v0.7 历史稿的可选测试。报告 `tests/reports/2026-12-17-01-06.report-1.md`；Markdown 相对链接检查 0 失效；复现代码包暂存构建与教程 Word 重建均通过，暂存包中无演示/演讲材料。

## 2026-12-16

- 新增可复现代码包与教程：`Group12A2_Reproducible_Code_Package_2026-12-16.zip`；同一份教程 `REPRODUCTION_TUTORIAL_EN_ZH.md`（并导出 `.docx` / `.pdf`）先英文、后中文，写明数据来源与放置路径、运行条件、快速检查、从原始数据完整重建、预期数字与排错。代码包含 `scripts/package_reproducible.py`、`scripts/verify_package.py`、`tests/test_reproducible_package.py`、`tests/test_reproduction_tutorial.py`；包内带源码、测试、依赖、公开词典、分析用派生表、参考结果与最终交付物，不带受限原始数据。
- 修正两本结果工作簿的样本口径：分析样本公司数由误写的 3,893 改为 **3,773**（16,408 个公司-年度），并重新生成中英文工作簿。`scripts/build_results_excel.py` 的四行说明同步更正。
- 新增 `scripts/build_reproduction_tutorial.py`（Markdown → Word/PDF，支持标题、表格、代码块、分页、页眉页码）；教程检查确认英文部分全部位于中文部分之前。
- 归档并纳入最新答辩材料：`Group12A2_中英对照_演讲总结与答辩手册`（md/docx/pdf）、`Group12A2_Presenter_QA_EN.md`、`Group12A2_Reply_to_Teammate_EN.md`、`Project_Summary_EN.docx`；演示稿与 12 页讲稿的源文件及构建脚本一并纳入版本控制。旧版 `Presentation_Speech_EN.docx`、旧演示稿与本轮草稿保留在本地但不入库。
- 提交包统一改为易读文件名：`Group12A2_Submission_2026-12-13.zip` 与 `Group12A2_Supplementary_2026-12-13.zip`；README 同步更新入口、提交包与代码包说明。
- 数据文档纠偏：`data/raw/` 三份 README 改用现行文件名 `FIN_Audit.xlsx` / `STK_Violation_Main.xlsx` 与 2021–2025 年度口径；`docs/reproducibility_guide.md`、`docs/csmar_download_guide.md`、`docs/cninfo_download_guide.md`、`docs/csmar_event_data_guide.md` 顶部加“以新教程为准”的现行说明。
- 测试：全量 **241 通过**（34.74 s，3 warnings），报告 `tests/reports/2026-12-16-23-25.report-1.md`；代码包解压副本 240 通过 + 1 个可选真实 PDF 测试跳过，快速路径 8 条命令全部成功。

## 2026-12-13

- 演示稿修三处：第 5 页「CSMAR 财务报表 / 外部结果」标签框 2.05 → 5.85 in，消除与正文压字；第 8 页重合度 0.132 → **0.116**、0.286 → **0.285**（与 `outputs/tables/ranking_overlap.csv` 对齐）；第 11 页增量上界由「≤0.008」改为「≤0.012（四格 0.008）」，与 v0.8 一致。删除模板自带的「pcl.」水印（两处 master 与标题页）。`_build_deck.py` 补 banner 与修订记录。
- 新增 `_finalise_deck.py`：把 `Presentation_Speech_EN_12slides.docx` 的分页讲稿（含时间轴）写入 12 页备注，合计 1,294 词（约 10 分钟）；同时清除模板水印。
- 新增 `scripts/package_submission.py`：按统一长名生成两个压缩包——**正件**（论文 v0.8 docx/pdf、12 页演示稿 pptx/pdf、英文讲稿 docx/pdf、清单）与**补充+复现包**（两本结果工作簿、独立核验报告、audit bundle、18 张结果表、9 张图、src/scripts/tests、复现与数据获取指南）。
- 统一命名口径：`Group12A2 Screening Financial Disclosure Risk through Textual-Financial Feature Fusion and Explainable Anomaly Detection - Evidence from Chinese A-share Manufacturing Firms, 2021–2025`，文档以「- Report / - Slides / - Speech」区分，压缩包以「- Submission / - Supplementary」区分。**注意**：用户示例里的 2021–2023 是旧窗口，现稿为 2021–2025，命名按现窗口。
- 文档年份口径同步：`README.md` 标题与样本句（2021–2023 → **2021–2025**）、`docs/reproducibility_guide.md` §1.1 与事件表示例行、`docs/cninfo_download_guide.md` 工作量与分批说明；`docs/csmar_download_guide.md` 与 `docs/csmar_event_data_guide.md` 顶部加版本说明（原按 2020–2023 / 2021–2023 窗口写就，现行 2021–2025，口径不变）。
- 测试：全量 **236 通过**（36.76 s，3 warnings），报告 `tests/reports/2026-12-13-14-13.report-1.md`。

## 2026-12-06

- 提交前核对（只读）：隔离副本重跑 15 个阶段（pytest、run_07/07b/07c/11/12/18、图表、两本工作簿、run_17 审计、v0.5→v0.7 装配链、中文稿）全部 exit 0；结果表、图、稿件与已发布件逐项一致（工作簿仅生成时间戳不同）。报告 `outputs/reports/pre_submission_check_2026-12-06.md`（P0×3 / P1×8 / P2×17）。
- 新增 `scripts/patch_manuscript_v08.py`：以 v0.7 为母版生成 `Group12A2_Final_EN_v0.8.docx`/`.pdf`（**19 页**：正文 11 + 参考文献 2 + 附录 6），落实复查意见。附录 A.3 的 strict AUC 0.600 [0.584, 0.619] / 0.596 改为发布口径 **0.603 [0.586, 0.622] / 0.598**；表 B4「Calendar-year」块 4 个非标意见行改用 16,408 窗口值（+0.004 / −0.000 / +0.002 / +0.006），并在表题注明两块的样本；摘要与结论的增量上界统一为「主表 ≤0.008、全稳健集 ≤0.012」。
- 交叉引用与表述修正：正文 10 处 `Appendix B.x`/`Table 5.6` 按实际表号改写（Table B2/B3/B4/B5/B6、Table 5.3），DEPI 出处由 §5.1 改为 §3.4，附录 B 导语由「three tables」改为六张表；Table 5.2 表题不再承诺区间；§5.4 删除与 B4 冲突的「only for the autoencoder」句；§5.5 的「regulators later acted on」改为同期审计意见与次年前瞻违规分述。
- 论证与披露：删除未报告的 2025 样本外承诺与无表的「component decomposition」措辞；主结论改为「M-Score 按发表方向不跟踪审计意见（反向 AUC 0.737）」，不再使用 audit-risk 构念；§5.5 新增「Four further boundaries」段，披露 2024 文本来源、2021 年 920xxx 文本缺口（68/129）、DEPI 中性化、同期标签与按企业年的区间。
- 配套修正：正文「172 automated tests」→ **227**（当前收集数）；`scripts/build_results_excel.py` 英文版 Notes 的旧计数（188/327、5/8 区间）改为 322/593、0/8，并重新生成英文工作簿；新增 `tests/test_patch_manuscript_v08.py`（9 个用例），全量 **236 通过**。
- 未处理（按用户决定）：演示稿三项 P0 交组员，另出英文建议书 `outputs/reports/P0_revision_brief_2026-12-06_EN.md`；表 A1 第 2–3 行（0.802→0.805、12,586/254→12,770/256）与中文稿同步暂缓（改动会波及演示第 17 页，见建议书第 4 节）；页数口径问题留待向导师确认。

## 2026-12-05

- 新增 `scripts/patch_manuscript_v06.py`：以 v0.5 为母版生成 `Group12A2_Final_EN_v0.6.docx`/`.pdf`（19 页），v0.5 原文件保留为历史稿。并入组员提供的三张图（Figure 5.5 监督式增量、Figure A1 分支实验、Figure B1 阈值富集），图题与 Note 按原文落位，正文在 §5.3、§5.6、附录 A 三处句末补括号引用；三张图数据经逐图读数与 `outputs/tables/` 核对，均为 2021–2025 当前口径，未沿用旧数据。
- 版式修正：References 与 `Appendix A` 各另起一页（对齐 v0.3 的页面节奏）；参考文献改齐左并保留 APA 7 悬挂缩进（原先继承两端对齐，条目内单词间距被拉开）；十张表按 6.26" 版心重排为固定列宽、单元格 9 pt、数值列右对齐、表头跨页重复、整表不拆页——表格单元格原先继承 Normal 的两端对齐，B3 第 3 栏等处因此出现大块字距空洞，现随重排消失；图题统一居中加粗 10 pt、图注斜体 9 pt；修去 §5.5 首句与 B.3 首句的误加粗。
- 新增 `tests/test_patch_manuscript_v06.py`（10 个用例：列宽分配、数值栏判定、表格重排、参考文献齐左、交叉引用、分页与成品结构）；全量 **218 通过**。
- 踩坑记录：WPS 打开源 docx 导出 PDF 时会回存源文件，`outputs/work/wps_pdf.py` 已改为先复制到临时目录再转换，并校验源文件哈希不变。
- v0.7 修正组员核对出的三张图：v0.6 内嵌的 Figure 5.1/5.2/5.4 仍是 2021–2023 旧口径（ρ 0.136 / −0.029 / 0.103 / 0.009、富集 1.87× 系列、AUC 0.64 / 0.52 / 0.62 / 0.47 / 0.40），与表 5.1、5.2、5.4 相矛盾；现改嵌 `outputs/figures/manuscript/figure_5_2_spearman.png`、`figure_5_3_enrichment.png`、`figure_5_5_external_auc.png`（−0.033 / −0.021 / −0.019 / −0.026；2.54 / 0.92 / 2.23 / 2.01；0.79 / 0.60 等），显示宽度不变、图高按原比例重算。
- 删除重复的结论段（无标题的那一份）及其上方错位的附录 A 导语；结论中「increments are within 0.018 of zero」改为「0.012」——原值无出处，审计表 B4 的最大正增量为 +0.012、主表为 +0.008。
- 清理 §5.2 正文残留的 Markdown 星号（`*below*` → `below`）；Figure 5.1 图注原称「星号标注 p<0.05」，而重绘图并无星号，改为「四个系数均在 5% 水平显著」。
- 交付件 `Group12A2_Final_EN_v0.7.docx` / `.pdf`（**18 页**：正文 10 + 参考文献 2 + 附录 6），v0.6 转入历史稿；新增 `scripts/patch_manuscript_v07.py` 与 `tests/test_patch_manuscript_v07.py`（9 个用例），全量 **227 通过**。

## 2026-11-26

- 数据窗口扩展到 2021–2025（教授第 2 条意见）：`src/data_ingestion/csmar_parser.py` 用 `FIRST_FISCAL_YEAR = 2019` / `LAST_FISCAL_YEAR = 2025` 取代写死的 `SAMPLE_FISCAL_YEARS = (2020, 2021, 2022, 2023)`，`_parse_period()` 的期间上下界同步改为由常量推导（原实现把 2024 之后的报表静默丢弃）；`src/config.py` 的 `SAMPLE_YEARS` 改为五年度；`scripts/run_02_download_annual_reports.py` 的 `--year` 取值扩到 2024/2025。
- 新增 `scripts/run_00_coverage_gate.py`（阶段 0 可行性闸门）：逐年统计框架内企业年、已下载年报、六项财务输入完整、Beneish 输入完整与完整率，当年完整案例数低于上一年 90% 即判 FAIL，报告写 `outputs/reports/phase0_2025_coverage.md`。
- 闸门结果：FY2021–FY2025 的 Beneish 完整案例为 3,156 / 3,394 / 3,595 / 3,661 / 3,757，占框架 99.7%–99.9%；FY2025 为 FY2024 的 1.026 倍（阈值 0.90），**PASS**。样本框架重建为 17,600 企业年 / 3,893 家，`download_checklist.csv` 增加 `fiscal_2024` 与 `fiscal_2025`。
- 年报获取与文本抽取补齐：2025 年 3,762 份 PDF 全量下载、MD&A 抽取 3,746/3,762 成功（`run_05 --workers 12`，约 61 分钟）；2024 年并入 `DSW_all` 既有 5,114 行文本并补抓至 5,118；2021–2023 补抓中 920xxx 新代码无法回溯旧代码期间的年报，记为样本损耗而非缺陷。修复两处 CNINFO 客户端缺陷：`is_annual_report_title()` 原先要求标题含「20XX年年度报告」，把「年报全文」「2023年年报全文」「2021年度定期报告全文-更新后」等真实标题判为无此文件（2021–2024 补抓 0/91、0/17、1/12、1/229）；`search_annual_reports()` 原先对 920xxx 用北交所 `category_ndbg_bj` 分页取不到第 1 页，改为按代码段路由到深交所目录并保留北交所兜底。`tests/test_cninfo_client.py` 增至 18 个用例。
- 五年度重跑（n = 16,408 / 3,773 家，占框架 93.2%）：四个排序对 Beneish 的 ρ 全部落入显著区间（finance −0.033，p < 0.001；text −0.021；fused −0.019；AE −0.026）；非标意见 AUC 仅财务 0.787 [0.762, 0.809]、融合 0.759、自编码器 0.696、Beneish **0.263**；监督式增量 logit −0.0005、HGB +0.0038，八个区间无一排除零。
- 新增前瞻标签可得性闸门：`src/config.py` 增 `VIOLATION_SNAPSHOT = (2026, 10, 20)` 与 `complete_t1_years()`，只有 t+1 全年落在快照之前（含一年供应商滞后）的财政年度才计入违规结局，结果限定为 2021–2023；`scripts/run_07b_event_models.py` 与 `run_07c_strict_timing.py` 均按此过滤。证据：t+1 违规率由 2021–2023 的约 21% 降到 2024 年 13.5%、2025 年 1.0%。
- 第 3、4 部分重组（教授第 3 条意见）：新增 `src/reporting/manuscript_v04_text.py` 持有新正文，§3 由 755 词改写为 750 词（新增 3.4 评估设计，承接原 §4.5），§4 由 1,231 词压到 379 词（删去与 §3 重复的模型参数、样本数字与 4.6 局限段，4.6 并入 §5.5）；`scripts/patch_manuscript_v05.py` 按锚点替换并同步 24 条 APA 参考文献、17 处正文引用与年度窗口字符串。
- 参考文献统一为 APA 7（教授第 1 条意见）：新增 `src/reporting/references_apa.py`，24 条按第一作者字母序，正文方括号编号全部改为作者—年份（含多引按字母序、区间展开）；`tests/test_references_apa.py` 12 个用例。
- 图表扩充（教授第 4 条意见）：新增 `outputs/figures/manuscript/figure_4_1_pipeline.png`（三阶段流程图）与 `figure_5_7_year_diagnostics.png`（Beneish 临界值逐年漂移与排序质量），连同原有四图共六图；`scripts/build_report_figures.py` 增加 `figure_41_pipeline()`、`figure_51_sample()` 等构建函数。
- 第 5 部分改由新模块持有文本：新增 `src/reporting/manuscript_v04_section5.py`（`section5()` / `section5_tables()` / `abstract()` / `conclusion()`）与 `src/reporting/manuscript_v04_appendix.py`（A1、B1–B6 全部按当前表格重算），`scripts/patch_section5_v06.py` 负责写入、插表、插图、回填摘要与结论、修正表题与引言数字。§5 正文由 2,742 词压到 1,346 词，全文 8,171 → 6,013 词。
- 交付件重建：`Group12A2_Final_EN_v0.5.docx` / `.pdf`（**19 页**：正文 11 页 + 附录 8 页，正文含图 4.1 与图 5.1–5.4 共五图）；中文稿由三路并行翻译合并为 `docs/manuscript_chinese_draft.md`，`scripts/assemble_chinese_draft.py` 逐表注入并翻译 111 个标签格，`scripts/run_13_build_chinese_docx.py` 生成 `Group12A2_Final_CN.docx` / `.pdf`（**22 页**，五张图齐全，表格后留 6 磅间距）。流程图另有中文版 `figure_4_1_pipeline_cn.png`（`figure_41_pipeline("cn")`，微软雅黑），中文稿使用该版本。
- 两张结果工作簿改为全部从 `outputs/tables/` 现算：`scripts/build_results_excel.py` 增 `year_rho()`、`sample_line()`、`rho_line()`、`delta_line()`，删去 v0.1 词典对照表（三年期数字无法在五年面板重算），中文版 6 张表、英文版同构；`tests/test_build_results_excel.py` 同步。
- 修正 `src/pipeline.py:89` 的证券代码类型缺陷：`pd.read_csv()` 未指定 `dtype`，`000008` 被推断为整数 `8` 写进 `outputs/tables/anomaly_scores.csv`，而下游 26 处各自 `zfill(6)` 补偿。改为 `dtype={"symbol": str}` 并统一补零；重跑 `run_07` / `run_07b` 后分数与全部指标逐位不变。
- 新增独立核验脚本 `scripts/run_17_audit_results.py`（不复用流水线自身的指标函数）：从 `FIN_Audit.xlsx` 与 `STK_Violation_Main.xlsx` 原始表重算标签、从保存的分数表重算相关系数、AUC、富集、重叠、SHAP 份额，并重跑监督式五折。结果 **62 项检查 0 项失败**，报告写 `outputs/reports/audit_2026-11-26.md`；顺带导出 `outputs/tables/audit_intervals.json`（按公司整群重抽的区间、闸门 gated/ungated 对比）。
- §5.6 增补两句基于核验的披露：前瞻标签滤除对基准而非对本方法不利（五年全计分时仅财务 0.594、M-Score 0.439）；置信区间按公司-年度独立重抽，按整家公司重抽会把主区间由 [0.762, 0.809] 放宽到 [0.753, 0.820]。
- 交付件同步重建（英文 19 页、中文 22 页），`CHANGELOG`、`README`、计划书状态一并更新。

## 2026-11-24

- 新增通俗解读报告（外行向，中英各一份）：`docs/interpretation_report_cn.md` 与 `docs/interpretation_report_en.md`。面向零会计/零机器学习背景读者，逐节解释年报与两类监管结果、样本流失链、9 个特征、Beneish M-Score 八变量、孤立森林与自编码器、SHAP、全部评估指标与结果表，并附术语表、FAQ 与工程复现说明；所有数字与 v0.3 定稿、`outputs/tables/*.csv` 逐项核对（含 lift 6.37/4.95/3.76 与富集口径校准）。
- `README.md` 增「给完全外行讲清这个项目」入口与解读报告条目；英文交付物表把定稿改为指向 v0.3（原文指旧稿）。
- 新建 `docs/revision/v0.3_consistency_revision.md`（36 条问题逐条判定：17 成立 / 3 部分成立 / 10 不成立，另 6 条为本次自查新增；同一文件内含 8 条保留结论、10 条禁用措辞、6 条必须披露项、执行结果与证据索引 —— 原本拆成登记册与边界清单两份，按「文档收敛到一份」的要求合并），并把修订计划落到 `.github/plans/2026-11-24-v0.3-consistency-revision.md`。
- 完成正文闭合（Phase 1）：`scripts/patch_manuscript_v03.py` 对三个 docx 源文件做锚点式替换，共 14 组修正 —— 600870 案例改为「两者一致、且该年 t+1 有披露违规」、摘要 AE 相关系数改为 −0.007（p = 0.528）、「below chance at both thresholds」改为分阈值表述、结论段把「融合块增量为负」更正为「文本块更差」、附录 A.1 与 §5.5 口径统一、删除悬空的「§5.1 describes the repair」、TF-IDF 段落改为显式声明不可比、Beneish 阈值措辞由「literal/conventional」改为「legacy」并补 DEPI 中性化披露、SHAP 补「模型自身输出单位、与 0–1 分数不可加」说明。
- 完成证据闭合（Phase 2）：新增 `strict_forward_labels()` 与 `scripts/run_07c_strict_timing.py`，用「公告日必须晚于年报披露日」的严格门槛重算 —— 任一违规 1,965 → 1,543（掉 21.5%）、披露违规 1,337 → 1,040（掉 22.2%），财务块对披露违规的 AUC 由 0.596 升到 0.600 [0.584, 0.619]，结论方向不变。新增 `scripts/run_08_lexicon_control.py`，用 `data/archive_v0.1/` 旧词典在修复后的同一 9,239 行上重算：融合 ρ −0.021 → −0.018、文本 ρ −0.048 → −0.026、可读性完全一致，证明附录里那次符号翻转来自数据修复而非词典。
- 完成证据补齐（Phase 4）：压缩版摘要按「摘要臃肿」条目收紧 461→419 词、四句新证据改用短版（M-Score 尾部与 overlap 口径下沉到附录 B.3 导语），**正文页数守住 15 页**；新增 `src/reporting/docx_blocks.py` 与 `scripts/patch_manuscript_v04.py`，在正文补 4 句（BSE 覆盖 202 家 / 408 行 = 4.4%、M-Score 尾部 −387.1～9,182.9 与 33 行 |M|>20、16 格配对增量、重叠口径 |A∩B|/|A|），在附录新建 B.3 与三张表（B4 配对增量 16 行 / B5 样本流失 5 步 10,172→9,239 / B6 四类标签定义与计数）。
- 结构整理：把 680 行的补丁脚本与两个重算脚本拆成 `src/reporting/{docx_patch,pdf_export,revision_reports,revision_checks,manuscript_revision,docx_blocks}.py` 与 `src/evaluation/{timing_eval,lexicon_control}.py`，脚本只留薄入口；重构前后六张表逐值比对 `maxdiff = 0.00e+00`。新增 `tests/test_import_graph.py` 防循环依赖，测试从 165 增至 **172/172 通过**。
- PDF 导出改为 `src/reporting/pdf_export.py`：先试 pywin32、再试 `pwsh` 调 Word COM，且以「产出的 PDF 能被 pypdf 读出页数」为成功判据（Word 退出时抛 COMException 也算成功）。唯一交付物 `outputs/manuscript/Group12A2_Final_EN_v0.3.docx` + `.pdf` 重建为 **22 页**（15 页正文 + 附录 7 页，137 段 / 10 表 / 8,274 词）。

## 2026-11-23

- 精简版按“压到 12–15 页”清单执行（除参考文献字号/栏数一项外全部）：§5.6 两版对照（含表 5.4）、表 5.1 与表 5.3 移入补充附录，删去图 5.1 / 5.4 / 5.6 并把余下三图重编号为图 5.1–5.3，表 5.5 / 5.6 顺次改为表 5.1 / 5.2；`scripts/patch_manuscript_docx.py` 增 `TABLE_REMAP`、`FIGURE_REMAP`、`_drop_figure_block()`、`_remap_paragraphs()`、`slim_compact()`、`split_appendices()`、`tighten_typography()`。
- 版面压缩：正文行距 1.45 → 1.2，三图高度上限 2.3 in；`11.23base/Group12A2_Final_EN_corrected_compact.docx` 由 22 页降至 **15 页**（117 段 / 3 表 / 3 图 / 6,827 词），附录另存 `11.23base/Group12A2_Final_EN_corrected_compact_appendix.docx`（**4 页**，14 段 / 4 表，含表 A1、B1–B3）。说明：仅把表移入附录并不减页（附录仍占页），页数下降来自删图、合并段落与行距。
- 交叉引用随之改写：正文改指 `Supplementary Table B1/B2` 与 `the supplementary appendix`，原 §5.7 重编号为 §5.6，原 `Section 5.6` 改指补充附录；英文母本（23 页 / 145 段 / 7 表 / 6 图）与中文版（87 段 / 7 表）保持不变；全套 **130/130 通过**。

- 新增 §5.8「样本、年份与结果定义的稳健性检验」与表 5.7（9×6 双面板），把 `DSW_all` / `DSW_dv` / `DSW_branch` 三处分支实验并入主论文，仅作测量敏感性证据：`scripts/build_section5.py` 增 `EXT` 数据层、`_table_57()` / `_table_57_cn()`、`_section58_en()` / `_section58_cn()`，正文 766 词，四个小节分别为行业×年份 2×2、逐年 q90 阈值、六标签结果定义、两项零结果。
- 收窄“文本无增量”表述：摘要、§5.2 结论句、§5.5 与结论段均限定为“对 Beneish 式**无监督**排序无增量”，并补一句“监督式监管标签上融合的增量绝对值 ≤0.018，且凡能与零区分之处为负”（依 `DSW_dv` 的 12 组区间，7 组整体为负）。
- 中文版结论段沿用旧数字，本次按英文重写（段 78/79）：清除 ρ=0.136、0.103、富集 1.22、SHAP 65.9%/34.1%、重叠 0.828；中文摘要同步。中文稿现 87 段 / 7 表。
- `scripts/patch_manuscript_docx.py` 重写为函数式就地打补丁（`clone_para` / `clone_table` / `fill_table` / `insert_section58` / `insert_compact`）：英文母本 145 段 / 7 表 / 6 图，另出精简版 `11.23base/Group12A2_Final_EN_corrected_compact.docx`（138 段，正文仅一句补充说明，表 5.7 与过程移入附录 A 及表 A1）。
- 新增 4 项回归测试（表 5.7 形状与面板、§5.8 键集、措辞收窄、中文结论对齐），全套 **130/130 通过**；页数：英文全文 23 页、精简版 22 页、中文 10 页。

- 第二轮数据修复（列取错）：`src/data_ingestion/csmar_parser.py` 的 `CODE_ALIASES` 把 `revenue` 从“营业总收入”（B001100000）改为“营业收入”（B001101000），`cogs` 从“营业总成本”改为“营业成本”（B001201000）；`probe_field_columns()` 改为按别名优先级查找；`depreciation` 别名置空（直接法现金流量表无折旧行），`src/features/beneish.py` 将 DEPI 中性化为 1.0。
- 重跑 `run_03 → 06 → 03b → 07 → 07b → 11 → 12`：样本 8,000 增至 **9,239 firm-years / 3,488 firms**（90.8%）；事件表此前停在 8,000 行，一并重跑；Beneish 命中率 35.2% 改为 18.2%，Spearman finance/text/fused/AE 为 −0.021/−0.026/−0.018/−0.007，非标意见 AUC 0.812 改为 0.802，Beneish 0.328 改为 0.242（方向相反）。
- `scripts/build_section5.py` 再次改写：新增 `_corr_clause()` 与 `_mscore_components()`，§5.7 补上 Beneish 方向为负的分解（非标组 TATA −0.105、SGI 0.885，系数奖励正应计与增长），表 5.4 末行与表 5.6 表述收紧为“8 个组合全为正但无区间排除 0”。
- 重新生成 `docs/manuscript_experiment_section.md`、中文版、`outputs/manuscript/Group12A2_Final_EN.docx`、两张结果工作簿与六张图，并刷新 `11.23base/Group12A2_Final_EN_corrected.docx`（131 段 / 6 表 / 6 图）。
- 新增 `scripts/run_02b_audit_data.py`：季报/年报期间核查、中间表逐值比对、开盘余额污染与滞后回归、特征格式范围、PDF 年份对齐、事件标签、输出表 NaN/inf；报告写 `outputs/reports/data_audit_2026-11-23.md`。
- 更新 `tests/test_build_results_excel.py` 与 `tests/test_build_section5.py` 期望值，全套 **126/126 通过**。

- 修复财务中间表合并缺陷：`src/data_ingestion/csmar_parser.py` 新增 `_parse_period_end()` 与 `period_end` 列，`build_finance_intermediate()` 与 `scripts/run_03_build_finance_intermediate.py` 只取 12-31 年报行、按 `symbol + fiscal_year` 键对齐合并三张报表（原先按位置 `combine_first`，导致 73.4% 的年份资产负债表滞后一年）。
- 全流程重跑（`run_03 → 06 → 07 → 07b → 11 → 12`）：完整样本 8,140 → 8,000 firm-years / 3,186 家；M > −1.78 命中率 62.8% → 35.2%；Spearman finance/fused 由 +0.136/+0.103 变为 −0.048/−0.046；非标意见 AUC 0.640 → 0.812，Beneish 仅 0.328；披露类违规 AUC 0.549 → 0.595。
- `scripts/build_section5.py` §5 叙述全部重写（负相关、35.2%、平铺 SHAP、v0.1 数据口径说明、披露类违规口径），中英文 markdown 与 `outputs/manuscript/Group12A2_Final_CN.docx` 同步重生成。
- 新增 `scripts/build_report_figures.py`：重画六张英文图并替换进 `11.23base/Group12A2_Final_EN_corrected.docx`（段落 + 表格 + 图全部更新，保留组员图例结构）。
- `scripts/build_results_excel.py` 重生成中英结果工作簿；更新 `tests/test_build_results_excel.py` 与 `tests/test_build_section5.py` 期望值，全套 **126/126 通过**。
- `11.23base/核对报告-2026-11-23.md` 更新为终版数字与已完成清单。

按日期分组，从新到旧。

## 2026-11-22

- 新增 `scripts/build_results_excel.py`：按当前定稿成果生成结果汇总工作簿 `outputs/Group12A2_Results_Summary.xlsx`（7 张表：总览 / RQ1 主结果 / RQ2 可解释 / RQ3 稳健性 / §5.7 外部检验 / §5.6 两版对比 / 说明，含 6 张原生 Excel 图表）。数字全部在运行时从 `outputs/tables/` 现算，与论文 §5 同源；`tests/test_build_results_excel.py` 7 个测试，全套 **121/121 通过**。
- 同脚本新增 `--lang en`：英文版工作簿 `outputs/Group12A2_Results_Summary_EN.xlsx`（英文表名/标签/注释/图表标题，数字与中文版同一来源）；英文测试 5 个，全套 **126/126 通过**。

## 2026-11-12

- 新增 `scripts/run_16_verify_manuscript.py`：用当前 `outputs/tables/` 与 `outputs/manuscript/source/` 母版重建中英 docx，与交付件逐段落、逐表格比对，并抽查头条数字（事件 AUC 0.640 / Beneish 0.405、校准富集 1.867）与章节标记（§5.6、§5.7、Table 5.5/5.6），最后打印交付件页数与时间。交付前跑一次即可确认「定稿 = 当前管线输出」。
- 交付件自检结果：EN 109 段 / 6 表、CN 73 段 / 6 表，与重建结果**完全一致**；PDF 分别为 15 页与 9 页。
- 修正过期计数：`GUIDE.md` 的「77 个用例」与 `docs/reproducibility_guide.md` 的「当前 77 个」改为 114；`GUIDE.md` 阶段表补 `run_16_verify_manuscript.py` 一行。
- 遗留：`outputs/slides/Group12A2_Deck.pptx` 仍是 11-11 04:29 的版本，数字为第二版但**尚未加入 §5.7 外部检验**（结论页仍写 "MD&A text features add none"）。

## 2026-11-11

- 项目文件整理（数据源 / 第一版 / 第二版 / 各分支 / 定稿 五层）：新建 `course_materials/`（课程原始材料与版权声明）、`data/archive_v0.1/`（引导词典、v0.1 文本特征、v0.1 特征表）、`outputs/archive_v0.1/`（v0.1 全套结果表 + 最早一轮图表）、`outputs/branches/`（四份分支报告与探针 CSV）；`data/raw/csmar/STK_LISTEDCOINFOANL.xlsx` 归入数据源；旧的单文件提交副本、`docs/CSMAR guide.docx`、演示 SVG 草稿、`slides_preview/` 与全部版式探针移出并删除（46 MB）。
- 新增 `docs/project_layout.md`（项目文件地图：五层结构、定稿清单、v0.1 归档、分支表、数据源树、清理方式），并由 `README.md`、`GUIDE.md` §0/§2/§3/§4、各目录 README 统一指向它。
- 路径重定向：`src/config.py` 的 `LISTEDCO_INFO_XLSX`、`build_section5.py` 的 `V01_TABLES`、`build_dictionary_v02.py`/`run_05b`/`run_05c` 的备份目录、`analyze_branch_beneish_components.py` 与 `run_07b_event_models.py` 的输出、`compare_runs.py` 的默认 `--old`，以及 16 处文档引用同步到新位置。
- 新增 `scripts/run_15_cleanup_workspace.py`：清理 `_trash/`、`outputs/.tmp/*.univer`、根目录课程材料重复副本与缓存目录；默认干跑，`--apply` 才删除，并逐个报告被占用的文件。`scripts/_bench_extract.py`、`scripts/read_slide_structure.js` 移入 `scripts/archive/`。
- `.gitignore` 增 `_trash/` 与 `outputs/.tmp/`；遗留 18 个探针 `.univer` 与根目录两份课程材料副本（合计约 472 MB）因 Univer 服务持有句柄暂未删除，重启 DSH 后跑一次 `run_15 --apply` 即可。
- 单测 **114/114 通过**。
- 新增 §5.7「真实监管结果外部检验」（英文 `5.7 External Validation Against Real Regulatory Outcomes`）与 Table 5.5（5 个排序 × 非标审计意见 / t+1 披露类违规的 AUC 与前 10% 富集）、Table 5.6（按公司分组 5 折交叉验证 AUC 与 ΔAUC）：`build_section5.py` 增加 `_load_event_numbers()`、`_table_55`/`_table_56`（含中文版）、`_section57_en`/`_section57_cn`、`_abstract_external`/`_abstract_external_cn` 与中英文 Word 插入逻辑（英文锚 §5.5 正文、中文锚 `CN_SLOT_S55`）；markdown、中英 docx 与中文完整稿同步。
- 新增 `src/data_ingestion/event_parser.py`（解析 CSMAR `FIN_Audit.xlsx` / `STK_Violation_Main.xlsx`：跳过中英标签两行、代码 zfill(6)、审计意见窄/宽口径分类、违规 t+1 对齐）、`scripts/run_03b_build_event_table.py`（→ `data/processed/event_table.csv`，188 条非标意见 2.31%、327 条宽口径 4.02%、1,757 条 t+1 违规 21.58%、1,196 条披露类 14.69%）。
- 新增 `src/evaluation/event_eval.py`（bootstrap AUC/lift/recall、`StratifiedGroupKFold(groups=symbol)` OOF 预测、配对 ΔAUC）与 `scripts/run_07b_event_models.py`（四个标签 × 五个排序 × 三组特征 × 两种模型）；实测财务单独排序对非标意见 AUC 0.640、前 10% 富集 2.18×、Beneish 代理仅 0.405；文本单独在所有标签都弱于财务，但融合的 ΔAUC 全为正（+0.007~+0.026，5/8 区间不含 0）。
- 页数收敛：加入 §5.7 后英文终稿一度 16 页（超 12–15 页），新增 `BODY_LINE_SPACING = 1.45` 与 `_fit_body_spacing()`（只压原本 1.5 倍的正文段落）→ 英文 109 段 6 表 15 页、中文 73 段 6 表 9 页。
- 文档同步：`docs/manuscript_chinese_draft.md` 新增中文 §5.7 与摘要/结论外部检验句；`docs/manuscript_conclusion_section.md` 新增第四点结论并改写局限段；`docs/reproducibility_guide.md` 新增 §3.2（事件数据管线四脚本、两张表、`--boot` 用法）与 §7 §5.7/行距条目；`docs/team_handoff.md` 升 v0.3（新交付件段数与页数、外部检验数字、新命令）；`GUIDE.md` 更新头条数字、阶段表两行与交付件页数。
- 单测：`tests/test_build_section5.py` 新增 Table 5.5/5.6 中英形状、ΔAUC 列与 §5.7 段落断言，全套 **114/114 通过**。
- 新增 `scripts/run_14_publish_pdfs.py`：把 `outputs/.tmp/final_*.pdf` 覆盖到 `outputs/manuscript/`，逐个报告被 Acrobat/WPS 锁定的目标（退出码 2），避免手工复制时的静默失败。
- 新增 `docs/csmar_event_data_guide.md`：第二轮换结果变量所需的 CSMAR 数据指引——审计意见（必下）、会计差错更正/财务重述、违规处理、特别处理（可选）四张表的库路径、时间窗口、目标字段、导出命名（`data/raw/csmar_events/`）、自检方法、七个常见坑与"按订阅权限怎么选"的决策树；同时说明问询函不在 CSMAR 及其替代来源（交易所官网爬虫 / CNRDS / textdata）。
- 新增 `scripts/run_00c_inspect_csmar_export.py`：打印任意 CSMAR 导出（xlsx/csv）的 sheet、列名、行数、证券代码样例与长度，用于下载后 5 分钟自检（前导零、行数量级、意见类型列可读性），并已用根目录 `STK_LISTEDCOINFOANL.xlsx` 验证。
- 新增 `data/raw/csmar_events/README.md`（本地目录，data/ 不入库）：规定四个文件名与《数据说明》保留规则。
- `GUIDE.md`：§1.2 数据来源表新增事件变量指引入口，§5 阶段表新增 `run_00c_inspect_csmar_export.py`。

- 新增 §5.6「从第一版到第二版：做法改进与结果差异」（英文 `5.6 From the First to the Second Specification`）与 Table 5.4（10×3 设定对比）：`build_section5.py` 增加 `_load_v01_metrics()`（读冻结的 `outputs/.tmp/v01_dual_benchmark/tables/`）、`_table_54()` / `_table_54_cn()`、`s56a`/`s56b` 段落与 Word 插入逻辑（英文锚 §5.5 正文、中文锚 `CN_SLOT_S55`），markdown 与中英 docx 同步。
- 终稿重建：英文 `Group12A2_Final_EN.docx` 101 段 4 表 → PDF **14 页**（在 12–15 页要求内），中文 `Group12A2_Final_CN.docx` 65 段 4 表 → PDF 8 页；摘要结果句同步为 v0.2（融合 0.103 / 财务 0.136 / 校准 1.84 / legacy 1.20）。
- 两版过程固化：新增 git tag `v0.1-baseline`（提交 `542395b`，第一版代码：引导词典 + 子串计数 + 仅 M > −1.78）与 `v0.2-calibrated`（第二版），第一版的数据/结果备份清单写入复现指南 §7；新增提交 `b700d27` 与清理提交 `4687e46`（不再跟踪版式探针临时文件）。
- 新增 `scripts/analyze_branch_beneish_components.py` 与 `outputs/tables/branch_component_correlations.csv`：把 M-Score 拆成 DSRI/GMI/AQI/SGI/DEPI/SGAI/LVGI/TATA 八个分量分别与四个排序求 Spearman ρ，实测文本单独对任一分量 |ρ| ≤ 0.064（财务对 DSRI −0.181、SGI 0.171）→ 排除"基准太粗"这一零成本分支。
- 新增 `outputs/reports/positive_result_branches.md`：7 个换结果变量分支的可行性评估（t+1 年报问询函为首选、非标审计意见为兜底、重述/处罚备选、内控否定与业绩预告修正排除），含数据来源、成本、文献先验、时间对齐与幸存者偏差风险清单、开工第一天的 CSMAR 订阅核对清单。
- 文档同步：`docs/manuscript_chinese_draft.md` 新增中文 5.6（含 10×3 表）；`docs/reproducibility_guide.md` 新增 §3.1 分支评估与 §7 两版版本控制条目；`GUIDE.md` 阶段表新增 `analyze_branch_beneish_components.py`。
- 单测：`tests/test_build_section5.py` 新增 Table 5.4 形状、中文表头与 §5.6 段落断言，全套 **88/88 通过**。

- 新增根目录 GUIDE.md（查阅指南，中英双语）：按「我想找 X」的检索表 + 顶层目录地图 + data 三层 + outputs 逐项清单 + scripts 阶段对照 + 五个坑 + 待确认事项。README「仓库内容」加入口，并把过时的测试用例数 39 修正为 77（实际 77/77）。
- 方向调整落地（换词典 + 重校准基准）：词典升 v0.2——姚加权等 (2021) 正式文本词表 3,585 正 / 1,633 负 + 扩充不确定性词表（~100 词），词频计数由子串改为 jieba 词元精确匹配（count_dictionary_tokens + jieba_userdict.txt 5,218 词）；Beneish 基准由单一 −1.78 改为 legacy/calibrated 双口径（calibrated=样本 M-Score 前 10% 分位）；src/pipeline.py、figures、narrate_results、descriptives、run_07 同步双基准，单测 77/77。
- 新增 scripts/run_05b_recompute_text_features.py（8 进程并行全量重提取 10,052 份年报 PDF + mda_text_{year}.jsonl 缓存），后台已启动（约 2–3 小时）；旧 text_features CSV 备份到 data/interim/v0.1_text_features_backup/。
- **v0.2 词典全量重跑完成**：run_05b 三年 10,052 份 PDF 全部重提取（2021 3,060/3,075 ok、2022 3,387、2023 3,590），run_06 特征表文本可用 9,991 条（与 v0.1 一致），run_07 重跑全部表格与图，单测 85/85。结果对比 v0.1：ρ text −0.030→−0.029、fused 0.103→0.103、AE 0.012(p=0.272)→0.009(p=0.409)；校准口径 top-10% 富集 text 1.07→0.85、fused 1.90→1.84、finance 1.87 不变；SHAP 财务 65.9%→65.4%；前 10% 重叠 finance–fused 0.828→0.817。阴性结论不变且更稳。
- 新增 scripts/run_05c_lexicon_density.py（同一 token 流上比较 v0.1/v0.2 词表命中密度，写 outputs/tables/lexicon_density.csv）：情感词每千词元 13.41→111.30（8.30×），证明否定结论不是词表过稀所致。
- 新增 scripts/compare_runs.py（对比两次运行的表格目录，输出样本、ρ、双基准富集率、SHAP、名单重叠与第一名的变化），用于 v0.1/v0.2 回归核对。
- 用 v0.2 数字回填 docs/manuscript_experiment_section.md、docs/manuscript_chinese_experiment_section.md、docs/manuscript_chinese_draft.md（摘要/§5/§6）、docs/manuscript_conclusion_section.md（§6 头条结果由占位符改为实测值）、docs/team_handoff.md。
- 重建演示稿：outputs/slides/Group12A2_Deck.pptx 与 .pdf（12 页）改用 v0.2 数字；修掉 build_slides.py 里两处硬编码（自编码器 p 值写死 0.27 → 读表 0.41、样本量写死 8,140 → 读表）。重跑 run_11_descriptives 与 run_12_narrate_results，新增 outputs/reports/v02_results_diff.md 记录 v0.1→v0.2 差异。
- 文档同步升 v0.2：feature_dictionary / reproducibility_guide / manuscript_implementation_section / manuscript_methodology_section / manuscript_assembly_checklist；修正词典标题误写（《中国上市公司文本信息披露的情感分析》→《语调、情绪及市场影响：基于金融情绪词典》）；slides 三稿与中文稿局限表述同步（bootstrap/引导版→公开词表+代理指标）。
- 新增 scripts/build_section5.py：单一数字源重写 §5 并把 Table 5.1–5.3 直接排进中英 Word 终稿（英文 91 段/中文 56 段槽位定位），解决交付件 11 页不足 12–15 页的硬风险；实测英文终稿 13 页。
- 新增 scripts/build_slides.py：从 outputs/tables 生成 12 页 16:9 演示稿 outputs/slides/Group12A2_Deck.pptx 与同名 PDF，数字与 §5 同源；新增 tests/test_build_section5.py，单测 85/85。

## 2026-11-10

- CSMAR 三表到位：用户把 FS_Combas/FS_Comins/FS_Comscfd.xlsx 放入 data/raw/csmar/（135.31/64.39/62.4 MB）；字段映射经 probe 验证全部正确，csmar_parser 无需改动；run_03 产出 finance_intermediate.csv（10,646 行×16 列）、run_06 产出 feature_table.csv（10,172 行×20 列）。
- 诊断出 CSMAR 年份范围错误：三表实际覆盖 2022–2025（资产负债表另含 2026 一季度），缺 2020 与 2021 基期年 → 导致 Beneish M-Score 仅 2023 年可算（2979/3603），2021/2022 样本无金融前值；已请用户按 docs/csmar_download_guide.md 第 40 行重新下载报告期 2020-01-01~2023-12-31 并覆盖现有文件。
- run_07 在真实数据上端到端跑通（n=2,947 个 9 特征+M-Score 完整行，均为 2023 年）：8 张图 + 7 张表全部生成；Spearman ρ = if_finance 0.021 / if_text −0.013 / if_fused 0.024 / ae_fused −0.046，top-10% 富集率 ≈1.0（单年子集，非最终结论，待三年数据补全后重跑）。
- 修复 src/pipeline.py SHAP 子采样缺陷：n>2000 时 top-1 审查优先行可能不在随机子样本内导致 `get_loc` KeyError；现强制把 top-1 行并入 SHAP 子样本，local 解释永远可用；完整套件 76/76 通过。
- 修复 src/features/beneish.py 除零缺陷：基期营收/总资产为 0 时比率产生 ±inf，25 个 M-Score 为正无穷污染基准标记与秩相关；现 inf/-inf 统一转 NaN（该 firm-year 视为 M-Score 无定义）；新增回归测试，完整套件 77/77 通过；重跑 run_06 后 finance_ok 2979→2954。
- 全量 QC 与描述统计正式生成（完整三路文本数据）：run_08 qc_summary 显示 issue_share 2021=0.62%/2022=0.47%/2023=0.70%（qc_issues 181 行）；run_11 descriptives_summary 显示下载覆盖 97.1%/99.5%/99.6%、文本可得率 96.5%/99.0%/99.0%；发现 Beneish M-Score 在 2023 年极端右偏（min −3.5e7/max 1.3e5、>−1.78 的 flag 率约 66%），作为基准适用性讨论点记录，待三年数据补全后复核。
- 三年完整实验完成（用户补全 2020–2023 CSMAR 三表）：新文件覆盖后 run_03 产出 finance_intermediate 20,103 行（balance 96,528/income 115,931/cashflow 96,525 行，均合并口径）；run_06 finance_ok 2,954→8,276；run_07 有效样本 n=8,140，Spearman ρ = if_finance 0.136(p<0.001) / if_text −0.030 / if_fused 0.103(p<0.001) / ae_fused 0.012(不显著)，top-10% 富集率 = if_finance 1.217 / if_fused 1.176；SHAP 组贡献 finance 0.659/text 0.341。诚实结论：财务异常分与 Beneish M-Score 有弱但显著的正排序相关，文本特征未带来增量（RQ1 不成立），AE 稳健性未复现。results_narrative.md 已生成。
- 论文结果回填：docs/manuscript_experiment_section.md（英文 §5）用真实数字填充（n=8,140/三年 ρ/富集/SHAP/局部分析）；docs/manuscript_chinese_draft.md 摘要与 §5/§6 全部 27 处占位符用真实结果替换（fill_chinese_placeholders.py 一次性替换，剩余占位符 NONE）。
- 英文终稿 Word 组装完成：insert_section5_results.js 在 PaperDraft（worktree wt-mwautyhj-9j1kvo）内①setText 替换旧 §5 为「5. Experiment and Results」+5.1/5.2/5.3 真实数字②摘要 appendText 结果句③插入 5.4 Robustness(RQ3)/5.5 Discussion④插入词典出处参考文献 [22]-[24]（姚加权2021/Loughran-McDonald 2011/曾庆生2018）；导出 outputs/manuscript/Group12A2_Final_EN.docx（91 段、24 条参考文献、§5 标题正确、摘要末尾含结果句）；worktree merge 被用户拒绝，保留 draft（docx 已从 worktree 导出成功，merge 为可选操作）。注意 [22]/[24] 中文文献精确标题/期刊未核实，待用户核对。
- 中文终稿 Word 组装完成：scripts/run_13_build_chinese_docx.py 把 docs/manuscript_chinese_draft.md 转成 outputs/manuscript/Group12A2_Final_CN.docx（宋体正文/黑体标题/1.5 倍行距，53 非空段，标题/摘要/关键词/§1-§6 齐全）；同时修正中文稿 §6 结论段一处不准确表述（原把财务单独 ρ=0.136 误挂「融合」，改为「财务单独模型 ρ=0.136…融合模型 ρ=0.103」）。
- 参考文献 [22]/[24] 精确出处已 web 查证并补全（原词典头部注释只给作者+年份，且标题不准）：[22] 姚加权、冯绪、王赞钧、纪荣嵘、张维《语调、情绪及市场影响：基于金融情绪词典》管理科学学报 2021,24(5):26-46（词典注释误写为《中国上市公司文本信息披露的情感分析》）；[24] 曾庆生、周波、张程、陈信元《年报语调与内部人交易：“表里如一”还是“口是心非”？》管理世界 2018,(9):143-160。英文终稿 + 中文终稿（docx+PDF）已重新生成。

## 2026-11-06

- 三路巨潮年报下载全部完成：2021=2,976 ok/189 missing、2022=3,200 ok/204 missing、2023=3,358 ok/245 missing；missing 以 920xxx 北交所新代码为主（巨潮仅按 2025-10 切换前的旧码收录）。
- 北交所旧码恢复方案落地：官方新旧代码对照表（bseinfo.net）→ data/external/bse_920_code_mapping.csv（248 行，156 个缺失 920xxx 全覆盖）；cninfo_client 新增 search_annual_reports_bse（BSE 旧码需 category 空值 + searchkey='年度报告' 单页命中，category_ndbg_bj 下 0 hits、无 category 键 0 hits、不设 searchkey 时单页 30 行内无年报）；标题过滤收紧（更正公告/说明会预告/披露提示性 等公告型标题不再误收）；新增 scripts/run_10_bse_legacy_download.py（按旧码检索、按新码落盘）；单测 62/62。
- 新增 QC 模块 src/features/qc.py 与 run_08 驱动脚本（文本特征逐行质量标记 + 下载审计并入 + qc_summary/qc_issues 输出）；run_05 增加每 25 文件断点写盘防进度丢失；单测增至 50/50。
- run_02 新增 --codes/--force 定向修复参数（审计→补下闭环）；2022/2023 MD&A 提取并行启动，checkpoint 已验证生效（25 文件即落盘）。
- 新增 docs/slides_deck_draft.md 演示稿初稿（12 页英文 slide 文案+讲者备注，结果页留占位）与 docs/team_handoff.md 组员分工交接清单（含 CSMAR 三表命名、命令速查、截止提醒）。
- run_07 端到端冒烟通过（演示特征表 n=240：pipeline→8 张图→outputs/reports/experiment_summary.md，exit 0）；修复 run_07 docstring 反斜杠 SyntaxWarning。
- 新增 scripts/run_00_env_check.py 管线就绪探针（一键显示 14 项输入的就绪/缺失状态，供组员自查）。
- data/raw/csmar/README.md 与 data/raw/cninfo/README.md：数据落位说明（CSMAR 三表精确文件名与口径、cninfo 自动目录说明）。
- locate_mda 二次修复（strong-line 打分）：目录行以「第X节」开头但正文标题独占一行时，旧逻辑误选 56 字符目录切片（实例 000408：4 tokens）；改为「标题独占一行且非目录行（无点线/页码尾数）才算强候选，否则取最长切片」；新增回归测试，单测 51/51；三路提取已用修复后代码重启（旧进程全部 kill，2022/2023 靠 checkpoint 只损失 <25 文件）。
- 新增 scripts/run_09_repair_downloads.py（读 download_audit.csv 定向重下，dry-run 默认、--apply 才下载，写 repair_log）；已 dry-run 冒烟通过。
- 新增 scripts/run_03_build_finance_intermediate.py（CSMAR 三表 → 金融中间表：probe_field_columns 只读所需列以适配 466MB 真实文件）；csmar_parser 按真实文件校准：支持现代版式（英文代码表头行+英文名称行+单位行）、Typrep 合并口径过滤、CSMAR 物料代码映射（A001000000 资产总计等）、_parse_period 自动丢弃单位行；新增现代版式 2 测试，单测 59/59。
- 修复 src/pipeline.py 两处问题：SHAP 复用已拟合的融合 IF（不再重复拟合）；top-1 局部解释行与 SHAP 子采样索引对齐（n>2000 时原实现会错位到别的公司）。新增 tests/test_pipeline.py 3 条端到端测试（输出齐全、top1 一致性、全缺行报错）；单测 57/57。
- 新增 feature_table 集成测试（样本框+金融中间表+文本帧全链路）；修复契约缺口：build_feature_table 现在会在缺 sga 列时用 sga_sales+sga_admin 兜底合成；单测 54/54。
- 新增 docs/manuscript_experiment_section.md 实验章节英文模板（24 Nov 交付，5.x 结构与表图占位）。
- 标题识别缺陷修复：部分年报标题为「YYYY年度报告」式样（缺第二个年，如 水井坊2021年度报告/北方稀土2021年度报告全文），旧过滤器只认「年年度报告」→ 大量误报 missing；新增 _has_annual_report_tag 双式样匹配 + select 同年锁定复用；run_09 二轮修复后单测 64/64。
- run_04 审计合并 repair_log（symbol/fiscal_year→code/year 列名归一、按 mtime 最新覆盖）：终审 **ok=10,051 / missing=121 / mismatched_year=0 / too_small=0**（覆盖 98.8%）；run_09 两轮合计恢复 20 个错位/缺失文件。
- 数据边界确认并文档化：121 个 missing 中 71 个为 920xxx 北交所公司在挂牌前的 NEEQ 三板年份（巨潮不收录三板公告，orgId 检索 0 结果），约 50 个为退市/重组/长期停牌类；由 QC 标记 download_missing，论文中作为数据可得性边界陈述。
- 真实数据冒烟通过：run_06 用真实样本框+资产负债表中间表+部分文本帧产出 feature_table.csv（10,172 行；text ok 1,390/missing 8,782=提取进行中；finance 0=待 FS_Comins/FS_Comscfd）；run_08 真实数据 QC 输出 qc_summary.csv（issue_share ≈0.9%）与 qc_issues.csv（121 download_missing+13 no_mda+2 suspicious_short）；三特征分布正常（readability 均值 0.0087、sentiment 0.009、uncertainty 0.0024）。
- 新增描述统计模块：src/reporting/descriptives.py（下载覆盖/文本可得性/特征摘要/Beneish 标记四类表、无 tabulate 依赖）+ scripts/run_11_descriptives.py → outputs/reports/descriptives_summary.md；真实数据冒烟：10,172 firm-years、3,694 家、下载覆盖 97.1%/99.5%/99.6%（2021/22/23）、text ok 1,390（提取进行中）；单测 68/68。
- 新增一键流程编排：scripts/run_99_full_pipeline.py（按序跑 01→03→04→05(三年)→08→06→11→07→12，--stage 过滤/--skip-05/退出码 2=前置未就绪跳过，runbook 写 outputs/reports/pipeline_runbook.md）；复现指南新增 §6。
- 新增结果叙事模块：src/reporting/narrate_results.py（把 model_metrics/topk_metrics/ranking_overlap/shap_* 表转成英文 Results 段落，RQ1-RQ3 自动填数、对角自配对剔除）+ scripts/run_12_narrate_results.py → outputs/reports/results_narrative.md（服务于 24 Nov 实验章节）；单测 73/73。
- 新增 docs/manuscript_methodology_section.md：§3 研究设计过去时改写版（对齐实际实现，超参/种子/标准化/评估全部填实：IF 500×256×seed42×top10%、AE 16-8-16 瓶颈8、winsor 1-99%、<20 稀疏组回退、Beneish -1.78、Spearman+富集率）。
- 实现章节 QA + 词典出处排查：更新 docs/manuscript_implementation_section.md 状态附录为当前数字（下载完成 10,051/121、提取 900/975/900）；确认词典文件为 UTF-8（PowerShell 显示乱码为假象）；发现词典出处（姚加权 2021、Loughran-McDonald 2011、曾庆生 2018）未列入 proposal 21 条参考文献，已在组装清单新增「待补参考文献」3 条；词典为 v0.1 引导小子集（38/33/23 词）已如实披露。
- 新增终稿组装文档：docs/manuscript_assembly_checklist.md（评分 Option 2 要求逐节对齐来源文件/状态/剩余工作 + 方法学事实索引 + 风险）；docs/manuscript_conclusion_section.md（§6 结论英文草稿，含一处待填头条结果占位）。
- 修复 run_05 断点续传缺陷：重启时 set_index('symbol').to_dict('index') 丢弃索引列，carried-over 行 symbol 变 NaN（污染 2022/2023 共 175 行，QC 显示 '000nan'）；现改为读回时重新挂回 symbol、过滤非法行、写盘前按 symbol 去重；2022/2023 任务已用修复后代码重启（NaN 行自动重提取，2021 无此问题未动）。
- 强化 MD&A 批量提取容错：`extract_mda_features()` 现在把损坏或不可读 PDF 记为 `pdf_error`（含异常类型）而不终止整批断点任务；新增回归测试，完整套件 74/74 通过（3 条既有合成样本警告）。复现指南与实验章节模板已同步 `pdf_error` 的 QC/披露口径。
- 强化 run_03 CSMAR 三表预检：利润表或现金流量表缺失时，先列明缺失文件并以 exit 2 退出，不再无意义读取 466MB 资产负债表或写出部分金融表；CLI 冒烟验证通过，新增回归测试，完整套件 75/75 通过。
- 补充 QC 回归断言：损坏或不可读年报的 `pdf_error` 状态会明确进入 `qc_issues.csv`，避免被静默视为正常样本；新增端到端一行特征→issues 表验证，完整套件 76/76 通过。
- 新增 `docs/slides_deck_spec.md`，锁定 12 页汇报的版式、英文文案、结果页替换规则与演示边界；已在 `course_paper_materials.univer` 的 `manuscript-assembly` 草稿工作区创建 Presentation Unit 并完成、检查第 1–2 页（标题、研究问题）视觉稿，均无布局 lint 问题。
- 完成评分表第三部分「System Implementation and/or Model Development」正文：英文 §4（4.1–4.6 共 23 段、约 2,600 词，研一平实语气，全部事实对齐既有代码/文档，无虚构结果）写入 Group12A2 原论文（原 §4→§5、§5→§6 已重编号，作者/摘要/§1–§3/参考文献 [1]–[21] 原样未动）；同步生成中文对照版（独立 Doc Unit，中文字体宋体）。交付：`outputs/manuscript/Group12A2_System_Implementation_EN.docx/.pdf` 与 `..._CN.docx/.pdf`；python-docx 校验通过（英文 84 段/21 条参考文献/Times New Roman，中文 23 段/宋体）。

## 2026-11-05

- 完成环境搭建：.venv（Python 3.12.14）、依赖冻结 requirements.txt、pytest 就绪（Phase 0）。
- 完成制造业样本框：3,694 家公司 / 10,172 个 firm-year（2021–2023），输出 `data/processed/` 清单与下载打卡表。
- 完成巨潮（cninfo）公告检索与 PDF 下载客户端（公共接口、免注册），端到端验证通过；启动 2021–2023 三路批量下载。
- 完成特征工程初版：financial（6 金融特征）、textual（MD&A 提取 + 3 文本特征）、beneish（M-Score 基准）、standardise（winsorise + 组内标准化），单测 14 个全过。
- 新增 docs/feature_dictionary.md 固化全部公式与预处理规则（v0.1，词典为引导版）。
- 完成 Phase 3 建模评估初版：isolation_forest（三矩阵、方向校正）、autoencoder（MLPRegressor 重建误差、超参落盘 JSON）、shap_explain（全局/分组/局部）、metrics（Spearman/事件率/enrichment/top-k 重叠）、pipeline 总编排；单测 29 个全过。
- 演示数据冒烟通过：80 家×4 年合成数据跑通全管线，fused Spearman=0.506、top-10% enrichment=4.0×、planted anomaly 命中 top1。
- 新增 CSMAR 三表容错解析器 csmar_parser（表头定位、别名映射、合并口径过滤、日期多格式），单测 4 个全过（共 33/33）。
- MD&A 定位算法修复：改为「最长标题候选切片」，正文章节不再被目录短切片截断（实测 000008：67→7,835 tokens、000012：90→11,085 tokens），并支持备用标题「经营情况讨论与分析/管理层分析与讨论」；单测增至 36/36。
- 新增特征表融合模块 feature_table（样本框+金融特征+M-Score+文本特征合并、text_quality 三分类）与 run_06 驱动脚本；单测增至 39/39。
- 新增 docs/reproducibility_guide.md 复现指南 v0.1（环境→数据→特征→建模→输出全流程命令与已知近似）。
- 修复 select_annual_report 跨年误选缺陷：选择范围锁定同年报告（含 更新后/更新前/全文 变体），无同年报告时返回 missing 而非误下其他年份；新增 2 测试（41/41 通过）；删除 4 个已确认的错位 PDF 待重下。
- 新增图件模块 src/reporting/figures.py（得分分布/富集率/特征组贡献/SHAP 重要性/排序重叠 + make_all_figures 批量）与 run_07 实验驱动（pipeline+图件+实验摘要一键出）；matplotlib 3.11.2 入 requirements；单测增至 47/47。
- 新增 docs/slides_outline.md 演示大纲骨架（12 页，含占位与分工建议）。
