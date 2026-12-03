"""Programmatic XML & styling validator for all 15 SaparTravel Word reports."""

from __future__ import annotations

from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_LINE_SPACING
from docx.oxml.ns import qn


ROOT = Path(__file__).resolve().parent.parent
REPORTS_DIR = ROOT / "docs" / "word_reports"


def _is_empty_paragraph(p_el) -> bool:
    # A paragraph is blank if it has no drawings/pics and stripped text == ""
    if p_el.tag != qn("w:p"):
        return False
    if p_el.findall(f".//{qn('w:drawing')}") or p_el.findall(f".//{qn('w:pict')}"):
        return False
    texts = [t.text or "" for t in p_el.findall(f".//{qn('w:t')}")]
    return "".join(texts).strip() == ""


def _has_image(p_el) -> bool:
    return p_el.tag == qn("w:p") and (
        len(p_el.findall(f".//{qn('w:drawing')}")) > 0 or len(p_el.findall(f".//{qn('w:pict')}")) > 0
    )


FORBIDDEN_SHORTCUTS = (
    "выдержка из",
    "остальное в файле",
    "полный реестр из 20 рисков — в",
)


def _doc_word_count(doc: Document) -> int:
    body_words = sum(len(p.text.split()) for p in doc.paragraphs)
    table_words = sum(len(c.text.split()) for t in doc.tables for row in t.rows for c in row.cells)
    return body_words + table_words


def _full_text(doc: Document) -> str:
    parts = [p.text for p in doc.paragraphs]
    parts.extend(c.text for t in doc.tables for row in t.rows for c in row.cells)
    return "\n".join(parts)


def validate_docx(path: Path, *, min_words: int = 1800, require_42_features: bool = False) -> tuple[list[str], int]:
    errors: list[str] = []

    with ZipFile(path, "r") as zf:
        doc_xml = zf.read("word/document.xml").decode("utf-8")
        if "<w:hyperlink" in doc_xml:
            errors.append("Found forbidden <w:hyperlink> element")
        if "TOC" in doc_xml and ("instrText" in doc_xml and " TOC " in doc_xml):
            errors.append("Found forbidden TOC field")
        if "PAGEREF" in doc_xml:
            errors.append("Found forbidden PAGEREF field")

    doc = Document(path)
    words = _doc_word_count(doc)
    if words < min_words:
        errors.append(f"Word count {words} is below minimum {min_words}")

    full_txt = _full_text(doc)
    low_txt = full_txt.lower()
    for phrase in FORBIDDEN_SHORTCUTS:
        if phrase in low_txt:
            errors.append(f"Found forbidden shortcut phrase: {phrase!r}")

    if require_42_features:
        if "UNIQ-42" not in full_txt or "ST-01" not in full_txt:
            errors.append("Missing complete 42-feature registry markers (ST-01..UNIQ-42)")
        has_42_table = any(len(t.rows) >= 43 for t in doc.tables)
        if not has_42_table:
            errors.append("Missing 42-row feature registry table")

    # Check sequential table captions ("Таблица N — ...")
    cap_nums = []
    for p in doc.paragraphs:
        m = re.match(r"^Таблица\s+(\d+)\s+—", p.text.strip())
        if m:
            cap_nums.append(int(m.group(1)))
    expected_nums = list(range(1, len(cap_nums) + 1))
    if cap_nums != expected_nums:
        errors.append(f"Non-sequential table captions: found {cap_nums}, expected {expected_nums}")

    # Check non-table paragraphs: 14pt Times New Roman, single spacing
    for idx, p in enumerate(doc.paragraphs):
        if p.paragraph_format.line_spacing_rule != WD_LINE_SPACING.SINGLE or (
            p.paragraph_format.line_spacing not in (None, 1.0)
        ):
            errors.append(f"Body paragraph {idx} does not use single line spacing")
        for run in p.runs:
            # Skip picture-only runs
            if run._r.findall(f".//{qn('w:drawing')}"):
                continue
            if run.font.name != "Times New Roman":
                errors.append(f"Body paragraph {idx} run font is {run.font.name!r}, expected 'Times New Roman'")
                break
            if run.font.size is not None and round(run.font.size.pt, 1) != 14.0:
                errors.append(f"Body paragraph {idx} run size is {run.font.size.pt}pt, expected 14pt")
                break

    # Check tables: 12pt Times New Roman, single spacing
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c_idx, cell in enumerate(row.cells):
                for p in cell.paragraphs:
                    if p.paragraph_format.line_spacing_rule != WD_LINE_SPACING.SINGLE or (
                        p.paragraph_format.line_spacing not in (None, 1.0)
                    ):
                        errors.append(f"Table {t_idx} R{r_idx}C{c_idx} not single-spaced")
                    for run in p.runs:
                        if run.font.name != "Times New Roman":
                            errors.append(f"Table {t_idx} R{r_idx}C{c_idx} font is {run.font.name!r}")
                            break
                        if run.font.size is not None and round(run.font.size.pt, 1) != 12.0:
                            errors.append(f"Table {t_idx} R{r_idx}C{c_idx} size is {run.font.size.pt}pt, expected 12pt")
                            break

    # Check blank paragraph before and after every <w:tbl> and every image block
    body = doc.element.body
    children = [el for el in body if el.tag in (qn("w:p"), qn("w:tbl"))]
    for i, el in enumerate(children):
        if el.tag == qn("w:tbl"):
            if i == 0 or not _is_empty_paragraph(children[i - 1]):
                errors.append(f"Table at body index {i} is missing blank line BEFORE it")
            if i == len(children) - 1 or not _is_empty_paragraph(children[i + 1]):
                errors.append(f"Table at body index {i} is missing blank line AFTER it")
        elif _has_image(el):
            if i == 0 or not _is_empty_paragraph(children[i - 1]):
                errors.append(f"Image at body index {i} is missing blank line BEFORE it")
            # Caption paragraph follows image, then blank paragraph follows caption
            has_blank_after = (
                (i + 1 < len(children) and _is_empty_paragraph(children[i + 1]))
                or (i + 2 < len(children) and _is_empty_paragraph(children[i + 2]))
            )
            if not has_blank_after:
                errors.append(f"Image block at body index {i} is missing blank line AFTER it")

    return errors, words


