"""Build the v0.6 English manuscript from the v0.5 file.

File:     scripts/patch_manuscript_v06.py
Author:   Group12A2 DSW Team
Purpose:  Apply the agreed layout fixes to the English manuscript: start the
          reference list and Appendix A on fresh pages, fold in the three new
          figures supplied by the teammate (5.5, A1, B1) with their captions,
          add in-text pointers to them, restore the unbolded body paragraphs
          that were accidentally set bold, and rework every table so that the
          fixed 6.26-inch text block is used without the justified-cell gaps.
Module:   manuscript / layout

Revision History:
  2026-12-05  initial version; produces outputs/manuscript/Group12A2_Final_EN_v0.6.docx.
"""

from __future__ import annotations

import sys
from pathlib import Path

import docx
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Emu, Pt, Twips

ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT = ROOT / "outputs" / "manuscript"
SRC = MANUSCRIPT / "Group12A2_Final_EN_v0.5.docx"
DST = MANUSCRIPT / "Group12A2_Final_EN_v0.6.docx"
MATE = Path(
    r"C:\Users\Administrator\Documents\xwechat_files"
    r"\wxid_mpvdawddv4gt22_17d3\msg\file\2026-12\Disclosure Risk Manuscript v0.5.docx"
)
FIG_DIR = ROOT / "outputs" / "work" / "v06_figs"

TABLE_WIDTH_TWIPS = 9012
CELL_FONT_PT = 9


def _set_cell_margins(table: docx.table.Table) -> None:
    """Install tight left/right cell margins so 9-pt text is not squeezed."""
    tbl_pr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, width in (("left", 85), ("right", 85), ("top", 15), ("bottom", 15)):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), str(width))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    existing = tbl_pr.find(qn("w:tblCellMar"))
    if existing is not None:
        tbl_pr.remove(existing)
    tbl_pr.append(mar)


def _text_widths(table: docx.table.Table) -> list[float]:
    """Return per-column widths in inches: no token breaks, no orphan gaps."""
    n = len(table.columns)
    token = [0.0] * n       # longest word in a data cell
    head_token = [0.0] * n  # longest word in the header row (bold, wider)
    longest_cell = [0] * n  # whole-cell length, used to avoid wraps
    average = [0.0] * n
    counts = [0] * n
    for r_idx, row in enumerate(table.rows):
        cells = row.cells
        if len(cells) != n:
            continue
        for j, cell in enumerate(cells):
            text = cell.text.strip()
            if not text:
                continue
            counts[j] += 1
            average[j] += len(text)
            longest_cell[j] = max(longest_cell[j], len(text))
            widest = max(len(tok) for tok in text.split()) if text.split() else 0
            if r_idx == 0:
                head_token[j] = max(head_token[j], widest)
            else:
                token[j] = max(token[j], widest)
    for j in range(n):
        if counts[j]:
            average[j] /= counts[j]

    char = 0.056
    pad = 0.11
    base = []
    for j in range(n):
        need = max(token[j] * char + pad, head_token[j] * 0.061 + 0.11, 0.45)
        if 0 < longest_cell[j] <= 24:
            need = max(need, min(longest_cell[j] * 0.056 + 0.11, 1.45))
        base.append(need)

    total = TABLE_WIDTH_TWIPS / 1440.0
    if sum(base) <= total:
        extra = total - sum(base)
        weights = [1.0 if longest_cell[j] > 24 else 0.25 for j in range(n)]
        scale = sum(weights)
        return [base[j] + extra * weights[j] / scale for j in range(n)]

    # Overfull: take the slack back from the wrapping (long-text) columns first.
    floors = [max(token[j] * char + pad, 0.45) for j in range(n)]
    widths = base[:]
    for _ in range(80):
        over = sum(widths) - total
        if over <= 1e-6:
            break
        slack = [
            max(widths[j] - floors[j], 1e-6)
            if longest_cell[j] > 24
            else max(widths[j] - floors[j], 1e-6) * 0.25
            for j in range(n)
        ]
        if sum(slack) <= 1e-6:
            slack = [max(widths[j] - floors[j], 1e-6) for j in range(n)]
        scale = sum(slack)
        widths = [max(floors[j], widths[j] - over * slack[j] / scale) for j in range(n)]
    return widths


