# -*- coding: utf-8 -*-
"""
test_patch_manuscript_v07.py
Author: Cwywwy
Purpose: Unit tests for the v0.7 repair pass: caption parsing, duplicate
         conclusion removal, the corrected increment bound, regenerated figure
         bitmaps, stripped Markdown asterisks, and the Figure 5.1 note.
Module: tests

Revision History
----------------
2026-12-05  initial version: covers the helpers and the generated v0.7 artifact.
"""
import hashlib
import sys
from pathlib import Path

import pytest
from docx import Document
from docx.oxml.ns import qn

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.patch_manuscript_v07 import (  # noqa: E402
    DST,
    MAP,
    caption_key,
    fix_figure_51_note,
    fix_increment_bound,
    remove_duplicated_conclusion,
    strip_markdown_emphasis,
)


def _document_with(texts: list[str]) -> Document:
    document = Document()
    for text in texts:
        document.add_paragraph(text)
    return document


def test_caption_key_accepts_numbered_and_appendix_labels() -> None:
    assert caption_key("Figure 5.5. Supervised AUC increment") == "Figure 5.5."
    assert caption_key("Figure A1. Branch-experiment AUC") == "Figure A1."
    assert caption_key("Table 5.2. Ranking quality") is None
    assert caption_key("") is None
    assert caption_key(None) is None


def test_remove_duplicated_conclusion_drops_both_stray_paragraphs() -> None:
    document = _document_with(
        [
            "Section body.",
            "This study developed and evaluated a text-financial screening pipeline.",
            "Appendix A reports four branch experiments in detail.",
            "6. Conclusion, Limitations, and Ethical Boundary",
            "This study developed and evaluated a text-financial screening pipeline. (kept)",
        ]
    )

    duplicated, stray = remove_duplicated_conclusion(document)
    texts = [p.text for p in document.paragraphs]

    assert duplicated.startswith("This study developed and evaluated")
    assert stray.startswith("Appendix A reports four branch experiments")
    assert len(texts) == 3
    assert texts[0] == "Section body."
    assert texts[1].startswith("6. Conclusion")
    assert texts[2].endswith("(kept)")


def test_remove_duplicated_conclusion_fails_loudly_on_unknown_layout() -> None:
    document = _document_with(["body", "6. Conclusion, Limitations, and Ethical Boundary"])
    with pytest.raises(AssertionError):
        remove_duplicated_conclusion(document)


def test_fix_increment_bound_rewrites_only_the_referenced_claim() -> None:
    document = _document_with(
        [
            "increments are within 0.018 of zero under either model.",
            "The correlation is -0.018 in Table B3.",
        ]
    )

    assert fix_increment_bound(document) == 1
    texts = [p.text for p in document.paragraphs]
    assert "within 0.012 of zero" in texts[0]
    assert texts[1] == "The correlation is -0.018 in Table B3."


def test_strip_markdown_emphasis_keeps_the_word() -> None:
    document = _document_with(["the M-Score ranks *below* chance at 0.263."])
    assert strip_markdown_emphasis(document) == 1
    assert document.paragraphs[0].text == "the M-Score ranks below chance at 0.263."


def test_fix_figure_51_note_no_longer_promises_stars() -> None:
    document = _document_with(
        ["Note: finance-only -0.033. Stars mark the p < 0.05 threshold."]
    )
    assert fix_figure_51_note(document) == 1
    assert "significant at the 5% level" in document.paragraphs[0].text
    assert "Stars mark" not in document.paragraphs[0].text


@pytest.mark.skipif(not DST.exists(), reason="v0.7 manuscript has not been built")
def test_generated_manuscript_structure() -> None:
    document = Document(str(DST))
    texts = [p.text.strip() for p in document.paragraphs]

    assert len(document.tables) == 10
    assert len(document.inline_shapes) == 8
    assert sum(t.startswith("This study developed and evaluated") for t in texts) == 1
    assert any("within 0.012 of zero" in t for t in texts)
    assert not any("*" in t for t in texts)
    assert not any("*" in c.text for table in document.tables for r in table.rows for c in r.cells)
    assert any(
        "All four coefficients are significant at the 5% level." in t for t in texts
    )


@pytest.mark.skipif(not DST.exists(), reason="v0.7 manuscript has not been built")
def test_generated_manuscript_embeds_the_regenerated_figures() -> None:
    document = Document(str(DST))
    paragraphs = document.paragraphs
    embedded: dict[str, str] = {}
    for index, para in enumerate(paragraphs):
        blips = para._element.findall(".//" + qn("a:blip"))
        if not blips:
            continue
        caption = next(
            (q.text.strip() for q in paragraphs[index + 1: index + 3] if q.text.strip()),
            "",
        )
        key = caption_key(caption)
        if key in MAP:
            part = document.part.related_parts[blips[0].get(qn("r:embed"))]
            embedded[key] = hashlib.sha256(part.blob).hexdigest()

    assert set(embedded) == set(MAP)
    for key, path in MAP.items():
        assert embedded[key] == hashlib.sha256(Path(path).read_bytes()).hexdigest(), key


@pytest.mark.skipif(not DST.exists(), reason="v0.7 manuscript has not been built")
def test_generated_pdf_is_eighteen_pages() -> None:
    pdf = DST.with_suffix(".pdf")
    if not pdf.exists():
        pytest.skip("v0.7 PDF has not been exported")
    pymupdf = pytest.importorskip("pymupdf")
    with pymupdf.open(str(pdf)) as document:
        assert document.page_count == 18
