# Group 12A2 Reproducible Research Repository

**A beginner's guide to checking and rebuilding the results**

**Version:** 1.1 · 17 December 2026

**Project:** Screening Financial Disclosure Risk through Textual–Financial Feature Fusion and Explainable Anomaly Detection — Evidence from Chinese A-share Manufacturing Firms, 2021–2025

**Guide:** `docs/reproduction_tutorial_en_zh.md` (this file)

**Repository:** https://github.com/Cwywwy/Group12A2_System_Implementation

**Course:** Introduction to FinTech · Group 12A2 · 2026

> This guide was originally written for the self-contained code package. The public repository does not ship that ZIP, the licensed `data/` folder, or the Word/PDF tutorial exports; where the guide says "package", use either the repository working copy or a package built from it. Contact the author if you need the complete historical code package. The repository contains code, tests, reference results, documentation and final documents; it does **not** contain raw CSMAR exports, the 24,189 annual-report PDFs, or the licensed derived tables. Section 3 explains where the input data comes from and where to put it.

<!-- pagebreak -->

## Part I — English

### 1. What this repository is

This is the reproducible research package behind the Group 12A2 FinTech paper. The study screens Chinese A-share manufacturing firms for financial-disclosure risk over 2021–2025, using 2020 as the base year for growth rates and the Beneish M-Score. It combines six financial features with three features extracted from the Management Discussion and Analysis (MD&A) section of each annual report. Three Isolation Forest models (finance-only, text-only and fused) and a fused autoencoder rank firm-years from most to least unusual; SHAP explains the rankings. The rankings are evaluated against two benchmarks: the Beneish M-Score and real CSMAR regulatory outcomes (modified audit opinions and forward violation announcements).

The paper's conclusion is deliberately modest and is worth knowing before you run anything:

- A finance-only screen separates modified audit opinions far better than the Beneish M-Score does (AUC 0.787 versus 0.263 in this sample).
- MD&A text receives a substantial share of the model's SHAP weight, but it does not add reliable incremental discrimination: text-only models are weaker, and the fused-minus-finance supervised AUC differences are tiny and their intervals include zero.
- The M-Score benchmark points in the opposite direction from the audit-opinion outcome, so the external validation matters more than the proxy benchmark.

**Two routes are supported.**

| Route | What it does | Needs raw data? | Approximate time |
| --- | --- | --- | --- |
| Fast check | Rebuilds the model scores, evaluation tables, figures and workbooks from included derived tables | No | 10–20 minutes including installation |
| Full rebuild | Rebuilds features from CSMAR exports and CNINFO PDFs, then reruns everything | Yes | Hours to a day, mostly downloading records |

The fast check is the recommended first step even if you plan to do the full rebuild. It proves that your Python environment works and shows you what a correct result looks like.

### 2. What is inside the repository or package

| Path | Contents |
| --- | --- |
| `START_HERE.txt` | A one-page orientation |
| `docs/reproduction_tutorial_en_zh.md` | This guide (English first, then Chinese) |
| `src/` | Python package: ingestion, features, models, evaluation and reporting |
| `scripts/` | Stage-by-stage entry points and report builders |
| `tests/` | Pytest suite; see `tests/reports/` for the latest run |
| `data/processed/` | Analysis-ready derived tables: sample frame, feature table, event labels, download audit and QC |
| `data/external/` | The financial sentiment and uncertainty dictionaries, jieba user dictionary, BSE code mapping |
| `data/archive_v0.1/` | Archived first-version dictionaries and text features used by the lexicon comparison |
| `data/raw/` | Placement notes only — no licensed raw data |
| `outputs/tables/`, `outputs/figures/`, `outputs/reports/` | Reference result tables, figures, reports and audit bundle |
| `outputs/manuscript/` | Final English v0.8 manuscript and Chinese manuscript, plus the manuscript sources |
| `docs/` | Feature dictionary, data-download guides, interpretation reports and project history |
| `requirements.txt`, `environment.txt` | Pinned dependencies and the build-environment snapshot |
| `MANIFEST.txt`, `SHA256SUMS.txt` | Package inventory and per-file SHA-256 checksums |
| `scripts/verify_package.py` | Recomputes every checksum for you |

**Do not edit the reference CSVs by hand.** The scripts read and overwrite files under `outputs/`. If you want to keep a comparison copy, duplicate the whole folder before rerunning (for example, copy it to `outputs_before_rerun/`).

### 3. Data: what is included and where the rest comes from

#### 3.1 Included analysis-ready tables

These files are produced from the raw sources and are included so an external reviewer can rerun the modelling and evaluation without the licensed raw files:

| File | Rows | What it contains |
| --- | --- | --- |
| `data/processed/manufacturing_sample_frame.csv` | 17,600 | Manufacturing firm-years, 3,893 firms, 2021–2025 |
| `data/processed/feature_table.csv` | 17,600 | Six financial features, M-Score, three text features and quality flags; 16,408 rows are complete for the model |
| `data/processed/event_table.csv` | 16,408 | Audit-opinion labels, t+1 violation labels, audit dates and opinion classes |
| `data/processed/event_table.json` | — | Coverage and per-year event-count diagnostics |
| `data/processed/download_checklist.csv` | 3,893 | One row per firm, with year flags for the download worker |
| `data/processed/download_audit.csv` | — | Download status by firm-year |
| `data/processed/qc_summary.csv`, `qc_issues.csv` | — | Text-quality and download QC |
| `data/external/dictionaries/` | — | v0.2 sentiment, uncertainty and jieba dictionaries |
| `data/archive_v0.1/` | — | Old dictionaries and features for the lexicon-density comparison |

**No raw annual-report PDFs, raw CSMAR workbooks or full MD&A texts are included.** The derived tables are compact and let you reproduce the quantitative results, but they still originate from licensed sources; keep them inside the course and do not redistribute them outside it.

#### 3.2 Raw files required for a full rebuild

| File | Put it here | Period to export | What it is |
| --- | --- | --- | --- |
| `STK_LISTEDCOINFOANL.xlsx` | `data/raw/csmar/` | Annual records, 2021–2025 | Listed-company basic information (code, short name, industry) |
| `FS_Combas.xlsx` | `data/raw/csmar/` | 2020-12-31 to 2025-12-31 | Balance sheet, consolidated, annual |
| `FS_Comins.xlsx` | `data/raw/csmar/` | 2020-12-31 to 2025-12-31 | Income statement, consolidated, annual |
| `FS_Comscfd.xlsx` | `data/raw/csmar/` | 2020-12-31 to 2025-12-31 | Cash-flow statement (direct method), consolidated, annual |
| `FIN_Audit.xlsx` | `data/raw/csmar_events/` | Accounting periods 2021-12-31 to 2025-12-31 | Financial-report audit opinions |
| `STK_Violation_Main.xlsx` | `data/raw/csmar_events/` | Announcement dates 2022-01-01 to 2026-10-20 | Violation announcements |
| `{code}_{year}_annual_report.pdf` | `data/raw/cninfo/<year>/` | FY2021 to FY2025 | Annual reports downloaded from CNINFO |

**Use exactly these file names.** Some older notes under `docs/` use different event-file names; the current code reads only `FIN_Audit.xlsx` and `STK_Violation_Main.xlsx`. The `data/raw/` README files in this package repeat the same table.

The incomplete summary: in the build environment the raw folder held 24,189 PDFs and about 90 GB of data. You do not need to reproduce that disk footprint just to check the results; you do need it for the full rebuild. Reserve at least 120 GB of free disk for the full path.

