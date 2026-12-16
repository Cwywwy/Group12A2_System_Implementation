# -*- coding: utf-8 -*-
"""
patch_manuscript_v08.py
Author: Cwywwy
Purpose: Build v0.8 from v0.7 by applying the reviewer fixes approved on
         2026-12-06: synchronise the appendix figures with the released tables,
         repair the Appendix B cross-references, retire unreported promises,
         soften the benchmark claim, and disclose the remaining data boundaries.
Module: scripts

Revision History
----------------
2026-12-06  initial version: P1-1a/P1-1b/P1-2/P1-3/P1-4/P1-5/P1-8 edits on top of v0.7.
"""
from __future__ import annotations

import copy
from pathlib import Path

import pandas as pd
from docx import Document

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "outputs/manuscript/Group12A2_Final_EN_v0.7.docx"
DST = ROOT / "outputs/manuscript/Group12A2_Final_EN_v0.8.docx"
TABLES = ROOT / "outputs/tables"

# Paragraph replacements: (paragraph prefix, [(old, new), ...]).
PARAGRAPH_EDITS: list[tuple[str, list[tuple[str, str]]]] = [
    (
        "The most robust result concerns the benchmark rather than the text.",
        [
            (
                "Supervised increments from adding text range from -0.000 to 0.004 and none excludes zero.",
                "Supervised increments from adding text range from -0.000 to 0.008 in the four headline "
                "label-model comparisons, and reach 0.012 across the wider robustness set; no confidence "
                "interval in either set excludes zero.",
            ),
            (
                "The contribution is an empirical demonstration that the Beneish score cannot serve as an "
                "audit-risk proxy in this setting",
                "The contribution is an empirical demonstration that, in this setting, the Beneish score's "
                "published orientation does not track audit opinions (reversing it restores an AUC of 0.737)",
            ),
        ],
    ),
    (
        "Against this background, the study addresses three research questions.",
        [
            (
                "First, it documents that the Beneish M-Score cannot serve as an audit-risk proxy in this "
                "setting: it ranks firm-years with modified audit opinions below the rest of the sample "
                "(AUC 0.263) while a finance-only ranking reaches 0.787, and the component decomposition "
                "shows that its coefficients reward the accrual and growth profiles that distressed, "
                "modified-opinion firms lack.",
                "First, it documents that, in this setting, the Beneish M-Score used in its published "
                "orientation does not track audit opinions: it ranks firm-years with modified audit opinions "
                "below the rest of the sample (AUC 0.263) while a finance-only ranking reaches 0.787, and "
                "reversing the score restores discrimination (AUC 0.737), so the score carries information "
                "but points the wrong way for this outcome; its published weights also reward the accrual "
                "and growth profiles that distressed, modified-opinion firms lack.",
            ),
        ],
    ),
    (
        "The Beneish M-Score, computed from financial statements, serves as an accounting-risk proxy",
        [
            (
                " To test the extension out of sample, fiscal 2025 is scored by models fitted on 2021-2024 "
                "and reported separately from the in-sample years.",
                "",
            ),
        ],
    ),
    (
        "The pipeline is organised as a sequence of stages",
        [("A suite of 172 automated tests", "A suite of 227 automated tests")],
    ),
    (
        "The sample frame contains 3,893 manufacturing firms",
        [("Appendix B.5 sets out every attrition step", "Table B5 sets out every attrition step")],
    ),
    (
        "Note: enrichment is the event rate inside the top decile",
        [
            (
                "Appendix B.2 repeats the exercise at the legacy cut-off and at the top 5% and 15%.",
                "Table B2 and Figure B1 repeat the exercise at the legacy cut-off and at the top 5% and 15%.",
            )
        ],
    ),
    (
        "Three checks test whether the picture survives changes in specification.",
        [
            (
                "(Appendix B.3), and the paired increments over the finance block stay distinguishable from "
                "zero only for the autoencoder (Appendix B.4).",
                "(Appendix B.2 and Table B3), and none of the paired fused increments over the finance block "
                "is distinguishable from zero, whereas the text-only block is significantly worse than the "
                "financial block (Table B4).",
            )
        ],
    ),
    (
        "The last check is temporal. Appendix B.2 recomputes",
        [("Appendix B.2 recomputes", "Figure 5.3 recomputes")],
    ),
    (
        "The evidence supports one negative and one positive claim.",
        [
            (
                "the pipeline ranks firm-years that regulators later acted on far better than the M-Score does",
                "the pipeline ranks firm-years that auditors flagged in the same report, and more weakly those "
                "that regulators acted on the following year, far better than the M-Score does",
            )
        ],
    ),
    (
        "The audit-opinion outcome covers all 16,408 firm-years",
        [
            (
                ", and the annual variation in both event rates is reported in Appendix B.6",
                "",
            )
        ],
    ),
    (
        "Table 5.2. Ranking quality against real regulatory outcomes",
        [
            (
                "Table 5.2. Ranking quality against real regulatory outcomes: AUC with 95% confidence "
                "intervals, and the top-decile lift over the base rate.",
                "Table 5.2. Ranking quality against real regulatory outcomes: AUC point estimates and the "
                "top-decile lift over the base rate; 95% confidence intervals for the headline scores are "
                "quoted in Section 5.6.",
            )
        ],
    ),
    (
        "This study developed and evaluated a reproducible anomaly-screening pipeline",
        [
            (
                "The first concerns the benchmark: the Beneish M-Score cannot serve as a proxy for audit risk "
                "in this sample, because it ranks firm-years with contemporaneous modified opinions below the "
                "rest of the sample (AUC 0.263) while a finance-only ranking reaches 0.787, and because its "
                "coefficients reward the accruals and sales growth that distressed firms lack.",
                "The first concerns the benchmark: in this sample the Beneish M-Score, used in its published "
                "orientation, does not track audit opinions — it ranks firm-years with contemporaneous "
                "modified opinions below the rest of the sample (AUC 0.263) while a finance-only ranking "
                "reaches 0.787; reversing the score restores discrimination (AUC 0.737), so the score "
                "carries information but points the wrong way for this outcome; and its published weights "
                "reward the accruals and sales growth that distressed firms lack.",
            ),
            (
                "across four sample frames, a yearly threshold calibration and six outcome labels "
                "(Appendix A) the ordering never reverses, and the supervised increment of the fused block "
                "stays within 0.012 of zero with every confidence interval covering zero",
                "across four sample frames, a yearly threshold calibration and six outcome labels across "
                "Appendices A and B the ordering never reverses, and the supervised increment of the fused "
                "block never exceeds 0.012 (0.008 in the four headline comparisons) with every confidence "
                "interval covering zero",
            ),
        ],
    ),
    (
        "Two of the extensions returned nothing, and both are worth stating.",
        [
            (
                "0.600 [0.584, 0.619] against 0.596 under the calendar-year definition",
                "0.603 [0.586, 0.622] against 0.598 under the calendar-year definition",
            )
        ],
    ),
    (
        "Appendix B collects the three tables that the main text cites",
        [
            (
                "Appendix B collects the three tables that the main text cites for completeness rather than "
                "for its main argument. B.1 gives the raw feature descriptives, the threshold event rates "
                "under both the legacy and the recalibrated cut-off, and the first-versus-second "
                "specification comparison that the text summarises in a single sentence; B.3 adds the sample "
                "attrition, the outcome-label definitions and the paired increments for every label and model.",
                "Appendix B collects the six supplementary tables that the main text cites for completeness "
                "rather than for its main argument: B1 gives the raw feature descriptives, B2 the threshold "
                "event rates under both the legacy and the recalibrated cut-off, B3 the first-versus-second "
                "specification comparison, B4 the paired increments for every label and model, B5 the sample "
                "attrition, and B6 the outcome-label definitions and counts.",
            )
        ],
    ),
    (
        "The first specification used a small bootstrap sentiment dictionary",
        [("(Section 5.1)", "(Section 3.4)")],
    ),
    (
        "Table B4. Paired increments of the fused and the text block",
        [
            (
                "with 95% bootstrap intervals in brackets.",
                "with 95% bootstrap intervals in brackets. The Calendar-year block uses the 16,408 firm-years "
                "for the opinion labels and the 9,239 firm-years with a settled t+1 window for the violation "
                "labels; the Strict gate block is computed entirely on the 9,239-firm-year window.",
            )
        ],
    ),
]

