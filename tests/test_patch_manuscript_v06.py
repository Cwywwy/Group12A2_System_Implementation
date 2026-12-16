# -*- coding: utf-8 -*-
"""
test_patch_manuscript_v06.py
Author: Group12A2 DSW Team
Purpose: Unit tests for the v0.6 layout pass: page breaks, flush-left references,
         table widths and alignment, and the three newly folded-in figures.
Module: tests

Revision History
----------------
2026-12-05  initial version: covers the helpers and the generated v0.6 artifact.
"""
import sys
from pathlib import Path

import pytest
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.patch_manuscript_v06 import (  # noqa: E402
    DST,
    TABLE_WIDTH_TWIPS,
    _is_numberish,
    _numeric_columns,
    _text_widths,
    add_cross_references,
    flush_left_references,
    page_break_before,
    restyle_table,
)


def _table(document, rows):
    grid = document.add_table(rows=len(rows), cols=len(rows[0]))
    for r, row in enumerate(rows):
        for c, value in enumerate(row):
            grid.cell(r, c).text = value
    return grid


def test_is_numberish_covers_manuscript_values() -> None:
    assert _is_numberish("0.787")
    assert _is_numberish("16,408")
    assert _is_numberish("-2.4911")
    assert _is_numberish("+0.007 [-0.002, +0.016]")
    assert _is_numberish("-")
    assert not _is_numberish("5%")
    assert not _is_numberish("Not applicable")
    assert not _is_numberish("Gradient boosting")


def test_text_widths_fill_the_text_block() -> None:
    document = Document()
    grid = _table(
        document,
        [
            ["Feature", "n", "mean", "note"],
            ["receivables_turnover", "17,562", "297.30", "long descriptive text in this column"],
            ["readability", "17,365", "0.0095", "another long descriptive sentence"],
        ],
    )
    widths = _text_widths(grid)
    assert len(widths) == 4
    assert sum(widths) == pytest.approx(TABLE_WIDTH_TWIPS / 1440.0, abs=0.01)
    assert min(widths) >= 0.4


def test_numeric_columns_ignores_short_columns() -> None:
    document = Document()
    grid = _table(document, [["Model", "k"], ["Fused IF", "5%"]])
    assert _numeric_columns(grid) == [False, False]


def test_restyle_table_installs_fixed_layout() -> None:
    document = Document()
    grid = _table(
        document,
        [
            ["Definition", "Value"],
            ["Calendar-year t+1", "0.787"],
            ["Strict gate", "0.263"],
            ["Strict gate", "0.242"],
        ],
    )
    grid.cell(1, 0).paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    restyle_table(grid)

    tbl_pr = grid._tbl.tblPr
    assert tbl_pr.find(qn("w:tblW")).get(qn("w:w")) == str(TABLE_WIDTH_TWIPS)
    assert tbl_pr.find(qn("w:tblLayout")).get(qn("w:type")) == "fixed"
    for row in grid.rows:
        assert grid.cell(0, 0).text  # sanity
        assert row._tr.trPr.find(qn("w:cantSplit")) is not None
    assert grid.rows[0]._tr.trPr.find(qn("w:tblHeader")) is not None

    alignments = {
        grid.cell(r, c).paragraphs[0].alignment
        for r in range(1, len(grid.rows))
        for c in range(2)
    }
    assert WD_ALIGN_PARAGRAPH.JUSTIFY not in alignments
    numeric_align = grid.cell(1, 1).paragraphs[0].alignment
    assert numeric_align == WD_ALIGN_PARAGRAPH.RIGHT


def test_flush_left_references_only_touches_the_list() -> None:
    document = Document()
    document.add_paragraph("body text")
    document.add_paragraph("References")
    document.add_paragraph("Beneish, M. D. (1999). The detection of earnings manipulation.")
    document.add_paragraph("Appendix A. Branch Experiments")
    document.add_paragraph("Appendix body.")

    flush_left_references(document)
    texts = [p.text for p in document.paragraphs]

    entry = document.paragraphs[2]
    assert entry.alignment == WD_ALIGN_PARAGRAPH.LEFT
    assert document.paragraphs[0].alignment is None
    assert document.paragraphs[4].alignment is None
    assert texts == [p.text for p in document.paragraphs]


def test_add_cross_references_inserts_the_three_pointers() -> None:
    document = Document()
    document.add_paragraph(
        "The two benchmarks disagree on which firms look risky, not merely on how many."
    )
    document.add_paragraph(
        "The finance-only AUC of 0.776 is indistinguishable from the full non-financial frame."
    )
    document.add_paragraph("Both intervals include zero.")

    add_cross_references(document)
    texts = [p.text for p in document.paragraphs]

    assert texts[0].endswith("not merely on how many (Figure B1).")
    assert texts[1].endswith("non-financial frame (Figure A1).")
    assert texts[2] == "Both intervals include zero (Figure 5.5)."


def test_add_cross_references_fails_loudly_when_anchor_is_gone() -> None:
    document = Document()
    document.add_paragraph("nothing to patch here")
    with pytest.raises(SystemExit):
        add_cross_references(document)


def test_page_break_before_flags_each_heading() -> None:
    document = Document()
    document.add_paragraph("body")
    document.add_paragraph("References")
    document.add_paragraph("Appendix A. Branch Experiments")

    page_break_before(document, ("References", "Appendix A. Branch Experiments"))

    assert document.paragraphs[1].paragraph_format.page_break_before is True
    assert document.paragraphs[2].paragraph_format.page_break_before is True
    assert document.paragraphs[0].paragraph_format.page_break_before is None


def test_page_break_before_fails_loudly_when_heading_is_gone() -> None:
    document = Document()
    document.add_paragraph("body")
    with pytest.raises(SystemExit):
        page_break_before(document, ("References",))


@pytest.mark.skipif(not DST.exists(), reason="v0.6 manuscript has not been built")
def test_generated_manuscript_layout() -> None:
    document = Document(str(DST))
    texts = [p.text.strip() for p in document.paragraphs]

    assert len(document.tables) == 10
    assert len(document.inline_shapes) == 8
    assert "Figure 5.5. Supervised AUC increment from adding the text block." in texts
    assert "Figure A1. Branch-experiment AUC across sample frames and outcome labels." in texts
    assert "Figure B1. Enrichment by review threshold under both Beneish definitions." in texts

    references = document.paragraphs[texts.index("References")]
    appendix = document.paragraphs[texts.index("Appendix A. Branch Experiments")]
    assert references.paragraph_format.page_break_before is True
    assert appendix.paragraph_format.page_break_before is True

    for table in document.tables:
        tbl_pr = table._tbl.tblPr
        assert tbl_pr.find(qn("w:tblW")).get(qn("w:w")) == str(TABLE_WIDTH_TWIPS)
        assert tbl_pr.find(qn("w:tblLayout")).get(qn("w:type")) == "fixed"
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    assert para.alignment != WD_ALIGN_PARAGRAPH.JUSTIFY

    bold_paragraphs = [
        p.text[:60]
        for p in document.paragraphs
        if p.text.startswith("Table B3 summarises") and p.runs and p.runs[0].font.bold
    ]
    assert bold_paragraphs == []