def _is_numberish(text: str) -> bool:
    """True for plain numbers such as 0.787, 16,408 or +0.007 [-0.002, +0.016]."""
    body = text.strip()
    if body in {"-", "\u2013", "\u2212"}:
        return True
    if body.endswith("%"):
        return False
    if "[" in body:
        body = body.split("[")[0].strip()
    body = body.replace(",", "").lstrip("+")
    try:
        float(body)
    except ValueError:
        return False
    return True


def _numeric_columns(table: docx.table.Table) -> list[bool]:
    """Flag columns whose data rows are almost entirely numeric values."""
    n = len(table.columns)
    hits = [0] * n
    seen = [0] * n
    for r_idx, row in enumerate(table.rows):
        if r_idx == 0:
            continue
        for j, cell in enumerate(row.cells[:n]):
            text = cell.text.strip()
            if not text:
                continue
            seen[j] += 1
            if _is_numberish(text):
                hits[j] += 1
    return [seen[j] >= 3 and hits[j] / seen[j] >= 0.8 for j in range(n)]


def restyle_table(table: docx.table.Table) -> None:
    """Force one fixed layout: full width, 9-pt text, no justified gaps."""
    n = len(table.columns)
    widths = _text_widths(table)
    numeric = _numeric_columns(table)
    twips = [int(round(w * 1440)) for w in widths]
    twips[-1] = TABLE_WIDTH_TWIPS - sum(twips[:-1])

    tbl_pr = table._tbl.tblPr
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    for tag in ("w:tblW", "w:tblLayout", "w:tblInd"):
        for el in tbl_pr.findall(qn(tag)):
            tbl_pr.remove(el)
    tbl_w = OxmlElement("w:tblW")
    tbl_w.set(qn("w:w"), str(TABLE_WIDTH_TWIPS))
    tbl_w.set(qn("w:type"), "dxa")
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    ind = OxmlElement("w:tblInd")
    ind.set(qn("w:w"), "0")
    ind.set(qn("w:type"), "dxa")
    tbl_pr.append(tbl_w)
    tbl_pr.append(layout)
    tbl_pr.append(ind)

    grid = table._tbl.find(qn("w:tblGrid"))
    if grid is not None:
        for child in list(grid):
            grid.remove(child)
        for width in twips:
            col = OxmlElement("w:gridCol")
            col.set(qn("w:w"), str(width))
            grid.append(col)

    _set_cell_margins(table)

    for r_idx, row in enumerate(table.rows):
        tr_pr = row._tr.get_or_add_trPr()
        for tag in ("w:cantSplit",):
            if tr_pr.find(qn(tag)) is None:
                tr_pr.append(OxmlElement(tag))
        if r_idx == 0 and tr_pr.find(qn("w:tblHeader")) is None:
            tr_pr.append(OxmlElement("w:tblHeader"))

        last_row = r_idx == len(table.rows) - 1
        cells = row.cells
        is_panel = bool(cells) and cells[0].text.strip().startswith("Panel ")
        is_header = r_idx == 0 or is_panel
        for j, cell in enumerate(cells):
            if j < len(twips):
                cell.width = Twips(twips[j])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            for para in cell.paragraphs:
                if is_header:
                    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                elif j < len(numeric) and numeric[j]:
                    para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                else:
                    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
                fmt = para.paragraph_format
                fmt.space_before = Pt(0)
                fmt.space_after = Pt(0)
                fmt.line_spacing = 1.0
                if not last_row:
                    fmt.keep_with_next = True
                for run in para.runs:
                    run.font.size = Pt(CELL_FONT_PT)
                    if is_header:
                        run.font.bold = True


