# -*- coding: utf-8 -*-
"""test_reproduction_tutorial.py - check the single-guide structure and both languages.

Author : Cwywwy
Purpose: guard the deliverable's two hard requirements: one file, English first
         and Chinese after it, with data sources and commands present in both.
Module: tests

Revision history
  2026-12-16  Initial version.
  2026-12-17  Tutorial source moved to docs/; Word check reads local exports.
"""

from __future__ import annotations

import zipfile
from pathlib import Path

import pytest
from docx import Document

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = PROJECT_ROOT / "docs" / "reproduction_tutorial_en_zh.md"
WORD = PROJECT_ROOT / "local_archive" / "tutorial_exports" / "REPRODUCTION_TUTORIAL_EN_ZH.docx"

ENGLISH_HEADING = "## Part I — English"
CHINESE_HEADING = "## Part II — 中文"


def _text() -> str:
    return MARKDOWN.read_text(encoding="utf-8")


def test_tutorial_is_one_file_with_english_before_chinese():
    text = _text()
    assert ENGLISH_HEADING in text
    assert CHINESE_HEADING in text
    assert text.index(ENGLISH_HEADING) < text.index(CHINESE_HEADING)
    assert text.count(CHINESE_HEADING) == 1
    assert "Group 12A2 Reproducible Research Repository" in text


def test_both_language_parts_cover_data_conditions_and_commands():
    text = _text()
    english, chinese = text.split(CHINESE_HEADING, 1)
    for keyword in ("CSMAR", "CNINFO", "Python 3.12", "requirements.txt", "run_07_experiment.py"):
        assert keyword in english, keyword
    for keyword in ("CSMAR", "巨潮", "Python 3.12", "requirements.txt", "run_07_experiment.py"):
        assert keyword in chinese, keyword
    assert "data/raw/" in english and "data/raw/" in chinese


def test_generated_word_document_keeps_the_order_and_page_breaks():
    if not WORD.exists():
        pytest.skip("tutorial Word file has not been built")
    document = Document(WORD)
    texts = [paragraph.text for paragraph in document.paragraphs]
    english_index = next(i for i, value in enumerate(texts) if "Part I" in value)
    chinese_index = next(i for i, value in enumerate(texts) if "Part II" in value)
    assert english_index < chinese_index
    with zipfile.ZipFile(WORD) as archive:
        xml = archive.read("word/document.xml").decode("utf-8")
    assert xml.count('w:type="page"') >= 2