def main() -> None:
    files = sorted(REPORTS_DIR.glob("ЛЗ_*.docx"))
    print(f"Found {len(files)} Word reports in {REPORTS_DIR.relative_to(ROOT)}")
    if len(files) != 15:
        print(f"ERROR: Expected 15 .docx files, found {len(files)}")
        sys.exit(1)

    total_errors = 0
    for f in files:
        need_42 = f.name.startswith(("ЛЗ_04_", "ЛЗ_05_", "ЛЗ_15_"))
        errs, words = validate_docx(f, min_words=1800, require_42_features=need_42)
        doc = Document(f)
        print(f"  {f.name}: words={words}, tables={len(doc.tables)}, paragraphs={len(doc.paragraphs)}, errors={len(errs)}")
        for e in errs[:10]:
            print("    ERROR:", e)
        total_errors += len(errs)

    extra = ROOT / "docs" / "FULL_42_FEATURES_LIST.docx"
    if not extra.exists():
        print(f"ERROR: Missing standalone registry {extra}")
        total_errors += 1
    else:
        errs, words = validate_docx(extra, min_words=900, require_42_features=True)
        doc = Document(extra)
        print(f"  {extra.name}: words={words}, tables={len(doc.tables)}, paragraphs={len(doc.paragraphs)}, errors={len(errs)}")
        for e in errs[:10]:
            print("    ERROR:", e)
        total_errors += len(errs)

    if total_errors > 0:
        print(f"FAILED with {total_errors} validation errors.")
        sys.exit(1)
    print("ALL 15 WORD REPORTS + FULL_42_FEATURES_LIST.docx PASSED ALL FORMATTING & DEPTH CHECKS!")


if __name__ == "__main__":
    main()
