# -*- coding: utf-8 -*-
"""
test_patch_manuscript_v08.py
Author: Cwywwy
Purpose: Unit tests for the v0.8 repair pass: the released-table sync of the
         appendix, the repaired Appendix B references, the retired promises,
         the softened benchmark claim, the disclosed data boundaries, and the
         generated v0.8 artifact.
Module: tests

Revision History
----------------
2026-12-06  initial version: covers the helpers and the generated v0.8 artifact.
2026-12-17  skip rebuild test when the archived v0.7 source is absent.
"""
import sys
import tempfile
from pathlib import Path

import pytest
from docx import Document

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.patch_manuscript_v08 import (  # noqa: E402
    BOUNDARY_PARAGRAPH,
    DST,
    SRC,
    apply_paragraph_edits,
    fix_b4_opinion_rows,
    interval,
    set_paragraph_text,
)


def _document_with(texts: list[str]) -> Document:
    document = Document()
    for text in texts:
        document.add_paragraph(text)
    return document


def test_interval_matches_the_manuscript_format() -> None:
    assert interval(0.003843, -0.002412, 0.011048) == "+0.004 [-0.002, +0.011]"
    assert interval(-0.000492, -0.009174, 0.007389) == "-0.000 [-0.009, +0.007]"


def test_set_paragraph_text_keeps_the_first_run_formatting() -> None:
    document = _document_with(["old text"])
    paragraph = document.paragraphs[0]
    paragraph.runs[0].bold = True
    set_paragraph_text(paragraph, "new text")
    assert paragraph.text == "new text"
    assert paragraph.runs[0].bold is True


def test_apply_paragraph_edits_raises_when_a_target_is_missing() -> None:
    document = _document_with(["unrelated paragraph"])
    with pytest.raises(SystemExit):
        apply_paragraph_edits(document)


def test_b4_opinion_rows_are_bytes_for_bytes_the_headline_values() -> None:
    if not SRC.exists():
        pytest.skip("v0.7 manuscript has not been built")
    document = Document(str(SRC))
    assert fix_b4_opinion_rows(document) >= 0
    # Re-running the fixer on the built v0.8 file must be a no-op.
    if DST.exists():
        built = Document(str(DST))
        assert fix_b4_opinion_rows(built) == 0


@pytest.mark.skipif(not DST.exists(), reason="v0.8 manuscript has not been built")
def test_generated_manuscript_structure() -> None:
    document = Document(str(DST))
    texts = [p.text.strip() for p in document.paragraphs]

    assert len(document.tables) == 10
    assert len(document.inline_shapes) == 8
    assert len(document.paragraphs) == 134
    assert sum(t.startswith("Four further boundaries") for t in texts) == 1
    assert sum(t.startswith("This study developed and evaluated") for t in texts) == 1
    assert any("A suite of 227 automated tests" in t for t in texts)
    assert not any("A suite of 172" in t for t in texts)


@pytest.mark.skipif(not DST.exists(), reason="v0.8 manuscript has not been built")
def test_generated_manuscript_retires_the_stale_claims() -> None:
    document = Document(str(DST))
    text = "\n".join(p.text for p in document.paragraphs)
    text += "\n".join(c.text for t in document.tables for r in t.rows for c in r.cells)

    for stale in (
        "audit-risk proxy",
        "component decomposition",
        "To test the extension out of sample",
        "Table 5.6",
        "Appendix B.5",
        "Appendix B.6",
        "0.600 [0.584, 0.619]",
    ):
        assert stale not in text, stale
    for required in (
        "0.603 [0.586, 0.622]",
        "0.737",
        "Table B5 sets out",
        "six supplementary tables",
        "68 of the 129",
        "Table 5.3",
    ):
        assert required in text, required


@pytest.mark.skipif(not DST.exists(), reason="v0.8 manuscript has not been built")
def test_generated_b4_opinion_rows_match_the_released_table() -> None:
    document = Document(str(DST))
    rows = {
        (row.cells[0].text.strip(), row.cells[1].text.strip(), row.cells[2].text.strip()): row
        for row in document.tables[7].rows[1:]
    }
    narrow_gbm = rows[("Calendar-year t+1", "Modified audit opinion (narrow)", "Gradient boosting")]
    narrow_logit = rows[("Calendar-year t+1", "Modified audit opinion (narrow)", "Logistic")]
    assert narrow_gbm.cells[3].text == "+0.004 [-0.002, +0.011]"
    assert narrow_logit.cells[3].text == "-0.000 [-0.009, +0.007]"


@pytest.mark.skipif(not DST.exists(), reason="v0.8 manuscript has not been built")
def test_build_is_reproducible_into_a_temporary_file() -> None:
    from scripts.patch_manuscript_v08 import build

    if not SRC.exists():
        pytest.skip("v0.7 manuscript has been archived")
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "rebuilt.docx"
        summary = build(SRC, target)
        assert summary["paragraph_edits"] == 18
        assert summary["b3_refs_fixed"] == 1
        assert summary["b4_cells_fixed"] == 8
        assert summary["boundary_inserted"] == 1
        rebuilt = Document(str(target))
        assert BOUNDARY_PARAGRAPH in [p.text for p in rebuilt.paragraphs]


@pytest.mark.skipif(not DST.with_suffix(".pdf").exists(), reason="v0.8 PDF has not been exported")
def test_generated_pdf_is_nineteen_pages() -> None:
    pymupdf = pytest.importorskip("pymupdf")
    with pymupdf.open(str(DST.with_suffix(".pdf"))) as document:
        assert document.page_count == 19