def _fmt_para(para, *, align=None, size=None, bold=None, italic=None,
              before=None, after=None, keep_with_next=None) -> None:
    if align is not None:
        para.alignment = align
    fmt = para.paragraph_format
    if before is not None:
        fmt.space_before = Pt(before)
    if after is not None:
        fmt.space_after = Pt(after)
    if keep_with_next is not None:
        fmt.keep_with_next = keep_with_next
    for run in para.runs:
        if size is not None:
            run.font.size = Pt(size)
        if bold is not None:
            run.font.bold = bold
        if italic is not None:
            run.font.italic = italic


def _next_is_table(para) -> bool:
    sib = para._p.getnext()
    return sib is not None and sib.tag == qn("w:tbl")


def normalise_captions(doc: docx.Document) -> None:
    """Give table captions, figure captions and notes one consistent look."""
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue
        if text.startswith("Table ") and _next_is_table(para):
            _fmt_para(para, align=WD_ALIGN_PARAGRAPH.LEFT, size=10, bold=True,
                      italic=False, before=8, after=3, keep_with_next=True)
        elif text.startswith("Figure "):
            _fmt_para(para, align=WD_ALIGN_PARAGRAPH.CENTER, size=10, bold=True,
                      italic=False, before=6, after=3, keep_with_next=True)
        elif text.startswith("Note:"):
            _fmt_para(para, align=WD_ALIGN_PARAGRAPH.LEFT, size=9, bold=False,
                      italic=True, before=0, after=6, keep_with_next=False)


def unbold_buggy_paragraphs(doc: docx.Document) -> None:
    """Undo the two body paragraphs that inherited a bold run by mistake."""
    prefixes = (
        "Table 5.3 asks the complementary supervised question",
        "Table B3 summarises the two specifications",
    )
    for para in doc.paragraphs:
        if para.text.startswith(prefixes):
            for run in para.runs:
                run.font.bold = None


def add_cross_references(doc: docx.Document) -> None:
    """Add the three parenthetical figure pointers at existing sentence ends."""
    edits = (
        ("not merely on how many.", "not merely on how many (Figure B1)."),
        (
            "indistinguishable from the full non-financial frame.",
            "indistinguishable from the full non-financial frame (Figure A1).",
        ),
        ("Both intervals include zero.", "Both intervals include zero (Figure 5.5)."),
    )
    pending = list(edits)
    for para in doc.paragraphs:
        for run in para.runs:
            for old, new in list(pending):
                if old in run.text:
                    run.text = run.text.replace(old, new)
                    pending.remove((old, new))
    if pending:
        raise SystemExit(f"cross-reference anchors not found: {pending}")


def extract_mate_figures() -> dict[str, tuple[bytes, int, int]]:
    """Pull the 5.5 / A1 / B1 bitmaps and their displayed extents from the peer file."""
    from docx.text.paragraph import Paragraph

    mate = docx.Document(str(MATE))
    found: dict[str, tuple[bytes, int, int]] = {}
    pending: list[tuple[bytes, int, int]] = []
    for child in mate.element.body.iterchildren():
        if child.tag == qn("w:tbl"):
            pending = []
            continue
        if child.tag != qn("w:p"):
            continue
        para = Paragraph(child, mate)
        blips = child.findall(".//" + qn("a:blip"))
        if blips:
            extent = child.find(".//" + qn("wp:extent"))
            cx = int(extent.get("cx")) if extent is not None else 0
            cy = int(extent.get("cy")) if extent is not None else 0
            for blip in blips:
                rid = blip.get(qn("r:embed"))
                part = mate.part.related_parts[rid]
                pending.append((part.blob, cx, cy))
            continue
        text = para.text.strip()
        if text.startswith("Figure ") and pending:
            key = text.split(". ", 1)[0].strip()
            for blob, cx, cy in pending:
                found.setdefault(key, (blob, cx, cy))
            pending = []
    missing = [
        k for k in ("Figure 5.5", "Figure A1", "Figure B1") if k not in found
    ]
    if missing:
        raise SystemExit(f"missing teammate figures: {missing}")
    return found