B3_BROKEN_REF = ("(Table 5.6)", "(Table 5.3)")

BOUNDARY_PARAGRAPH = (
    "Four further boundaries should be stated. First, the 2024 MD&A features were carried over from an "
    "earlier extraction of the same CNINFO reports and were not re-extracted by the present pipeline. "
    "Second, 68 of the 129 2021 firm-years with Beijing Stock Exchange (920xxx) codes lack an MD&A text "
    "record because their pre-2025 reports cannot be retrieved under the current codes; they are recorded "
    "as text attrition rather than silently dropped. Third, the Beneish score is a modified one: because "
    "the statement set carries no depreciation-expense field, DEPI is neutralised at 1.0, so the score is "
    "not directly comparable with studies that use the indirect method. Fourth, audit opinions are "
    "contemporaneous with the fiscal-year report, so the 0.787 AUC measures identification rather than "
    "prediction, and confidence intervals resample firm-years rather than firms."
)

LIMITATIONS_PREFIX = "Three limitations bound that claim."


def interval(auc: float, lo: float, hi: float) -> str:
    """Format a paired increment exactly as the manuscript does."""
    return f"{auc:+.3f} [{lo:+.3f}, {hi:+.3f}]"


def set_paragraph_text(paragraph, text: str) -> None:
    """Replace a paragraph's text while keeping the first run's formatting."""
    if paragraph.runs:
        paragraph.runs[0].text = text
        for run in paragraph.runs[1:]:
            run.text = ""
    else:  # pragma: no cover - every edited paragraph carries a run
        paragraph.add_run(text)


