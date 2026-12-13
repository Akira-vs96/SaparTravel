"""Builds report/artifact_checklist.xlsx from ARTIFACT_ROWS in build_report.js."""
import json, re, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
ROOT = pathlib.Path(__file__).resolve().parents[2]
js = (ROOT / "report/tools/build_report.js").read_text()
block = js.split("const ARTIFACT_ROWS = [")[1].split("];")[0]
rows = [json.loads(m) for m in re.findall(r"\[[^\[\]]+\]", block)]
figs = json.loads((ROOT / "report/data/report_figures.json").read_text())
wb = Workbook(); ws = wb.active; ws.title = "Артефактілер"
hdr = ["ЗЖ", "Артефакт", "Мәртебе", "Дәлел / орны"]
fills = {"Дайын": "E2EFDA", "Ішінара орындалған": "FFF2CC", "Жоқ": "F8CBAD", "Тексеру мүмкін емес": "DDEBF7"}
thin = Side(style="thin", color="999999"); b = Border(top=thin, bottom=thin, left=thin, right=thin)
ws.append(hdr)
for r in rows: ws.append([int(r[0]), r[1], r[2], r[3]])
for c in ws[1]: c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="D9E2F3")
for row in ws.iter_rows():
    for c in row: c.border = b; c.alignment = Alignment(wrap_text=True, vertical="top")
    if row[0].row > 1: row[2].fill = PatternFill("solid", fgColor=fills.get(row[2].value, "FFFFFF"))
for col, w in zip("ABCD", [6, 42, 22, 70]): ws.column_dimensions[col].width = w
ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
s = wb.create_sheet("Жиынтық")
s.append(["ЗЖ", "Дайын", "Ішінара орындалған", "Жоқ", "Тексеру мүмкін емес", "Барлығы"])
for lab in range(1, 16):
    n = ws.max_row
    s.append([lab] + [f'=COUNTIFS(Артефактілер!$A$2:$A${n},{lab},Артефактілер!$C$2:$C${n},"{st}")' for st in fills] + [f"=SUM(B{lab+1}:E{lab+1})"])
s.append(["Барлығы"] + [f"=SUM({c}2:{c}16)" for c in "BCDEF"])
for c in s[1]: c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="D9E2F3")
for c in s[17]: c.font = Font(bold=True)
for col in "ABCDEF": s.column_dimensions[col].width = 20
p = wb.create_sheet("Скриншот орындары")
p.append(["Сурет", "Атауы", "Бөлім", "Қажетті материал", "Қайдан алу", "Неге жоқ"])
for x in figs["placeholders"]: p.append([f'{x["n"]}-сурет', x["title"], x["section"], x["need"], x["where"], x["reason"]])
f = wb.create_sheet("Есептегі суреттер")
f.append(["Сурет", "Атауы", "Файл (screenshots/)"])
for x in figs["figures"]: f.append([f'{x["n"]}-сурет', x["title"], x["rel"]])
for sh in (p, f):
    for c in sh[1]: c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="D9E2F3")
    for col in "ABCDEF": sh.column_dimensions[col].width = 34
    for row in sh.iter_rows():
        for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
wb.save(ROOT / "report/artifact_checklist.xlsx")
from collections import Counter
print(len(rows), Counter(r[2] for r in rows))
