# -*- coding: utf-8 -*-
"""build_reproduction_tutorial.py - render the bilingual tutorial to Word and PDF.

Author : Cwywwy
Module : reporting build (scripts/, not imported by the analysis pipeline)
Purpose: turn the single Markdown tutorial (English first, then Chinese) into a
         styled Word document and, when Word automation is available, a PDF.
         The Markdown stays the editable source of truth.

Revision history
  2026-12-16  Initial version: Markdown to Word/PDF with headings, tables,
              code blocks, page breaks, header and page-number footer.
  2026-12-17  Default source moved to docs/; exports default to local_archive/.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

DEFAULT_MD = PROJECT_ROOT / "docs" / "reproduction_tutorial_en_zh.md"
DEFAULT_DOCX = PROJECT_ROOT / "local_archive" / "tutorial_exports" / "REPRODUCTION_TUTORIAL_EN_ZH.docx"
DEFAULT_PDF = PROJECT_ROOT / "local_archive" / "tutorial_exports" / "REPRODUCTION_TUTORIAL_EN_ZH.pdf"

NAVY = RGBColor(0x1F, 0x38, 0x64)
TEAL = RGBColor(0x1F, 0x6F, 0x5C)
INK = RGBColor(0x1E, 0x1E, 0x1E)
MUTED = RGBColor(0x55, 0x5F, 0x6B)
CODE_COLOUR = RGBColor(0x5A, 0x36, 0x00)
CODE_FILL = "F3F5F4"
TABLE_HEAD_FILL = "E8F1ED"
BODY_FONT = "Calibri"
EAST_ASIA_FONT = "Microsoft YaHei"
CODE_FONT = "Consolas"


def _set_east_asia(run, name: str = EAST_ASIA_FONT) -> None:
    """Set the East Asian font on a run so Chinese text keeps a known face."""
    rpr = run._element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.append(fonts)
    fonts.set(qn("w:eastAsia"), name)


def _shade_paragraph(paragraph, fill: str) -> None:
    ppr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    ppr.append(shd)


def _shade_cell(cell, fill: str) -> None:
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcpr.append(shd)


def _repeat_header(row) -> None:
    trpr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    trpr.append(tbl_header)


def _add_page_number(paragraph) -> None:
    """Add a PAGE / NUMPAGES field pair to the footer."""
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run("Page ")
    run.font.size = Pt(8)
    run.font.color.rgb = MUTED
    for field in ("PAGE", "NUMPAGES"):
        begin = OxmlElement("w:fldChar")
        begin.set(qn("w:fldCharType"), "begin")
        instr = OxmlElement("w:instrText")
        instr.set(qn("xml:space"), "preserve")
        instr.text = f" {field} "
        separate = OxmlElement("w:fldChar")
        separate.set(qn("w:fldCharType"), "separate")
        text = OxmlElement("w:t")
        text.text = "1"
        end = OxmlElement("w:fldChar")
        end.set(qn("w:fldCharType"), "end")
        holder = paragraph.add_run()
        holder._r.append(begin)
        holder._r.append(instr)
        holder._r.append(separate)
        holder._r.append(text)
        holder._r.append(end)
        if field == "PAGE":
            joiner = paragraph.add_run(" of ")
            joiner.font.size = Pt(8)
            joiner.font.color.rgb = MUTED


def _format_run(
    run,
    *,
    size: float | None = None,
    bold: bool | None = None,
    italic: bool | None = None,
    colour: RGBColor | None = None,
    code: bool = False,
) -> None:
    run.font.name = CODE_FONT if code else BODY_FONT
    _set_east_asia(run)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if colour is not None:
        run.font.color.rgb = colour
    if code:
        run.font.size = Pt(9)
        run.font.color.rgb = CODE_COLOUR


_INLINE_PATTERN = re.compile(r"(\*\*.+?\*\*|`[^`]+`)")


def _add_inline(paragraph, text: str, size: float | None = None) -> None:
    """Add a paragraph fragment with **bold** and `code` spans rendered."""
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)
    for piece in _INLINE_PATTERN.split(text):
        if not piece:
            continue
        if piece.startswith("**") and piece.endswith("**") and len(piece) > 4:
            run = paragraph.add_run(piece[2:-2])
            _format_run(run, size=size, bold=True)
        elif piece.startswith("`") and piece.endswith("`") and len(piece) > 2:
            run = paragraph.add_run(piece[1:-1])
            _format_run(run, size=size, code=True)
        else:
            run = paragraph.add_run(piece)
            _format_run(run, size=size)


def _style_document(doc: Document) -> None:
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(1.9)
    section.bottom_margin = Cm(1.7)
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(2.0)
    section.header_distance = Cm(0.9)
    section.footer_distance = Cm(0.8)

    normal = doc.styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = INK
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.12
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), EAST_ASIA_FONT)

    for name, size, colour, before, after in (
        ("Title", 25, NAVY, 0, 8),
        ("Heading 1", 19, NAVY, 6, 8),
        ("Heading 2", 14.5, TEAL, 12, 5),
        ("Heading 3", 11.8, NAVY, 9, 4),
        ("Heading 4", 10.8, TEAL, 7, 3),
    ):
        style = doc.styles[name]
        style.font.name = BODY_FONT
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = colour
        style.element.rPr.rFonts.set(qn("w:eastAsia"), EAST_ASIA_FONT)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = name != "Title"

    for name in ("List Bullet", "List Number"):
        style = doc.styles[name]
        style.font.name = BODY_FONT
        style.font.size = Pt(10.5)
        style.element.rPr.rFonts.set(qn("w:eastAsia"), EAST_ASIA_FONT)
        style.paragraph_format.space_after = Pt(2)

    section.different_first_page_header_footer = True
    header = section.header.paragraphs[0]
    header.text = "Group 12A2  |  Reproducible Code Package  |  Beginner's Guide"
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in header.runs:
        run.font.size = Pt(8)
        run.font.color.rgb = MUTED
        _set_east_asia(run)
    _add_page_number(section.footer.paragraphs[0])


def _add_table(doc: Document, rows: list[list[str]]) -> None:
    if not rows:
        return
    columns = max(len(row) for row in rows)
    table = doc.add_table(rows=0, cols=columns)
    table.style = "Table Grid"
    table.autofit = True
    for row_index, values in enumerate(rows):
        cells = table.add_row().cells
        for column_index in range(columns):
            value = values[column_index] if column_index < len(values) else ""
            paragraph = cells[column_index].paragraphs[0]
            paragraph.paragraph_format.space_after = Pt(1)
            paragraph.paragraph_format.line_spacing = 1.0
            _add_inline(paragraph, value, size=8.4)
            if row_index == 0:
                _shade_cell(cells[column_index], TABLE_HEAD_FILL)
                for run in paragraph.runs:
                    run.bold = True
    _repeat_header(table.rows[0])


def _add_code_block(doc: Document, lines: list[str]) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.left_indent = Cm(0.15)
    paragraph.paragraph_format.right_indent = Cm(0.05)
    paragraph.paragraph_format.space_before = Pt(3)
    paragraph.paragraph_format.space_after = Pt(6)
    paragraph.paragraph_format.line_spacing = 1.0
    paragraph.paragraph_format.keep_together = True
    _shade_paragraph(paragraph, CODE_FILL)
    for index, line in enumerate(lines):
        run = paragraph.add_run(line)
        run.font.name = CODE_FONT
        _set_east_asia(run, "Consolas")
        run.font.size = Pt(8.5)
        run.font.color.rgb = CODE_COLOUR
        if index < len(lines) - 1:
            run.add_break()


def build_docx(markdown_path: Path = DEFAULT_MD, docx_path: Path = DEFAULT_DOCX) -> Path:
    """Render ``markdown_path`` into a styled Word document at ``docx_path``."""
    text = markdown_path.read_text(encoding="utf-8")
    doc = Document()
    _style_document(doc)
    doc.core_properties.title = "Group 12A2 Reproducible Code Package - Beginner's Guide (English / Chinese)"
    doc.core_properties.author = "Group 12A2"
    doc.core_properties.subject = "Reproducible research pipeline tutorial"
    doc.core_properties.keywords = "Group12A2; reproducibility; tutorial; FinTech"

    lines = text.replace("\r\n", "\n").split("\n")
    paragraph_buffer: list[str] = []
    index = 0
    seen_h1 = False

    def flush_paragraph() -> None:
        nonlocal paragraph_buffer
        if not paragraph_buffer:
            return
        joined = " ".join(part.strip() for part in paragraph_buffer).strip()
        if joined:
            paragraph = doc.add_paragraph()
            _add_inline(paragraph, joined)
        paragraph_buffer = []

    while index < len(lines):
        line = lines[index]
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_paragraph()
            code: list[str] = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith("```"):
                code.append(lines[index].rstrip())
                index += 1
            _add_code_block(doc, code)
            index += 1
            continue

        if not stripped:
            flush_paragraph()
            index += 1
            continue

        if stripped == "<!-- pagebreak -->":
            flush_paragraph()
            doc.add_page_break()
            index += 1
            continue

        heading = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if heading:
            flush_paragraph()
            level = len(heading.group(1))
            content = heading.group(2).strip()
            if level == 1 and seen_h1:
                doc.add_page_break()
            if level == 1:
                seen_h1 = True
                paragraph = doc.add_paragraph(style="Title")
            else:
                paragraph = doc.add_paragraph(style=f"Heading {level - 1}")
            _add_inline(paragraph, content)
            index += 1
            continue

        if stripped.startswith(">"):
            flush_paragraph()
            quote_lines: list[str] = []
            while index < len(lines) and lines[index].strip().startswith(">"):
                quote_lines.append(lines[index].strip()[1:].strip())
                index += 1
            paragraph = doc.add_paragraph()
            paragraph.paragraph_format.left_indent = Cm(0.45)
            paragraph.paragraph_format.space_before = Pt(3)
            paragraph.paragraph_format.space_after = Pt(6)
            _add_inline(paragraph, " ".join(quote_lines))
            for run in paragraph.runs:
                run.italic = True
                run.font.color.rgb = MUTED
            continue

        if stripped.startswith("|"):
            flush_paragraph()
            rows: list[list[str]] = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                table_line = lines[index].strip()
                cells = [cell.strip() for cell in table_line.strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells):
                    rows.append(cells)
                index += 1
            _add_table(doc, rows)
            continue

        if stripped == "---":
            flush_paragraph()
            paragraph = doc.add_paragraph()
            ppr = paragraph._p.get_or_add_pPr()
            borders = OxmlElement("w:pBdr")
            bottom = OxmlElement("w:bottom")
            bottom.set(qn("w:val"), "single")
            bottom.set(qn("w:sz"), "4")
            bottom.set(qn("w:space"), "1")
            bottom.set(qn("w:color"), "C9D3CE")
            borders.append(bottom)
            ppr.append(borders)
            index += 1
            continue

        if stripped.startswith("- "):
            flush_paragraph()
            paragraph = doc.add_paragraph(style="List Bullet")
            _add_inline(paragraph, stripped[2:].strip())
            index += 1
            continue

        numbered = re.match(r"^(\d+)\.\s+(.*)$", stripped)
        if numbered:
            flush_paragraph()
            paragraph = doc.add_paragraph()
            paragraph.paragraph_format.left_indent = Cm(0.7)
            paragraph.paragraph_format.first_line_indent = Cm(-0.5)
            paragraph.paragraph_format.space_after = Pt(2)
            paragraph.add_run(f"{numbered.group(1)}. ")
            _add_inline(paragraph, numbered.group(2).strip())
            index += 1
            continue

        paragraph_buffer.append(stripped)
        index += 1

    flush_paragraph()
    docx_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(docx_path)
    return docx_path


def build(
    markdown_path: Path = DEFAULT_MD,
    docx_path: Path = DEFAULT_DOCX,
    pdf_path: Path = DEFAULT_PDF,
    make_pdf: bool = True,
) -> tuple[Path, Path | None]:
    """Build the Word file and, optionally, the PDF; return both paths."""
    docx_path = build_docx(markdown_path, docx_path)
    if not make_pdf:
        return docx_path, None
    from src.reporting.pdf_export import export_pdf  # noqa: PLC0415 - optional backend

    pages = export_pdf(docx_path, pdf_path)
    print(f"[tutorial] PDF written: {pdf_path} ({pages} pages)")
    return docx_path, pdf_path


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--md", type=Path, default=DEFAULT_MD)
    parser.add_argument("--docx", type=Path, default=DEFAULT_DOCX)
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PDF)
    parser.add_argument("--no-pdf", action="store_true", help="skip the Word/PDF export")
    args = parser.parse_args()

    if not args.md.exists():
        print(f"[tutorial] missing source: {args.md}")
        return 2
    docx_path, pdf_path = build(args.md, args.docx, args.pdf, make_pdf=not args.no_pdf)
    print(f"[tutorial] Word written: {docx_path}")
    if pdf_path is None:
        print("[tutorial] PDF skipped (--no-pdf)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