def replace_in_paragraph(paragraph, old: str, new: str) -> bool:
    """Replace one literal substring and return whether it was present."""
    text = paragraph.text
    if old not in text:
        return False
    set_paragraph_text(paragraph, text.replace(old, new))
    return True


def apply_paragraph_edits(document) -> int:
    """Apply every textual edit; raise when a target paragraph is not found."""
    applied = 0
    for prefix, edits in PARAGRAPH_EDITS:
        paragraph = next((p for p in document.paragraphs if p.text.startswith(prefix)), None)
        if paragraph is None:
            raise SystemExit(f"paragraph not found: {prefix[:60]}")
        for old, new in edits:
            if not replace_in_paragraph(paragraph, old, new):
                raise SystemExit(f"text not found in {prefix[:40]}: {old[:60]}")
            applied += 1
    return applied


def fix_b3_reference(document) -> int:
    """Table B3 still cites the retired 'Table 5.6' label."""
    fixed = 0
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                if B3_BROKEN_REF[0] in cell.text:
                    for paragraph in cell.paragraphs:
                        if replace_in_paragraph(paragraph, *B3_BROKEN_REF):
                            fixed += 1
    return fixed


def fix_b4_opinion_rows(document) -> int:
    """Replace the stale 9,239-window opinion rows with the 16,408 headline values."""
    deltas = pd.read_csv(TABLES / "event_supervised_metrics.csv")
    deltas = deltas[deltas["feature_set"].str.startswith("delta_")]
    lookup = {
        (row["label"], row["model"], row["feature_set"]): interval(
            row["oof_auc"], row["oof_auc_lo"], row["oof_auc_hi"]
        )
        for _, row in deltas.iterrows()
    }
    table = document.tables[7]
    fixed = 0
    for row in table.rows[1:]:
        definition = row.cells[0].text.strip()
        label = row.cells[1].text.strip()
        model = row.cells[2].text.strip()
        if definition != "Calendar-year t+1" or not label.startswith("Modified audit opinion"):
            continue
        key_label = "mod_opinion" if label.endswith("(narrow)") else "mod_opinion_wide"
        key_model = "logit" if model == "Logistic" else "hgb"
        fused = lookup[(key_label, key_model, "delta_fused_vs_finance")]
        text = lookup[(key_label, key_model, "delta_text_vs_finance")]
        for cell, value in ((row.cells[3], fused), (row.cells[4], text)):
            if cell.text.strip() != value:
                set_paragraph_text(cell.paragraphs[0], value)
                fixed += 1
    return fixed


def insert_boundary_paragraph(document) -> bool:
    """Append the data-boundary paragraph after the three limitations in 5.5."""
    anchor = next(
        (p for p in document.paragraphs if p.text.startswith(LIMITATIONS_PREFIX)), None
    )
    if anchor is None:
        raise SystemExit("limitations paragraph not found")
    new_element = copy.deepcopy(anchor._p)
    anchor._p.addnext(new_element)
    from docx.text.paragraph import Paragraph

    new_paragraph = Paragraph(new_element, anchor._parent)
    for run in list(new_paragraph.runs)[1:]:
        run._element.getparent().remove(run._element)
    if new_paragraph.runs:
        new_paragraph.runs[0].text = BOUNDARY_PARAGRAPH
    else:  # pragma: no cover
        new_paragraph.add_run(BOUNDARY_PARAGRAPH)
    return True


def build(src: Path = SRC, dst: Path = DST) -> dict[str, int]:
    """Apply every fix to ``src`` and write ``dst``; return a summary for the log."""
    document = Document(str(src))
    summary = {
        "paragraph_edits": apply_paragraph_edits(document),
        "b3_refs_fixed": fix_b3_reference(document),
        "b4_cells_fixed": fix_b4_opinion_rows(document),
        "boundary_inserted": int(insert_boundary_paragraph(document)),
    }
    assert_no_stale_claims(document)
    document.save(str(dst))
    return summary


def assert_no_stale_claims(document) -> None:
    """Fail loudly if a retired claim survives anywhere in the document."""
    text = "\n".join(p.text for p in document.paragraphs)
    text += "\n".join(c.text for t in document.tables for r in t.rows for c in r.cells)
    for stale in (
        "audit-risk proxy",
        "component decomposition",
        "out of sample",
        "Table 5.6",
        "Appendix B.5",
        "Appendix B.6",
        "A suite of 172",
        "0.600 [0.584, 0.619]",
    ):
        if stale in text:
            raise SystemExit(f"stale claim survived: {stale}")
    for required in (
        "A suite of 227 automated tests",
        "0.603 [0.586, 0.622]",
        "0.737",
        "Table B5 sets out",
        "six supplementary tables",
        "68 of the 129",
    ):
        if required not in text:
            raise SystemExit(f"expected text missing: {required}")


def main() -> int:
    for key, value in build().items():
        print(f"{key}: {value}")
    print(f"saved {DST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