def insert_figure(after_element, doc: docx.Document, key: str, spec) -> None:
    """Insert picture, caption and note right after ``after_element``."""
    blob, cx, cy = spec
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    png = FIG_DIR / (key.replace(" ", "_").replace(".", "_") + ".png")
    png.write_bytes(blob)

    picture = doc.add_paragraph()
    picture.alignment = WD_ALIGN_PARAGRAPH.CENTER
    picture.paragraph_format.space_before = Pt(6)
    picture.paragraph_format.space_after = Pt(2)
    picture.paragraph_format.keep_with_next = True
    picture.add_run().add_picture(str(png), width=Emu(cx), height=Emu(cy))
    after_element.addnext(picture._p)

    para = doc.add_paragraph()
    picture._p.addnext(para._p)
    para.add_run(CAPTIONS[key])
    _fmt_para(para, align=WD_ALIGN_PARAGRAPH.CENTER, size=10, bold=True,
              italic=False, before=0, after=3, keep_with_next=True)

    note = doc.add_paragraph()
    para._p.addnext(note._p)
    note.add_run(NOTES[key])
    _fmt_para(note, align=WD_ALIGN_PARAGRAPH.LEFT, size=9, bold=False,
              italic=True, before=0, after=6, keep_with_next=False)


CAPTIONS = {
    "Figure 5.5": "Figure 5.5. Supervised AUC increment from adding the text block.",
    "Figure A1": "Figure A1. Branch-experiment AUC across sample frames and outcome labels.",
    "Figure B1": "Figure B1. Enrichment by review threshold under both Beneish definitions.",
}
NOTES = {
    "Figure 5.5": (
        "Note: data of Table 5.3; violation intervals as reported in Table B4 "
        "(calendar-year t+1)."
    ),
    "Figure A1": (
        "Note: data of Table A1. \u201cAll\u201d denotes all non-financial industries."
    ),
    "Figure B1": "Note: data of Table B2. The dashed line marks the sample-wide rate.",
}


def page_break_before(doc: docx.Document, headings: tuple[str, ...]) -> None:
    seen = set()
    for para in doc.paragraphs:
        if para.text.strip() in headings:
            para.paragraph_format.page_break_before = True
            seen.add(para.text.strip())
    missing = [h for h in headings if h not in seen]
    if missing:
        raise SystemExit(f"headings not found: {missing}")


def flush_left_references(doc: docx.Document) -> None:
    """APA 7 references are flush left; justified entries open huge word gaps."""
    inside = False
    for para in doc.paragraphs:
        text = para.text.strip()
        if text == "References":
            inside = True
        elif text.startswith("Appendix A. Branch Experiments"):
            inside = False
        if inside:
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT


def main() -> int:
    doc = docx.Document(str(SRC))

    unbold_buggy_paragraphs(doc)
    add_cross_references(doc)
    page_break_before(doc, ("References", "Appendix A. Branch Experiments"))
    normalise_captions(doc)
    flush_left_references(doc)

    specs = extract_mate_figures()
    tables = doc.tables
    if len(tables) < 6:
        raise SystemExit(f"expected at least six tables, found {len(tables)}")
    insert_figure(tables[2]._tbl, doc, "Figure 5.5", specs["Figure 5.5"])
    insert_figure(tables[3]._tbl, doc, "Figure A1", specs["Figure A1"])
    insert_figure(tables[5]._tbl, doc, "Figure B1", specs["Figure B1"])

    for table in doc.tables:
        restyle_table(table)

    doc.core_properties.title = doc.core_properties.title or ""
    doc.save(str(DST))
    print(f"saved {DST} ({DST.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