#### 3.3 Getting the CSMAR files

1. Connect to your university network or VPN. Open **https://data.csmar.com** and log in with your institution's access (IP login, library link, or SSO). Confirm that your university name appears at the top-right.
2. Use the Data Centre search box rather than memorising the menu path. Search the table name or code, for example `STK_LISTEDCOINFOANL`, `FS_Combas`, `FS_Comins`, `FS_Comscfd`, `审计意见`, or `违规处理`.
3. Choose the annual, consolidated (where applicable), CNY export. Set the period from the table above. For financial statements, do **not** filter by industry at download time: the code filters manufacturing (`IndustryCodeD` starting with `C`) locally.
4. Export as `.xlsx` and keep the standard CSMAR header rows (the row of English field codes, the Chinese label row, and the unit row). Do not open and re-save the file in Excel, which can silently strip leading zeros from stock codes.
5. Save the files under the exact names in Section 3.2. Keep any `[DES][xlsx].txt` data-dictionary files next to them for your records.

The parser matches fields by both Chinese/English names and CSMAR item codes, so you do not have to compute ratios yourself. The important fields are:

| Statement | Field | CSMAR item code |
| --- | --- | --- |
| `FS_Combas` | Total assets | `A001000000` |
| `FS_Combas` | Total liabilities | `A002000000` |
| `FS_Combas` | Total current assets | `A001100000` |
| `FS_Combas` | Total current liabilities | `A002100000` |
| `FS_Combas` | Net accounts receivable | `A001111000` |
| `FS_Combas` | Net fixed assets | `A001212000` |
| `FS_Comins` | Operating revenue | `B001101000` |
| `FS_Comins` | Operating cost | `B001201000` |
| `FS_Comins` | Selling expenses | `B001209000` |
| `FS_Comins` | Administrative expenses | `B001210000` |
| `FS_Comins` | Net profit | `B002000000` |
| `FS_Comscfd` | Net cash flow from operating activities | `C001000000` |

Two practical points:

- The direct-method cash-flow export used here has no usable depreciation line. The code therefore holds the Beneish DEPI component at its neutral value of 1.0. You do not need to hunt for a depreciation field.
- `STK_LISTEDCOINFOANL.xlsx` must use the English field version containing `Symbol`, `ShortName_en`, `EndDate`, `IndustryCodeD` and `IndustryNameD_EN`.

For the event tables, `FIN_Audit.xlsx` should contain at least `Stkcd`, `Accper`, `Audittyp`, `Annodt`, `Auditor` and `Dcost`; `STK_Violation_Main.xlsx` should contain `Symbol`, `DeclareDate`, `ViolationType`, `ViolationTypeID`, `ViolationID`, `ViolationYear`, `PunishmentType` and `Promulgator`. Keeping the supplier's original columns is safer than selecting a minimal set.

The violation download window matters. The code's published snapshot date is **20 October 2026** (`VIOLATION_SNAPSHOT` in `src/config.py`). The t+1 label compares announcements in year t+1 with the annual-report disclosure date; the strict version additionally keeps only announcements after the report date. Only 2021–2023 have a fully settled forward window in this snapshot, and the paper uses those years for the violation tests. If you download a later CSMAR snapshot, 2024–2025 counts may change; 2021–2023 should remain stable.

#### 3.4 Getting the annual-report PDFs from CNINFO

