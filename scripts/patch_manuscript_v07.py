# -*- coding: utf-8 -*-
"""
patch_manuscript_v07.py
Author: Cwywwy
Purpose: Build v0.7 from v0.6: drop the duplicated conclusion, correct the
         out-of-sample increment bound to the audited value, embed the
         regenerated Figures 5.1/5.2/5.4, and strip Markdown leftovers.
Module: scripts

Revision History
----------------
2026-12-05  initial version: four fixes on top of the v0.6 layout pass.
"""
from __future__ import annotations

import re
from pathlib import Path

import docx
from docx.oxml.ns import qn
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "outputs/manuscript/Group12A2_Final_EN_v0.6.docx"
DST = ROOT / "outputs/manuscript/Group12A2_Final_EN_v0.7.docx"
FIG = ROOT / "outputs/figures/manuscript"

# Caption -> correct on-disk PNG. v0.6 was assembled before these were redrawn,
# so its embedded copies still carry the 2021-2023 numbers.
MAP = {
    "Figure 5.1.": FIG / "figure_5_2_spearman.png",
    "Figure 5.2.": FIG / "figure_5_3_enrichment.png",
    "Figure 5.4.": FIG / "figure_5_5_external_auc.png",
}

CAPTION_RE = re.compile(r"^(Figure \d+\.\d+|Figure [A-Z]\d+)\.")


def caption_key(text: str | None) -> str | None:
    """Return the figure label of a caption line, or None if it is not a caption."""
    match = CAPTION_RE.match(text or "")
    return f"{match.group(1)}." if match else None


def remove_duplicated_conclusion(document) -> tuple[str, str]:
    """Delete the header-less conclusion copy and the appendix intro that sits above it."""
    paragraphs = document.paragraphs
    head = next(
        index
        for index, para in enumerate(paragraphs)
        if para.text.strip().startswith("6. Conclusion, Limitations")
    )
    duplicated, stray = paragraphs[head - 2], paragraphs[head - 1]
    assert duplicated.text.strip().startswith("This study developed and evaluated")
    assert stray.text.strip().startswith("Appendix A reports four branch experiments")
    for para in (duplicated, stray):
        para._element.getparent().remove(para._element)
    return duplicated.text, stray.text


def fix_increment_bound(document) -> int:
    """Replace the unreferenced 0.018 bound with the largest audited increment."""
    fixed = 0
    for para in document.paragraphs:
        if "within 0.018 of zero" in para.text:
            for run in para.runs:
                run.text = run.text.replace(
                    "within 0.018 of zero", "within 0.012 of zero"
                )
            fixed += 1
    return fixed


def replace_stale_figures(document) -> list[str]:
    """Swap the embedded bitmap for each caption listed in MAP; keep display width."""
    replaced: list[str] = []
    shape_index = 0
    paragraphs = document.paragraphs
    for index, para in enumerate(paragraphs):
        blips = para._element.findall(".//" + qn("a:blip"))
        if not blips:
            continue
        caption = next(
            (q.text.strip() for q in paragraphs[index + 1: index + 3] if q.text.strip()),
            "",
        )
        shape = document.inline_shapes[shape_index]
        shape_index += 1
        key = caption_key(caption)
        if key not in MAP:
            continue
        path = MAP[key]
        blob = path.read_bytes()
        part = document.part.related_parts[blips[0].get(qn("r:embed"))]
        part._blob = blob
        with Image.open(path) as image:
            width_px, height_px = image.size
        width = shape.width
        shape.width = width
        shape.height = int(width * height_px / width_px)
        replaced.append(key)
    return replaced


def strip_markdown_emphasis(document) -> int:
    """Turn ``*below*`` back into plain text; the asterisks were a Markdown leftover."""
    cleaned = 0
    for para in document.paragraphs:
        if "*below*" in para.text:
            for run in para.runs:
                if "*below*" in run.text:
                    run.text = run.text.replace("*below*", "below")
                    cleaned += 1
    return cleaned


def fix_figure_51_note(document) -> int:
    """The regenerated chart draws no stars, so the old note would misdescribe it."""
    fixed = 0
    for para in document.paragraphs:
        if para.text.startswith("Note: finance-only"):
            for run in para.runs:
                if "Stars mark the p < 0.05 threshold." in run.text:
                    run.text = run.text.replace(
                        "Stars mark the p < 0.05 threshold.",
                        "All four coefficients are significant at the 5% level.",
                    )
                    fixed += 1
    return fixed


def build(src: Path = SRC, dst: Path = DST) -> dict[str, int]:
    """Apply every fix to ``src`` and write ``dst``; return a summary for the log."""
    document = docx.Document(str(src))
    remove_duplicated_conclusion(document)
    summary = {
        "bound_fixed": fix_increment_bound(document),
        "figures_replaced": len(replace_stale_figures(document)),
        "asterisks_cleaned": strip_markdown_emphasis(document),
        "notes_fixed": fix_figure_51_note(document),
    }
    document.save(str(dst))
    return summary


def main() -> int:
    for key, value in build().items():
        print(f"{key}: {value}")
    print(f"saved {DST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
