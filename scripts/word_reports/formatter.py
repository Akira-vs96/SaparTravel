"""Strict unified DOCX formatter for SaparTravel LZ 01 - LZ 15 reports.

Formatting specification (strictly enforced):
- Page: A4 (21.0 x 29.7 cm), margins Left 3.0 cm, Right 1.5 cm, Top 2.0 cm, Bottom 2.0 cm.
- Font: Times New Roman throughout.
- Body text, lists, headings, captions: 14 pt, single line spacing (1.0), 0 pt before/after.
- Tables: 12 pt Times New Roman, single line spacing (1.0), 0 pt before/after, thin borders.
- Blank line discipline: 1 empty paragraph immediately before and after every table and image block.
- Prohibitions: NO <w:hyperlink> elements, NO Table of Contents (TOC) fields.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Sequence

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor


BLACK = RGBColor(0, 0, 0)
CONTENT_WIDTH_CM = 16.5  # 21.0 - 3.0 - 1.5


def _style_run(run, *, size_pt: int = 14, bold: bool = False, italic: bool = False) -> None:
    run.font.name = "Times New Roman"
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = BLACK
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
        r_fonts.set(qn(f"w:{attr}"), "Times New Roman")


def _configure_paragraph(
    p,
    *,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    first_line_cm: float = 1.25,
    left_indent_cm: float = 0.0,
    keep_with_next: bool = False,
) -> None:
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.line_spacing = 1.0
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.alignment = align
    pf.first_line_indent = Cm(first_line_cm)
    pf.left_indent = Cm(left_indent_cm)
    pf.keep_with_next = keep_with_next


def _add_page_number_footer(section) -> None:
    footer = section.footer
    p = footer.paragraphs[0]
    _configure_paragraph(p, align=WD_ALIGN_PARAGRAPH.CENTER, first_line_cm=0.0)
    r1 = p.add_run("Стр. ")
    _style_run(r1, size_pt=12)

    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")

    r_pg = p.add_run()
    _style_run(r_pg, size_pt=12)
    r_pg._r.append(fld_begin)
    r_pg._r.append(instr)
    r_pg._r.append(fld_sep)
    r_pg._r.append(fld_end)


def create_report_doc() -> Document:
    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(1.5)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(14)
    normal.font.color.rgb = BLACK
    normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    normal.paragraph_format.line_spacing = 1.0
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)

    _add_page_number_footer(section)
    return doc


def add_blank_line(doc: Document, *, size_pt: int = 14) -> None:
    p = doc.add_paragraph()
    _configure_paragraph(p, align=WD_ALIGN_PARAGRAPH.LEFT, first_line_cm=0.0)
    r = p.add_run("")
    _style_run(r, size_pt=size_pt)


def add_title_block(
    doc: Document,
    *,
    lab_number: int,
    title: str,
    subtitle: str,
    meta_rows: Sequence[tuple[str, str]],
) -> None:
    p_univ = doc.add_paragraph()
    _configure_paragraph(p_univ, align=WD_ALIGN_PARAGRAPH.CENTER, first_line_cm=0.0)
    _style_run(p_univ.add_run("Дисциплина: Управление ИТ-проектами · Программный проект SaparTravel"), size_pt=14, bold=True)

    add_blank_line(doc)

    p_lab = doc.add_paragraph()
    _configure_paragraph(p_lab, align=WD_ALIGN_PARAGRAPH.CENTER, first_line_cm=0.0)
    _style_run(p_lab.add_run(f"ОТЧЁТ ПО ЛАБОРАТОРНОМУ ЗАНЯТИЮ № {lab_number:02d}"), size_pt=14, bold=True)

    p_title = doc.add_paragraph()
    _configure_paragraph(p_title, align=WD_ALIGN_PARAGRAPH.CENTER, first_line_cm=0.0)
    _style_run(p_title.add_run(title), size_pt=14, bold=True)

    p_sub = doc.add_paragraph()
    _configure_paragraph(p_sub, align=WD_ALIGN_PARAGRAPH.CENTER, first_line_cm=0.0)
    _style_run(p_sub.add_run(subtitle), size_pt=14, italic=True)

    add_table(
        doc,
        headers=["Параметр отчёта", "Значение"],
        rows=[[k, v] for k, v in meta_rows],
        col_widths_cm=[5.5, 11.0],
        caption=None,
    )


def add_heading(doc: Document, text: str, *, level: int = 1, blank_before: bool = True) -> None:
    if blank_before:
        add_blank_line(doc)
    p = doc.add_paragraph()
    _configure_paragraph(
        p,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        first_line_cm=0.0,
        keep_with_next=True,
    )
    _style_run(p.add_run(text), size_pt=14, bold=True)


def add_paragraph(doc: Document, text: str, *, bold_prefix: str | None = None, first_line_cm: float = 1.25) -> None:
    p = doc.add_paragraph()
    _configure_paragraph(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_line_cm=first_line_cm)
    if bold_prefix:
        _style_run(p.add_run(bold_prefix), size_pt=14, bold=True)
    _style_run(p.add_run(text), size_pt=14, bold=False)


def add_bullets(doc: Document, items: Iterable[str | tuple[str, str]], *, numbered: bool = False) -> None:
    for idx, item in enumerate(items, start=1):
        p = doc.add_paragraph()
        _configure_paragraph(
            p,
            align=WD_ALIGN_PARAGRAPH.JUSTIFY,
            first_line_cm=0.0,
            left_indent_cm=0.75,
        )
        prefix = f"{idx}. " if numbered else "• "
        _style_run(p.add_run(prefix), size_pt=14, bold=numbered)
        if isinstance(item, tuple):
            lead, body = item
            _style_run(p.add_run(lead), size_pt=14, bold=True)
            _style_run(p.add_run(body), size_pt=14, bold=False)
        else:
            _style_run(p.add_run(item), size_pt=14, bold=False)


def add_table(
    doc: Document,
    *,
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    col_widths_cm: Sequence[float] | None = None,
    caption: str | None = None,
) -> None:
    if caption:
        p_cap = doc.add_paragraph()
        _configure_paragraph(p_cap, align=WD_ALIGN_PARAGRAPH.LEFT, first_line_cm=0.0, keep_with_next=True)
        _style_run(p_cap.add_run(caption), size_pt=14, bold=True)

    # Mandatory blank paragraph directly before every table
    add_blank_line(doc)

    num_cols = len(headers)
    if col_widths_cm is None:
        w = round(CONTENT_WIDTH_CM / num_cols, 2)
        col_widths_cm = [w] * num_cols

    table = doc.add_table(rows=len(rows) + 1, cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Grid borders
    tbl_pr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="475569"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="475569"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="475569"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="475569"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="94A3B8"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="94A3B8"/>'
        '</w:tblBorders>'
    )
    tbl_pr.append(borders)

    all_rows = [headers] + list(rows)
    for r_idx, row_values in enumerate(all_rows):
        row = table.rows[r_idx]
        tr_pr = row._tr.get_or_add_trPr()
        tr_pr.append(OxmlElement("w:cantSplit"))
        if r_idx == 0:
            tr_pr.append(OxmlElement("w:tblHeader"))

        for c_idx, val in enumerate(row_values):
            cell = row.cells[c_idx]
            cell.width = Cm(col_widths_cm[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

            # Cell padding
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_mar = parse_xml(
                f'<w:tcMar {nsdecls("w")}>'
                '<w:top w:w="60" w:type="dxa"/>'
                '<w:left w:w="90" w:type="dxa"/>'
                '<w:bottom w:w="60" w:type="dxa"/>'
                '<w:right w:w="90" w:type="dxa"/>'
                '</w:tcMar>'
            )
            tc_pr.append(tc_mar)
            if r_idx == 0:
                shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="E2E8F0"/>')
                tc_pr.append(shd)
            elif r_idx % 2 == 0:
                shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>')
                tc_pr.append(shd)

            p = cell.paragraphs[0]
            _configure_paragraph(p, align=WD_ALIGN_PARAGRAPH.LEFT, first_line_cm=0.0)
            _style_run(p.add_run(str(val)), size_pt=12, bold=(r_idx == 0))

    # Mandatory blank paragraph directly after every table
    add_blank_line(doc)


def add_figure(
    doc: Document,
    *,
    image_path: Path,
    caption: str,
    width_cm: float = 15.8,
) -> None:
    if not image_path.exists():
        raise FileNotFoundError(f"Missing report image: {image_path}")

    # Mandatory blank paragraph before image
    add_blank_line(doc)

    p_img = doc.add_paragraph()
    _configure_paragraph(p_img, align=WD_ALIGN_PARAGRAPH.CENTER, first_line_cm=0.0, keep_with_next=True)
    run_img = p_img.add_run()
    run_img.add_picture(str(image_path), width=Cm(width_cm))

    p_cap = doc.add_paragraph()
    _configure_paragraph(p_cap, align=WD_ALIGN_PARAGRAPH.CENTER, first_line_cm=0.0)
    _style_run(p_cap.add_run(caption), size_pt=14, italic=True)

    # Mandatory blank paragraph after image block
    add_blank_line(doc)