CNINFO (巨潮资讯网, **https://www.cninfo.com.cn**) is the CSRC-designated disclosure site and is free to browse. The automated route needs the checklist produced from `STK_LISTEDCOINFOANL.xlsx`:

```powershell
python scripts\run_01_sample.py
python scripts\run_02_download_annual_reports.py --year 2021
python scripts\run_02_download_annual_reports.py --year 2022
python scripts\run_02_download_annual_reports.py --year 2023
python scripts\run_02_download_annual_reports.py --year 2024
python scripts\run_02_download_annual_reports.py --year 2025
python scripts\run_04_audit_downloads.py
```

The script uses CNINFO's public search endpoint with a 0.5-second pause by default. It skips PDFs already on disk, so you can stop and rerun it. Use `--start` and `--end` to split a year into slices, or `--codes` to retry specific codes. In the build environment, 24,189 PDFs were collected; expect hours of downloading and about 90 GB of storage. Do not remove the default delay or run many parallel sessions unnecessarily.

If you prefer manual downloads:

1. Search the stock code in CNINFO's announcement search.
2. Choose "Periodic Reports" → "Annual Report" (not the summary and not the English version).
3. Use the publication window for the target year: FY2021 → 2022-01-01 to 2022-06-30; FY2022 → 2023-01-01 to 2023-06-30; FY2023 → 2024-01-01 to 2024-06-30; FY2024 → 2025-01-01 to 2025-06-30; FY2025 → 2026-01-01 to 2026-06-30.
4. Save the latest version as `data/raw/cninfo/{year}/{code}_{year}_annual_report.pdf`, for example `data/raw/cninfo/2021/000001_2021_annual_report.pdf`.
5. Run `run_04_audit_downloads.py` to audit missing, tiny or wrong-year files.

The text extractor uses the PDF's text layer and locates the MD&A section by its heading. Scanned PDFs without a text layer are flagged (`no_mda`, `pdf_error` or `suspicious`), not silently treated as clean data. There is no OCR stage, so a few firms will remain without text features; the paper reports those coverage limits.

#### 3.5 Dictionaries and archived inputs

The v0.2 dictionaries are included under `data/external/dictionaries/`. The positive/negative word lists come from the formal-text version of the Yao et al. (2021) financial sentiment dictionary, and the uncertainty list is an expanded list inspired by Loughran–McDonald (2011) and Chinese tone studies. The jieba user dictionary ensures financial multi-character terms stay intact. The old v0.1 bootstrap dictionaries are under `data/archive_v0.1/dictionaries/`; they are needed only for the lexicon-density comparison.

The dictionary files are already in the right place. You do not need to install them or edit them for a normal rebuild.

### 4. Conditions for running

| Item | Requirement |
| --- | --- |
| Operating system | Windows 11 x64 tested; Windows 10 should work; macOS/Linux were not tested |
| Python | 3.12.14 tested; 3.11+ may work but is not guaranteed by this release |
| Dependencies | Install with `requirements.txt`; versions are pinned |
| CPU | Any modern x64 CPU; no GPU |
| RAM | 8 GB minimum for the fast check; 16 GB recommended for the full rebuild |
| Free disk | About 2 GB for the fast check; at least 120 GB for raw data and intermediates |
| Internet | Needed for installing packages and downloading raw data; the fast check is offline once installed |
| CSMAR access | Needed only for the full rebuild (university subscription) |
| CNINFO access | Needed only for the full rebuild (free) |
| Additional software | PowerShell, a ZIP extractor; Excel and Word are optional for viewing/exporting |

The environment used for this release was Windows 11 with Python 3.12.14, pandas 3.0.1, numpy 2.3.5, scikit-learn 1.9.1, SHAP 0.54.1, matplotlib 3.11.2, jieba 0.42.1 and pypdf 6.21.4. The autoencoder is scikit-learn's `MLPRegressor`; you do **not** need PyTorch or a GPU.

Typical timings on the build machine: the full test suite takes under a minute; the fast check takes a few minutes; annual-report download dominates the full rebuild (hours, depending on network and CNINFO); MD&A extraction takes several hours for all five years; the modelling and report stages are minutes.

### 5. Fast check: verify the results without raw data

This route uses `data/processed/feature_table.csv` and `event_table.csv` already in the package. It reproduces the quantitative results but not the extraction of features from raw PDFs.

**Step 1. Install Python 3.12.** Download it from https://www.python.org/downloads/ and tick "Add python.exe to PATH" during installation. Verify in PowerShell:

```powershell
py -3.12 --version
```

**Step 2. Get a working copy.** Clone this repository, or unpack a code package ZIP if you were given one. Use a short path such as `C:\Group12A2`. Avoid a deep folder with mixed Chinese and English path names; the code can handle spaces, but short paths make errors easier to read.

**Step 3. Open PowerShell in the extracted folder.** In File Explorer, open the folder, right-click an empty area and choose "Open in Terminal", or run:

```powershell
cd C:\Group12A2
```

**Step 4. Create an isolated environment and install dependencies.**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell refuses to run `Activate.ps1`, either run this once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

or skip activation and call the environment's interpreter directly.

**Step 5. Verify package files (only for a ZIP or package built from the repository).** This checks every file against `SHA256SUMS.txt`:

```powershell
python scripts\verify_package.py
```

You should see `[verify] OK`. If you extracted only part of the ZIP, this will report missing files.

Run this **before** your first rerun. The scripts intentionally rewrite some files under `outputs/`, so their checksums will change; unzip a fresh copy if you want to check the original package again.

**Step 6. Run the tests.**

```powershell
python -m pytest -q
```

You should see no failures. Tests that need licensed data, an optional annual-report PDF or an archived historical manuscript are skipped when those files are absent; check the latest report under `tests/reports/`.

**Step 7. Rebuild the key results.** Run these commands from the package root, one at a time:

```powershell
python scripts\run_07_experiment.py
python scripts\run_07b_event_models.py --boot 400
python scripts\run_11_descriptives.py
python scripts\run_12_narrate_results.py
python scripts\run_18_export_audit_bundle.py
python scripts\build_report_figures.py
python scripts\build_results_excel.py
python scripts\build_results_excel.py --lang en
```

- `run_07_experiment.py` fits the Isolation Forest and autoencoder models, computes SHAP and writes the main tables and six figures.
- `run_07b_event_models.py` evaluates the scores against real audit-opinion and violation labels with grouped cross-validation and bootstrap intervals. The default is 400 bootstrap resamples, matching the reported tables.
- `run_11_descriptives.py` and `run_12_narrate_results.py` write the descriptive summary and the English results narrative.
- `run_18_export_audit_bundle.py` writes the compact licence-safe audit bundle.
- `build_report_figures.py` draws the nine manuscript figures; `build_results_excel.py` writes both results workbooks.

**Step 8. Inspect the outputs.**

| Open this | Why |
| --- | --- |
| `outputs/reports/results_narrative.md` | Plain-English summary of the regenerated tables |
| `outputs/reports/descriptives_summary.md` | Coverage, sample counts and missingness |
| `outputs/tables/model_metrics.csv` | Spearman correlations against the M-Score |
| `outputs/tables/event_ranking_metrics.csv` | AUC and top-queue metrics against real outcomes |
| `outputs/tables/event_supervised_metrics.csv` | Grouped 5-fold AUC and ΔAUC |
| `outputs/Group12A2_Results_Summary_EN.xlsx` | The same numbers in a six-sheet workbook with charts |
| `outputs/figures/manuscript/` | Figures ready for the paper |

Expected headline values are in Section 7. Some figures include the generation time; that timestamp changes and is not a reproducibility failure. All numerical tables should match the reference copies.

### 6. Full rebuild from the raw data

Use this route if you have the CSMAR exports and want to rebuild features from the annual-report PDFs. Put the files from Section 3 in place first. Work from the package root and keep the order.

**Stage 0. Check the environment and raw-file presence.**

```powershell
python scripts\run_00_env_check.py
```

This prints which expected inputs are present. Missing items are normal until you download them.

**Stage 1. Build the manufacturing sample frame.**

```powershell
python scripts\run_01_sample.py
```

Expected: 17,600 firm-years and 3,893 manufacturing firms, with five year flags in `download_checklist.csv`.

**Stage 2. Build the financial intermediate table.**

```powershell
python scripts\run_03_build_finance_intermediate.py
```

This reads the three CSMAR statements, keeps 31 December annual consolidated rows, merges on symbol and fiscal year, and writes `data/interim/finance_intermediate.csv`.

**Stage 3. Download and audit the annual reports.**

```powershell
python scripts\run_02_download_annual_reports.py --year 2021
python scripts\run_02_download_annual_reports.py --year 2022
python scripts\run_02_download_annual_reports.py --year 2023
python scripts\run_02_download_annual_reports.py --year 2024
python scripts\run_02_download_annual_reports.py --year 2025
python scripts\run_04_audit_downloads.py
```

This is the long stage. You can split a year with `--start` and `--end`; rerunning skips PDFs already downloaded. Do not delete `download_audit.csv`; it records missing files.

**Stage 4. Extract MD&A text features.**

```powershell
python scripts\run_05b_recompute_text_features.py --workers 8
python scripts\run_05c_lexicon_density.py --year 2021 --docs 200
```

`run_05b` reads all annual reports for the configured years and writes `data/interim/text_features_{year}.csv` plus `mda_text_{year}.jsonl`. It checkpoints periodically. With 24,189 PDFs this can take hours and needs additional disk space. `run_05c` is the optional lexicon-density control used in the "two specifications" comparison. Use a smaller `--workers` value if your machine runs out of memory.

**Stage 5. Build the final feature table.**

```powershell
python scripts\run_06_build_feature_table.py
```

Expected: 17,600 rows; 16,408 complete records for the nine features and the M-Score. Text quality counts are reported in the console.

**Stage 6. Fit models and score.**

```powershell
python scripts\run_07_experiment.py
```

Expected valid sample: 16,408 firm-years, 3,773 firms.

**Stage 7. Build event labels and evaluate against real outcomes.**

```powershell
python scripts\run_03b_build_event_table.py
python scripts\run_07b_event_models.py --boot 400
python scripts\run_07c_strict_timing.py --boot 400
```

`run_03b` expects `FIN_Audit.xlsx` and `STK_Violation_Main.xlsx` in `data/raw/csmar_events/`. `run_07b` uses all available years for audit opinions and the settled 2021–2023 window for t+1 violations. `run_07c` rebuilds the stricter disclosure-date-gated labels from the raw event tables.

**Stage 8. QC, reports and independent audit.**

```powershell
python scripts\run_08_qc_report.py
python scripts\run_11_descriptives.py
python scripts\run_12_narrate_results.py
python scripts\run_18_export_audit_bundle.py
python scripts\run_17_audit_results.py
```

`run_17_audit_results.py` independently recomputes the headline numbers from the raw CSMAR exports and saved score table without reusing the pipeline's metric helpers. It writes `outputs/reports/audit_2026-11-26.md`; the expected result is 108 checks, 100 passes, 8 notes and 0 inconsistencies. `run_08_qc_report.py` needs the text-feature CSVs from Stage 4.

**Stage 9. Figures and workbooks.**

```powershell
python scripts\build_report_figures.py
python scripts\build_results_excel.py
python scripts\build_results_excel.py --lang en
```

**Stage 10. Run the tests again.**

```powershell
python -m pytest -q
```

The convenience script `run_99_full_pipeline.py` runs a subset of the core stages. It does **not** download annual reports, build event labels or run the event-model stages. For a complete rebuild, use the explicit sequence above.

**What about Word and PDF rebuilding?** The final manuscripts and their sources are included, together with the build scripts. Exact page layout depends on Microsoft Word and the historical source chain; it is not needed to reproduce the numerical results. This guide keeps the beginner path to the analysis pipeline, which is fully scripted.

### 7. What you should see

The same numbers should appear in the quick and full routes, up to harmless timestamp differences and display rounding. Exact values are in `outputs/tables/`.

| Check | Expected value |
| --- | --- |
| Analysis sample | 16,408 firm-years, 3,773 firms, 2021–2025 |
| Sample frame before completeness filtering | 17,600 firm-years, 3,893 firms |
| Modified audit opinions (narrow) | 322 firm-years, 1.96% |
| Modified audit opinions (wide) | 593 firm-years, 3.61% |
| Spearman ρ vs M-Score: finance-only IF | −0.033 |
| Spearman ρ vs M-Score: text-only IF | −0.021 |
| Spearman ρ vs M-Score: fused IF | −0.019 |
| Spearman ρ vs M-Score: fused autoencoder | −0.026 |
| AUC for modified audit opinions: finance-only IF | 0.787 [0.762, 0.809] |
| AUC for modified audit opinions: text-only IF | 0.524 |
| AUC for modified audit opinions: fused IF | 0.759 |
| AUC for modified audit opinions: fused autoencoder | 0.696 |
| AUC for modified audit opinions: Beneish M-Score | 0.263 |
| Top-10% enrichment (calibrated): finance-only IF | 2.54× |
| Top-10% enrichment (calibrated): text-only IF | 0.92× |
| Top-10% enrichment (calibrated): fused IF | 2.23× |
| Top-10% enrichment (calibrated): fused autoencoder | 2.01× |
| SHAP group share: finance / text | 65.7% / 34.3% |
| Supervised ΔAUC fused-minus-finance (narrow opinions) | logit −0.0005; HGB +0.0038; both intervals include 0 |

The t+1 violation tests use 9,239 firm-years (2021–2023, the settled window): 1,965 any-violation events and 1,337 disclosure-violation events. The violation AUCs are much weaker than the audit-opinion AUCs; do not confuse the two outcomes.

### 8. Troubleshooting

| Symptom | Likely cause and fix |
| --- | --- |
| `python` is not recognised | Python is not on PATH. Reinstall and tick "Add python.exe to PATH", or use `py -3.12` |
| `Activate.ps1` cannot be loaded | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or use `.\.venv\Scripts\python.exe` directly |
| `ModuleNotFoundError` | You are outside the virtual environment. Activate it, or invoke `.\.venv\Scripts\python.exe` |
| A script exits with code `2` | A prerequisite file is missing. Read the printed message and finish the preceding stage |
| `run_07` cannot find the feature table | Run the fast check from the package root that contains `data/processed/feature_table.csv` |
| `run_03` says an `FS_*.xlsx` is missing | Download the three CSMAR statements and use the exact file names from Section 3.2 |
| `run_03b` says the score file is missing | Run `run_07_experiment.py` first |
| Memory error during the full rebuild | Close other programs; use 16 GB RAM; reduce `--workers`; run years one at a time |
| CNINFO download stops | Rerun the same command; completed PDFs are skipped. Use `--start`/`--end` or `--codes` |
| A few annual reports are missing | The audit records them. Do not fabricate PDFs; report coverage as missing |
| Tests are skipped | Optional tests for a real PDF or manuscript version are absent. Skips are not failures |
| Excel/Word file is locked | Close the file before regenerating; then rerun the script |
| Presentation, speech or old package exports are absent | They are intentionally outside the public repository; contact the author if you need an earlier record |
| Numbers differ in the last decimal | Display rounding or an updated raw-data snapshot; compare the CSVs and check which data vintage you used |

Do not edit `data/processed/*.csv` to make a check pass. If a number differs, identify which stage changed and rerun from there.

### 9. Limits, data use and citation

This is a **screening** tool, not a finding of wrongdoing. A high anomaly score only moves a firm-year up a human-review queue.

- **Licensed sources.** CSMAR exports and CNINFO annual-report PDFs are not redistributed. The derived tables in this package are for course review and should not be posted publicly. Check your university's CSMAR licence before sharing anything derived from the raw exports.
- **Data vintages matter.** The build uses the CSMAR files downloaded up to 20 October 2026 and CNINFO reports available at that time. Later vendor revisions or newly published reports can change counts. The published tables and this package should be treated as one snapshot.
- **Forward labels.** Modified audit opinions are contemporaneous with the annual report and are an identification target, not a prediction target. The t+1 violation labels are forward-looking, but only 2021–2023 have a settled window; 2024–2025 violation labels are right-censored. The strict variant further gates on the annual-report disclosure date.
- **Text coverage.** The text features depend on a usable PDF text layer and a locatable MD&A heading. Scanned or structurally unusual reports are marked missing or suspicious. There is no OCR.
- **Model uncertainty.** Bootstrap intervals and grouped cross-validation are reported. Differences between models are often small; do not turn a point estimate into a strong claim.
- **Reproducibility boundary.** The numerical pipeline is seeded and deterministic on the included tables. Word/PDF layout depends on Office versions and is not the primary reproducibility target.

Suggested citations for the external data and dictionaries: CSMAR (Guotai An) financial-statement and regulatory-event databases; CNINFO annual reports; Yao et al. (2021) financial sentiment dictionary; Loughran and McDonald (2011); Zeng et al. (2018) for uncertainty/tone terms. The manuscript's reference list has the full entries.

### 10. One-page command sheet

**Fast check (from the package root, after activation):**

```powershell
python scripts\verify_package.py
python -m pytest -q
python scripts\run_07_experiment.py
python scripts\run_07b_event_models.py --boot 400
python scripts\run_11_descriptives.py
python scripts\run_12_narrate_results.py
python scripts\run_18_export_audit_bundle.py
python scripts\build_report_figures.py
python scripts\build_results_excel.py
python scripts\build_results_excel.py --lang en
```

**Full rebuild (after placing the raw files):**

```powershell
python scripts\run_01_sample.py
python scripts\run_03_build_finance_intermediate.py
python scripts\run_02_download_annual_reports.py --year 2021
python scripts\run_02_download_annual_reports.py --year 2022
python scripts\run_02_download_annual_reports.py --year 2023
python scripts\run_02_download_annual_reports.py --year 2024
python scripts\run_02_download_annual_reports.py --year 2025
python scripts\run_04_audit_downloads.py
python scripts\run_05b_recompute_text_features.py --workers 8
python scripts\run_05c_lexicon_density.py --year 2021 --docs 200
python scripts\run_06_build_feature_table.py
python scripts\run_07_experiment.py
python scripts\run_03b_build_event_table.py
python scripts\run_07b_event_models.py --boot 400
python scripts\run_07c_strict_timing.py --boot 400
python scripts\run_08_qc_report.py
python scripts\run_11_descriptives.py
python scripts\run_12_narrate_results.py
python scripts\run_18_export_audit_bundle.py
python scripts\run_17_audit_results.py
python scripts\build_report_figures.py
python scripts\build_results_excel.py
python scripts\build_results_excel.py --lang en
```

If this tutorial and an older document disagree about years, file names or commands, follow this tutorial and the code. The older documents in `docs/` are retained for historical detail.

<!-- pagebreak -->

## Part II — 中文

> **公开仓库说明（2026-12-17）：** 本教程原为随代码包分发的操作说明。公开仓库不包含旧代码包压缩件、受许可的 `data/`（含派生表）和教程 Word/PDF 导出物；文中「包」指公开仓库的本地工作副本或由此生成的代码包。如需含派生表的完整历史代码包，请联系作者。

### 1. 这份复现文档是什么

这是 Group 12A2《Introduction to FinTech》课程论文的可复现研究包。研究以中国 A 股制造业上市公司 2021–2025 年为样本（2020 年为基期），把 6 个财务特征与 3 个年报「管理层讨论与分析」（MD&A）文本特征结合，用隔离森林（仅财务、仅文本、融合）和融合自编码器给公司-年度排序，再用 SHAP 解释排序。评估使用两类基准：Beneish M-Score 代理基准，以及 CSMAR 的真实监管结果（非标审计意见与前瞻性违规公告）。

开始之前，先记住论文的核心结论，避免把结果想得比实际更强：

- 仅用财务特征的筛查，对非标审计意见的区分能力远好于 Beneish M-Score（本样本 AUC 为 0.787，对 0.263）。
- MD&A 文本在模型里分到了可观的 SHAP 权重，但没有带来可靠的新增区分能力：只用文本的模型更弱，融合相对仅财务的监督式 AUC 增量很小，区间都包含 0。
- Beneish M-Score 基准与审计意见结果的方向相反，所以论文更看重外部真实结果的检验，而不是代理基准。

**文档支持两条路线。**

| 路线 | 做什么 | 要不要原始数据 | 大致时间 |
| --- | --- | --- | --- |
| 快速检查 | 用包内派生表重算异常分、评估表、图和工作簿 | 不需要 | 含安装约 10–20 分钟 |
| 完整复现 | 从 CSMAR 三表/事件表和巨潮年报 PDF 重建特征，再全部重跑 | 需要 | 数小时到一天，主要耗在下载 |

即使你打算走完整路线，也请先做快速检查：它能确认 Python 环境正常，并让你知道正确结果长什么样。

### 2. 仓库或压缩包里有什么

| 路径 | 内容 |
| --- | --- |
| `START_HERE.txt` | 一页纸的入口提示 |
| `docs/reproduction_tutorial_en_zh.md` | 本教程（先英文、后中文） |
| `src/` | Python 源码包：数据接入、特征、模型、评估、报告 |
| `scripts/` | 分阶段入口与报告生成脚本 |
| `tests/` | pytest 测试；最近一次运行见 `tests/reports/` |
| `data/processed/` | 可直接建模的派生表：样本框、特征表、事件标签、下载审计、QC |
| `data/external/` | 金融情感词典、不确定性词典、jieba 用户词典、北交所代码对照 |
| `data/archive_v0.1/` | 第一版词典与文本特征归档，用于词典密度对照 |
| `data/raw/` | 仅放置说明，不含受限原始数据 |
| `outputs/tables/`、`outputs/figures/`、`outputs/reports/` | 参考结果表、图、报告与审计包 |
| `outputs/manuscript/` | 英文 v0.8 定稿、中文稿及其源文件 |
| `docs/` | 特征字典、数据下载指引、通俗解读、项目历史 |
| `requirements.txt`、`environment.txt` | 锁定依赖与构建环境快照 |
| `MANIFEST.txt`、`SHA256SUMS.txt` | 文件清单与逐文件 SHA-256 |
| `scripts/verify_package.py` | 一键核对全部校验值 |

**不要手工修改参考 CSV。** 脚本会读取并覆盖 `outputs/` 下的文件。如果想保留一份对照，请先复制整个文件夹（例如复制为 `outputs_before_rerun/`）。

### 3. 数据在哪里

#### 3.1 包里已经带的派生表

这些表是给外部评审在不持有受限原始文件时复算建模与评估用的：

| 文件 | 行数 | 内容 |
| --- | --- | --- |
| `data/processed/manufacturing_sample_frame.csv` | 17,600 | 2021–2025 年制造业公司-年度，共 3,893 家公司 |
| `data/processed/feature_table.csv` | 17,600 | 6 个财务特征、M-Score、3 个文本特征与质量标记；其中 16,408 行九特征与 M-Score 齐全 |
| `data/processed/event_table.csv` | 16,408 | 非标审计意见、t+1 违规标签、报告日期与意见类型 |
| `data/processed/event_table.json` | — | 覆盖率与逐年事件数诊断 |
| `data/processed/download_checklist.csv` | 3,893 | 每家公司一行，带各年度下载标记 |
| `data/processed/download_audit.csv` | — | 各公司-年度的下载状态 |
| `data/processed/qc_summary.csv`、`qc_issues.csv` | — | 文本质量与下载 QC |
| `data/external/dictionaries/` | — | v0.2 情感、不确定性、jieba 自定义词典 |
| `data/archive_v0.1/` | — | 旧词典与旧特征，供词典密度对照使用 |

**包内没有原始年报 PDF、CSMAR 原始工作簿或完整 MD&A 文本。** 派生表体积小、可以支撑定量结果复核，但它们仍源自受限数据；请只在课程内部使用，不要对外二次分发。

#### 3.2 完整复现需要的原始文件

| 文件 | 放到哪里 | 导出区间 | 内容 |
| --- | --- | --- | --- |
| `STK_LISTEDCOINFOANL.xlsx` | `data/raw/csmar/` | 2021–2025 年报记录 | 上市公司基本信息（代码、简称、行业） |
| `FS_Combas.xlsx` | `data/raw/csmar/` | 2020-12-31 至 2025-12-31 | 资产负债表，合并报表、年报 |
| `FS_Comins.xlsx` | `data/raw/csmar/` | 2020-12-31 至 2025-12-31 | 利润表，合并报表、年报 |
| `FS_Comscfd.xlsx` | `data/raw/csmar/` | 2020-12-31 至 2025-12-31 | 现金流量表（直接法），合并报表、年报 |
| `FIN_Audit.xlsx` | `data/raw/csmar_events/` | 会计期间 2021-12-31 至 2025-12-31 | 财务报告审计意见 |
| `STK_Violation_Main.xlsx` | `data/raw/csmar_events/` | 公告日 2022-01-01 至 2026-10-20 | 违规处理公告 |
| `{代码}_{年份}_annual_report.pdf` | `data/raw/cninfo/<年份>/` | 2021 至 2025 财年 | 巨潮年报 PDF |

**文件名必须与上表完全一致。** `docs/` 里一些旧说明使用了不同的事件表名；当前代码只读取 `FIN_Audit.xlsx` 和 `STK_Violation_Main.xlsx`。包内 `data/raw/` 的三个 README 也重复了同样的要求。

构建环境里的原始数据约 90 GB，包含 24,189 份年报 PDF。只做快速检查不需要这些磁盘空间；从原始数据完整重建则建议至少预留 120 GB 可用空间。

#### 3.3 怎么从 CSMAR 下载

1. 连接校园网或学校 VPN，打开 **https://data.csmar.com**，按学校提供的方式登录（IP 登录、图书馆链接或 SSO）。右上角出现学校名称即成功。
2. 用数据中心顶部搜索框查表，比逐层点菜单更可靠。可以搜表代码或中文名，例如 `STK_LISTEDCOINFOANL`、`FS_Combas`、`FS_Comins`、`FS_Comscfd`、`审计意见`、`违规处理`。
3. 选择年报、合并报表（如适用）、人民币口径，按上表设置日期区间。财务三表**不要在下载端按行业筛选**：代码会在本地用 `IndustryCodeD` 是否以 `C` 开头筛制造业。
4. 导出 `.xlsx`，保留 CSMAR 的标准表头结构（英文代码行、中文标签行、单位行）。不要用 Excel 打开后再另存，以免证券代码前导零丢失。
5. 按 3.2 节的精确文件名保存；同时保留每张表的 `[DES][xlsx].txt` 数据说明，方便日后核对。

解析器同时支持中英文字段名与 CSMAR 项目代码，不需要你手工计算比率。主要字段如下：

| 报表 | 字段 | CSMAR 代码 |
| --- | --- | --- |
| `FS_Combas` | 资产总计 | `A001000000` |
| `FS_Combas` | 负债合计 | `A002000000` |
| `FS_Combas` | 流动资产合计 | `A001100000` |
| `FS_Combas` | 流动负债合计 | `A002100000` |
| `FS_Combas` | 应收账款净额 | `A001111000` |
| `FS_Combas` | 固定资产净额 | `A001212000` |
| `FS_Comins` | 营业收入 | `B001101000` |
| `FS_Comins` | 营业成本 | `B001201000` |
| `FS_Comins` | 销售费用 | `B001209000` |
| `FS_Comins` | 管理费用 | `B001210000` |
| `FS_Comins` | 净利润 | `B002000000` |
| `FS_Comscfd` | 经营活动产生的现金流量净额 | `C001000000` |

两个容易踩的点：

- 本项目使用的直接法现金流量表没有可用的折旧行，所以代码把 Beneish 的 DEPI 分量固定在中性值 1.0，不需要再找折旧字段。
- `STK_LISTEDCOINFOANL.xlsx` 需要英文版字段，至少包含 `Symbol`、`ShortName_en`、`EndDate`、`IndustryCodeD`、`IndustryNameD_EN`。

事件表方面：`FIN_Audit.xlsx` 至少包含 `Stkcd`、`Accper`、`Audittyp`、`Annodt`、`Auditor`、`Dcost`；`STK_Violation_Main.xlsx` 至少包含 `Symbol`、`DeclareDate`、`ViolationType`、`ViolationTypeID`、`ViolationID`、`ViolationYear`、`PunishmentType`、`Promulgator`。保留数据商原始列比只勾最少列更安全。

违规表的下载窗口很关键。代码的发布快照日是 **2026 年 10 月 20 日**（`src/config.py` 的 `VIOLATION_SNAPSHOT`）。t+1 标签把 t+1 自然年的违规公告对齐到 t 年年报；严格版还要求公告日晚于年报披露日。本快照只有 2021–2023 的前瞻窗口完整，论文的违规检验只使用这三年。若之后重新下载更新的 CSMAR 快照，2024–2025 的计数可能变化，2021–2023 应保持稳定。

#### 3.4 怎么从巨潮资讯网下载年报

巨潮资讯网（**https://www.cninfo.com.cn**）是证监会指定的信息披露网站，浏览和下载免费。自动下载需要先用 `STK_LISTEDCOINFOANL.xlsx` 生成清单：

```powershell
python scripts\run_01_sample.py
python scripts\run_02_download_annual_reports.py --year 2021
python scripts\run_02_download_annual_reports.py --year 2022
python scripts\run_02_download_annual_reports.py --year 2023
python scripts\run_02_download_annual_reports.py --year 2024
python scripts\run_02_download_annual_reports.py --year 2025
python scripts\run_04_audit_downloads.py
```

脚本调用巨潮公开检索接口，默认每次请求间隔 0.5 秒。已经下载的 PDF 会自动跳过，可以随时中断后重跑；可用 `--start`、`--end` 切分某一年，或用 `--codes` 定向补下。构建环境共收集 24,189 份 PDF，下载可能需要数小时、占用约 90 GB。请不要去掉默认间隔，也不要开很多并发请求给网站施压。

如果自动下载失败，也可以手工检索：

1. 在巨潮公告查询中搜股票代码。
2. 选「定期报告」→「年度报告」，不要选摘要或英文版。
3. 按目标年度设置发布时间：2021 年报为 2022-01-01 至 2022-06-30；2022 年报为 2023-01-01 至 2023-06-30；2023 年报为 2024-01-01 至 2024-06-30；2024 年报为 2025-01-01 至 2025-06-30；2025 年报为 2026-01-01 至 2026-06-30。
4. 同一年有多版时下载最新版，保存为 `data/raw/cninfo/{年份}/{代码}_{年份}_annual_report.pdf`，例如 `data/raw/cninfo/2021/000001_2021_annual_report.pdf`。
5. 下载后运行 `run_04_audit_downloads.py`，检查缺失、过小或年份错位的文件。

文本提取依赖 PDF 的文字层，并按章节标题定位「管理层讨论与分析」。扫描件或结构异常的 PDF 会被标记为 `no_mda`、`pdf_error` 或 `suspicious`，不会静默当作正常样本。项目不做 OCR，因此会有少数公司缺少文本特征；论文已经报告这一覆盖边界。

#### 3.5 词典与归档输入

v0.2 词典已放在 `data/external/dictionaries/`。正向/负向词表来自姚加权等（2021）金融情绪词典的正式文本版；不确定性词表参考 Loughran–McDonald（2011）与中文语调研究后扩充；jieba 用户词典保证金融多字词不被切碎。v0.1 引导词典在 `data/archive_v0.1/dictionaries/`，只在词典密度对照中用到。

正常复现不需要安装或修改这些文件。

### 4. 运行条件

| 项目 | 要求 |
| --- | --- |
| 操作系统 | Windows 11 x64 已测试；Windows 10 应可用；macOS/Linux 未测试 |
| Python | 已验证 3.12.14；3.11+ 可能可用，但这版依赖没有逐一验证 |
| 依赖 | 用 `requirements.txt` 安装，版本全部锁定 |
| CPU | 普通现代 x64 CPU 即可，不需要 GPU |
| 内存 | 快速检查至少 8 GB；完整重建建议 16 GB |
| 可用磁盘 | 快速检查约 2 GB；完整重建至少 120 GB |
| 网络 | 安装依赖与下载原始数据时需要；快速检查装好后可离线 |
| CSMAR 权限 | 只有完整重建需要（学校订阅） |
| 巨潮权限 | 只有完整重建需要（免费） |
| 其他软件 | PowerShell、解压工具；Excel/Word 仅用于查看与导出，可选 |

本版本构建环境为 Windows 11、Python 3.12.14、pandas 3.0.1、numpy 2.3.5、scikit-learn 1.9.1、SHAP 0.54.1、matplotlib 3.11.2、jieba 0.42.1、pypdf 6.21.4。自编码器用的是 scikit-learn 的 `MLPRegressor`，不需要 PyTorch，也不需要 GPU。

在构建机器上的大致耗时：完整测试不到一分钟；快速检查几分钟；完整重建中下载年报最耗时（取决于网络与巨潮，可能要数小时）；五年 MD&A 提取需要数小时；建模与报告阶段都是分钟级。

### 5. 快速检查：不下载原始数据也能验证结果

这条路线使用 `data/processed/feature_table.csv` 与 `event_table.csv`，能复算定量结果，但不会从原始 PDF 重建特征。公开仓库不包含这些派生表；请从受许可的数据源按教程重建，或联系作者获取含派生表的历史代码包。

**第 1 步：安装 Python 3.12。** 从 https://www.python.org/downloads/ 下载，安装时勾选「Add python.exe to PATH」。在 PowerShell 中确认：

```powershell
py -3.12 --version
```

**第 2 步：准备本地工作副本。** 克隆本仓库；如果拿到的是代码包 ZIP，则右键解压。用短路径，例如 `C:\Group12A2`。路径中有空格一般没问题，但避免层级太深或中英文混杂，出错时更易排查。

**第 3 步：在解压目录打开 PowerShell。** 在资源管理器中打开文件夹，空白处右键选择「在终端中打开」，或执行：

```powershell
cd C:\Group12A2
```

**第 4 步：建立独立环境并安装依赖。**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

如果 PowerShell 不允许执行 `Activate.ps1`，可以先执行一次：

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

或者不激活，直接写 `.\.venv\Scripts\python.exe` 来运行命令。

**第 5 步：核对代码包完整性（仅适用于 ZIP 或由仓库生成的代码包）。**

```powershell
python scripts\verify_package.py
```

看到 `[verify] OK` 即说明按 `SHA256SUMS.txt` 逐文件核对通过。若只解压了一部分文件，这里会提示缺失。

请在第一次重跑**之前**做这个核对。脚本会有意重写 `outputs/` 下的一些文件，因此重跑后校验值会变化；如需再次核对原始包，请重新解压一份。

**第 6 步：跑测试。**

```powershell
python -m pytest -q
```

应当没有失败。需要受限数据、可选真实年报 PDF 或已归档历史稿的用例，在缺少文件时会按设计跳过；以 `tests/reports/` 中最近一次报告为准。

**第 7 步：重算关键结果。** 在包根目录依次执行：

```powershell
python scripts\run_07_experiment.py
python scripts\run_07b_event_models.py --boot 400
python scripts\run_11_descriptives.py
python scripts\run_12_narrate_results.py
python scripts\run_18_export_audit_bundle.py
python scripts\build_report_figures.py
python scripts\build_results_excel.py
python scripts\build_results_excel.py --lang en
```

- `run_07_experiment.py` 训练三种隔离森林与融合自编码器，计算 SHAP，并输出主表与六张图。
- `run_07b_event_models.py` 用真实审计意见与违规标签评估，含按公司分组交叉验证和 bootstrap 区间；默认 400 次，与发布表一致。
- `run_11_descriptives.py` 与 `run_12_narrate_results.py` 生成描述统计和英文结果叙述。
- `run_18_export_audit_bundle.py` 生成可供外部复算的紧凑审计包。
- `build_report_figures.py` 重绘九张论文图；`build_results_excel.py` 生成中英文两本结果工作簿。

**第 8 步：查看结果。**

| 打开 | 用途 |
| --- | --- |
| `outputs/reports/results_narrative.md` | 重算后的英文结果摘要 |
| `outputs/reports/descriptives_summary.md` | 覆盖、样本量与缺失 |
| `outputs/tables/model_metrics.csv` | 对 M-Score 的 Spearman 秩相关 |
| `outputs/tables/event_ranking_metrics.csv` | 对真实结果的 AUC 与队列指标 |
| `outputs/tables/event_supervised_metrics.csv` | 分组 5 折 AUC 与 ΔAUC |
| `outputs/Group12A2_Results_Summary_EN.xlsx` | 同样数字的六表工作簿和图表 |
| `outputs/figures/manuscript/` | 论文用图 |

关键数字见第 7 节。图件里可能带生成时间，时间变化不算复现失败；所有数值表应与参考副本一致。

### 6. 从原始数据完整复现

如果你有 CSMAR 导出并希望从年报 PDF 重建特征，走这条路线。先按第 3 节放好所有文件。所有命令在包根目录执行，并保持顺序。

**阶段 0：检查环境和原始文件。**

```powershell
python scripts\run_00_env_check.py
```

脚本会打印哪些输入已就绪。还没下载的文件显示缺失是正常的。

**阶段 1：重建制造业样本框。**

```powershell
python scripts\run_01_sample.py
```

预期得到 17,600 个公司-年度、3,893 家制造业公司，`download_checklist.csv` 中带五个年度标记。

**阶段 2：生成财务中间表。**

```powershell
python scripts\run_03_build_finance_intermediate.py
```

脚本读取 CSMAR 三表，只保留 12 月 31 日的合并年报行，按证券代码与财年合并，输出 `data/interim/finance_intermediate.csv`。

**阶段 3：下载与审计年报。**

```powershell
python scripts\run_02_download_annual_reports.py --year 2021
python scripts\run_02_download_annual_reports.py --year 2022
python scripts\run_02_download_annual_reports.py --year 2023
python scripts\run_02_download_annual_reports.py --year 2024
python scripts\run_02_download_annual_reports.py --year 2025
python scripts\run_04_audit_downloads.py
```

这是最耗时的一步。可以用 `--start`、`--end` 分段，重跑会自动跳过已有 PDF。不要删除 `download_audit.csv`，它记录缺失项。

**阶段 4：提取 MD&A 文本特征。**

```powershell
python scripts\run_05b_recompute_text_features.py --workers 8
python scripts\run_05c_lexicon_density.py --year 2021 --docs 200
```

`run_05b` 会读取配置年度内的全部年报，输出 `data/interim/text_features_{年份}.csv` 与 `mda_text_{年份}.jsonl`，并定期写检查点。24,189 份 PDF 可能要跑数小时，也会额外占用磁盘。`run_05c` 是「两种设定对比」里用到的词典密度对照，可选。内存吃紧时把 `--workers` 调小。

**阶段 5：生成最终特征表。**

```powershell
python scripts\run_06_build_feature_table.py
```

预期 17,600 行，其中 16,408 行九特征与 M-Score 齐全；控制台会打印文本质量分类计数。

**阶段 6：训练模型并打分。**

```powershell
python scripts\run_07_experiment.py
```

有效样本应为 16,408 个公司-年度、3,773 家公司。

**阶段 7：构建事件标签并做真实结果检验。**

```powershell
python scripts\run_03b_build_event_table.py
python scripts\run_07b_event_models.py --boot 400
python scripts\run_07c_strict_timing.py --boot 400
```

`run_03b` 需要 `data/raw/csmar_events/` 下的 `FIN_Audit.xlsx` 与 `STK_Violation_Main.xlsx`。`run_07b` 的审计意见使用全部年度，t+1 违规只使用窗口完整的 2021–2023 年。`run_07c` 从原始事件表重建「公告日必须晚于年报披露日」的严格标签。

**阶段 8：QC、报告与独立核验。**

```powershell
python scripts\run_08_qc_report.py
python scripts\run_11_descriptives.py
python scripts\run_12_narrate_results.py
python scripts\run_18_export_audit_bundle.py
python scripts\run_17_audit_results.py
```

`run_17_audit_results.py` 不调用管线自带的指标函数，而是直接用原始 CSMAR 导出与保存的分数表重算关键数字，写出 `outputs/reports/audit_2026-11-26.md`；预期为 108 项检查、100 项通过、8 项提示、0 项不一致。`run_08_qc_report.py` 需要阶段 4 生成的文本特征 CSV。

**阶段 9：图与工作簿。**

```powershell
python scripts\build_report_figures.py
python scripts\build_results_excel.py
python scripts\build_results_excel.py --lang en
```

**阶段 10：再跑一次测试。**

```powershell
python -m pytest -q
```

便捷脚本 `run_99_full_pipeline.py` 只覆盖部分核心阶段，**不会**下载年报、构建事件标签或运行事件模型。完整复现请按上面的显式顺序执行。

**Word/PDF 稿件怎么重建？** 最终中英文稿件及源文件、装配脚本都在包内；但精确版式依赖 Microsoft Word 与历史源文件链，且不是核对数值所必需的。本教程以完全脚本化的分析管线作为新手路径。

### 7. 应该看到什么结果

快速路线与完整路线应得到相同数字（允许生成时间与显示四舍五入的差异），精确值在 `outputs/tables/`。

| 检查项 | 预期值 |
| --- | --- |
| 分析样本 | 2021–2025 年，16,408 个公司-年度，3,773 家公司 |
| 完整性筛选前的样本框 | 17,600 个公司-年度，3,893 家公司 |
| 非标审计意见（窄口径） | 322 个公司-年度，1.96% |
| 非标审计意见（宽口径） | 593 个公司-年度，3.61% |
| 对 M-Score 的 Spearman ρ：仅财务隔离森林 | −0.033 |
| 对 M-Score 的 Spearman ρ：仅文本隔离森林 | −0.021 |
| 对 M-Score 的 Spearman ρ：融合隔离森林 | −0.019 |
| 对 M-Score 的 Spearman ρ：融合自编码器 | −0.026 |
| 非标审计意见 AUC：仅财务隔离森林 | 0.787 [0.762, 0.809] |
| 非标审计意见 AUC：仅文本隔离森林 | 0.524 |
| 非标审计意见 AUC：融合隔离森林 | 0.759 |
| 非标审计意见 AUC：融合自编码器 | 0.696 |
| 非标审计意见 AUC：Beneish M-Score | 0.263 |
| top-10% 富集（样本校准基准）：仅财务 | 2.54× |
| top-10% 富集（样本校准基准）：仅文本 | 0.92× |
| top-10% 富集（样本校准基准）：融合隔离森林 | 2.23× |
| top-10% 富集（样本校准基准）：融合自编码器 | 2.01× |
| SHAP 组贡献：财务 / 文本 | 65.7% / 34.3% |
| 监督式 ΔAUC（融合减仅财务，窄口径意见） | Logit −0.0005；HGB +0.0038；区间均包含 0 |

t+1 违规检验只使用 2021–2023 年成熟窗口，共 9,239 个公司-年度；任意违规事件 1,965 条，披露类违规 1,337 条。违规的 AUC 明显弱于审计意见，不要把两个结果混为一谈。

### 8. 常见问题

| 现象 | 可能原因与处理 |
| --- | --- |
| 提示找不到 `python` | Python 未加入 PATH。重新安装并勾选「Add python.exe to PATH」，或改用 `py -3.12` |
| 不能执行 `Activate.ps1` | 执行一次 `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`，或直接调用 `.\.venv\Scripts\python.exe` |
| `ModuleNotFoundError` | 没在虚拟环境中。激活环境，或直接用 `.\.venv\Scripts\python.exe` |
| 脚本退出码为 `2` | 前置文件缺失。看脚本打印的信息，补跑上一阶段 |
| `run_07` 找不到特征表 | 要从含 `data/processed/feature_table.csv` 的包根目录运行 |
| `run_03` 提示缺 `FS_*.xlsx` | 下载 CSMAR 三表并按 3.2 节精确命名 |
| `run_03b` 提示缺分数表 | 先运行 `run_07_experiment.py` |
| 完整重建内存不足 | 关闭其他程序；16 GB 内存；减小 `--workers`；按年度分批 |
| 巨潮下载中断 | 重跑同一条命令，已完成的 PDF 会跳过；用 `--start/--end` 或 `--codes` |
| 少数年报缺失 | 审计表会记录；不要伪造 PDF，按缺失报告覆盖情况 |
| 测试有 skip | 缺少真实 PDF 或某些历史稿件时的可选测试；skip 不是失败 |
| Excel/Word 文件被占用 | 先关闭文件再重新生成 |
| 演示、讲稿或旧版导出物不在仓库 | 这些材料已按整理方案移出公开仓库；如需曾经记录请联系作者 |
| 末位小数不同 | 显示四舍五入或原始数据快照变化；对比 CSV，并确认使用的是哪批数据 |

不要为了让检查通过而手工改 `data/processed/*.csv`。发现数字不同，应先找出是哪个阶段变了，再从该阶段重跑。

### 9. 研究边界、数据许可与引用

这是**筛查工具**，不是对任何公司违规的认定。异常分高只表示该把这家公司-年度放到人工复核队列的前面。

- **数据许可。** CSMAR 导出与巨潮年报 PDF 不再分发。包内派生表仅供课程复核，不要公开上传；向校外分享任何源自 CSMAR 的数据前，请先确认学校订阅许可。
- **数据快照。** 构建使用截至 2026 年 10 月 20 日下载的 CSMAR 文件与当时可得的巨潮年报。数据商后续修订或新披露的年报会改变计数；论文表格与本包应视为同一个快照。
- **前瞻标签。** 非标审计意见与年报同期，是识别目标而非预测目标。t+1 违规标签是前瞻的，但只有 2021–2023 窗口完整；2024–2025 的违规标签存在右删失。严格版还要求违规公告晚于年报披露日。
- **文本覆盖。** 文本特征依赖 PDF 文字层和可定位的 MD&A 标题。扫描件或结构异常的 PDF 被标为缺失或可疑；项目不做 OCR。
- **模型不确定性。** 论文报告了 bootstrap 区间与分组交叉验证。模型之间的差异常常很小，不要把点估计写成强结论。
- **可复现边界。** 在给定表上，数值管线有固定随机种子、可以稳定复现；Word/PDF 版式受 Office 版本影响，不是主要复现目标。

外部数据与词典建议引用：CSMAR（国泰安）财务报表与监管事件数据库；巨潮资讯网年报；姚加权等（2021）金融情绪词典；Loughran 与 McDonald（2011）；曾庆生等（2018）关于语调与不确定性的词表工作。完整条目见论文参考文献。

### 10. 一页命令清单

**快速检查（激活环境后，在包根目录）：**

```powershell
python scripts\verify_package.py
python -m pytest -q
python scripts\run_07_experiment.py
python scripts\run_07b_event_models.py --boot 400
python scripts\run_11_descriptives.py
python scripts\run_12_narrate_results.py
python scripts\run_18_export_audit_bundle.py
python scripts\build_report_figures.py
python scripts\build_results_excel.py
python scripts\build_results_excel.py --lang en
```

**完整复现（放好原始文件后）：**

```powershell
python scripts\run_01_sample.py
python scripts\run_03_build_finance_intermediate.py
python scripts\run_02_download_annual_reports.py --year 2021
python scripts\run_02_download_annual_reports.py --year 2022
python scripts\run_02_download_annual_reports.py --year 2023
python scripts\run_02_download_annual_reports.py --year 2024
python scripts\run_02_download_annual_reports.py --year 2025
python scripts\run_04_audit_downloads.py
python scripts\run_05b_recompute_text_features.py --workers 8
python scripts\run_05c_lexicon_density.py --year 2021 --docs 200
python scripts\run_06_build_feature_table.py
python scripts\run_07_experiment.py
python scripts\run_03b_build_event_table.py
python scripts\run_07b_event_models.py --boot 400
python scripts\run_07c_strict_timing.py --boot 400
python scripts\run_08_qc_report.py
python scripts\run_11_descriptives.py
python scripts\run_12_narrate_results.py
python scripts\run_18_export_audit_bundle.py
python scripts\run_17_audit_results.py
python scripts\build_report_figures.py
python scripts\build_results_excel.py
python scripts\build_results_excel.py --lang en
```

如果本教程与旧文档在年份、文件名或命令上不一致，以本教程和代码为准；`docs/` 中的旧文档保留作历史细节。
