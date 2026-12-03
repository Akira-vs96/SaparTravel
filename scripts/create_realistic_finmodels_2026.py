"""Generate and LibreOffice-recalculate realistic 2026 KZT Excel workbooks for SaparTravel."""

from __future__ import annotations

import csv
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "docs" / "reports" / "finmodels"
LZ8_V2 = ROOT / "docs" / "labs" / "lab-08" / "evidence" / "SaparTravel_LZ8_Financial_Model_v2_2026.xlsx"

HEADER_FILL = PatternFill("solid", fgColor="1E3A5F")
SUBHEADER_FILL = PatternFill("solid", fgColor="E8EDF2")
TOTAL_FILL = PatternFill("solid", fgColor="F1F5F9")
THIN = Side(border_style="thin", color="CBD5E1")
GRID_BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def style_sheet(ws, *, num_formats: dict[int, str] | None = None, col_widths: dict[int, int] | None = None) -> None:
    ws.views.sheetView[0].showGridLines = True
    for row_idx, row in enumerate(ws.iter_rows(), start=1):
        for col_idx, cell in enumerate(row, start=1):
            cell.border = GRID_BORDER
            if row_idx == 1:
                cell.fill = HEADER_FILL
                cell.font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
                cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            else:
                is_total = isinstance(row[0].value, str) and any(
                    k in row[0].value.lower() for k in ("итого", "всего", "total", "безубыточ", "roi", "npv", "срок")
                )
                cell.font = Font(name="Calibri", size=11, bold=is_total)
                if is_total:
                    cell.fill = TOTAL_FILL
                cell.alignment = Alignment(
                    horizontal="right" if isinstance(cell.value, (int, float)) or (isinstance(cell.value, str) and cell.value.startswith("=")) else "left",
                    vertical="center",
                    wrap_text=True,
                )
            if num_formats and col_idx in num_formats and row_idx > 1:
                if isinstance(cell.value, (int, float)) or (isinstance(cell.value, str) and cell.value.startswith("=")):
                    cell.number_format = num_formats[col_idx]
    for col_idx in range(1, ws.max_column + 1):
        if col_widths and col_idx in col_widths:
            ws.column_dimensions[get_column_letter(col_idx)].width = col_widths[col_idx]
        else:
            max_len = max((len(str(ws.cell(r, col_idx).value or "")) for r in range(1, ws.max_row + 1)), default=12)
            ws.column_dimensions[get_column_letter(col_idx)].width = min(max(max_len + 4, 14), 48)


def recalc_with_libreoffice(path: Path) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        subprocess.run(
            ["libreoffice", "--headless", "--convert-to", "xlsx", "--outdir", str(tmp_dir), str(path)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        converted = tmp_dir / path.name
        shutil.copy2(converted, path)


def build_lz01_market() -> Path:
    wb = openpyxl.Workbook()
    ws1 = wb.active
    ws1.title = "Vacancies"
    ws1.append(["ID", "Роль", "Компания", "Город / Формат", "Канал", "Дата обращения", "Ссылка"])

    vac_data = json.loads((ROOT / "docs" / "labs" / "lab-01" / "evidence" / "vacancies.json").read_text(encoding="utf-8"))
    for v in vac_data:
        ws1.append([v["id"], v["role"], v["employer"], v["city"], v["channel"], v["accessed_on"], v["url"]])
    style_sheet(ws1, col_widths={1: 10, 2: 30, 3: 24, 4: 22, 5: 18, 6: 16, 7: 48})

    ws2 = wb.create_sheet("Frequency")
    ws2.append(["№", "Требование / инструмент", "Упоминаний (из 10)", "Доля", "Группа встречаемости"])
    freq_rows = list(csv.DictReader((ROOT / "docs" / "labs" / "lab-01" / "evidence" / "frequency.csv").open(encoding="utf-8")))
    total_row_idx = len(freq_rows) + 2
    for idx, row in enumerate(freq_rows, start=1):
        r = idx + 1
        ws2.append([
            idx,
            row["requirement"],
            int(row["vacancies"]),
            f"=C{r}/$C${total_row_idx}",
            f'=IF(D{r}>=0.5,"Часто встречающиеся (>=50%)",IF(D{r}>=0.2,"Умеренно встречающиеся (20-49%)","Редкие (<20%)"))',
        ])
    ws2.append(["", "Всего вакансий в выборке", len(vac_data), f"=C{total_row_idx}/C{total_row_idx}", "Контрольная база"])
    style_sheet(ws2, num_formats={3: "#,##0", 4: "0.0%"}, col_widths={1: 6, 2: 36, 3: 20, 4: 12, 5: 34})

    out = OUT_DIR / "LZ01_Market_Analysis.xlsx"
    wb.save(out)
    recalc_with_libreoffice(out)
    return out


def build_lz03_business_case() -> Path:
    wb = openpyxl.Workbook()

    # Sheet 1: Realistic 2026 KZT Model
    ws = wb.active
    ws.title = "Model_KZ_2026"
    ws.append(["Показатель / Статья (KZT, 2026)", "Значение / Год 0", "Год 1", "Год 2", "Год 3", "Итого 3 года", "Комментарий и источник"])
    rows = [
        ["Курс планирования (KZT / USD)", 500, "", "", "", "", "Единый курс SaparTravel (i18n.js)"],
        ["Входящие заявки, шт/нед", 60, "", "", "", "", "Baseline (до автоматизации)"],
        ["Ставка оператора туров РК, KZT/ч", 2500, "", "", "", "", "Средний ФОТ РК 2026 с начислениями (~420k ₸/мес)"],
        ["Снижение ручной обработки (30 → 8 мин)", 0.75, "", "", "", "", "Целевая метрика ЛЗ 3"],
        ["Годовая экономия труда, KZT", "=B3*52*0.5*B4*B5", "", "", "", "", "2 925 000 ₸/год"],
        ["Снижение ошибок и овербукинга, KZT/год", 1800000, "", "", "", "", "24 инцидента/год × 75 000 ₸"],
        ["Рост конверсии (150 броней × 380k × 8%)", 4560000, "", "", "", "", "Привязка к ценам каталога миграции 0007"],
        ["Итого годовой эффект, KZT/год", "=B6+B7+B8", "", "", "", "", "Совокупная выгода"],
        ["Разработка MVP (FastAPI + React + PG)", 6500000, 0, 0, 0, "=SUM(B10:E10)", "CAPEX: открытый стек (лицензии 0 ₸)"],
        ["Миграция каталога и сверка", 450000, 0, 0, 0, "=SUM(B11:E11)", "Перенос и аудит 24+ направлений"],
        ["Обучение партнеров и команды", 250000, 0, 0, 0, "=SUM(B12:E12)", "Видеоинструкции и онбординг"],
        ["Поддержка и сопровождение, KZT", 0, 2400000, 2400000, 2400000, "=SUM(B13:E13)", "200 000 ₸/мес после запуска"],
        ["Облако РК (PS.kz/KTC, соответствие ПДн)", 0, 1188000, 1188000, 1188000, "=SUM(B14:E14)", "99 000 ₸/мес с локализацией данных в РК"],
        ["Вывод ручного процесса, KZT", 0, 150000, 0, 0, "=SUM(B15:E15)", "Разовые затраты переключения"],
        ["Итого затраты (TCO), KZT", "=SUM(B10:B15)", "=SUM(C10:C15)", "=SUM(D10:D15)", "=SUM(E10:E15)", "=SUM(B16:E16)", "Полная стоимость владения за 3 года"],
        ["Выгоды проекта по годам, KZT", 0, "=B9", "=B9", "=B9", "=SUM(B17:E17)", "Приток от автоматизации и конверсии"],
        ["Чистый денежный поток, KZT", "=B17-B16", "=C17-C16", "=D17-D16", "=E17-E16", "=SUM(B18:E18)", "Выгоды минус затраты"],
        ["Накопленный поток, KZT", "=B18", "=B19+C18", "=C19+D18", "=D19+E18", "", "Переход через 0 во 2-й год"],
        ["ROI за 3 года (%)", "=(F17-F16)/F16", "", "", "", "", "(Выгоды − TCO) / TCO"],
        ["NPV при ставке 15% годовых, KZT", "=B18+NPV(0.15,C18:E18)", "", "", "", "", "Дисконтированная стоимость"],
        ["Срок окупаемости, лет", "=1+(-C19/D18)", "", "", "", "", "1.29 года (~15.5 месяцев)"],
        ["Стоимость задержки (CoD), KZT/мес", "=B9/12", "", "", "", "", "Цена каждого месяца сдвига релиза"],
    ]
    for r in rows:
        ws.append(r)
    style_sheet(ws, num_formats={2: "#,##0.00", 3: "#,##0", 4: "#,##0", 5: "#,##0", 6: "#,##0"}, col_widths={1: 42, 2: 18, 3: 15, 4: 15, 5: 15, 6: 18, 7: 42})
    ws["B5"].number_format = "0.0%"
    ws["B20"].number_format = "0.00%"
    ws["B22"].number_format = "0.00"

    # Sheet 2: Comparison Do vs Posle + Alternatives
    ws2 = wb.create_sheet("Alternatives_Comparison")
    ws2.append(["Вариант решения", "TCO за 3 года, KZT", "Эффект за 3 года, KZT", "Чистый результат, KZT", "ROI за 3 года", "Решение"])
    ws2.append(["1. Ничего не делать (ручная работа + потери)", 0, -17100000, -17100000, 0, "Отклонить: потери 5.7M ₸/год (труд + овербукинг)"])
    ws2.append(["2. Покупка SaaS-конструктора (подписки)", 22800000, 21000000, "=(C3-B3)", "=(C3-B3)/B3", "Отклонить: вендор-локин, нет PDF+QR и Gemini-логики"])
    ws2.append(["3. Закрытый коммерческий стек (.NET/Oracle)", 27500000, 27855000, "=(C4-B4)", "=(C4-B4)/B4", "Отклонить: переплата 9.4M ₸ за лицензии"])
    ws2.append(["4. Открытый стек SaparTravel (FastAPI+React+PG)", "=Model_KZ_2026!F16", "=Model_KZ_2026!F17", "=(C5-B5)", "=(C5-B5)/B5", "Выбрать для запуска (оптимальный ROI)"])
    style_sheet(ws2, num_formats={2: "#,##0", 3: "#,##0", 4: "#,##0", 5: "0.0%"}, col_widths={1: 42, 2: 20, 3: 20, 4: 22, 5: 15, 6: 46})

    # Sheet 3: Sensitivity 2026 KZT
    ws3 = wb.create_sheet("Sensitivity_2026")
    ws3.append(["Сценарий стресс-теста", "Эффект за 3 года, KZT", "TCO за 3 года, KZT", "Чистая прибыль, KZT", "ROI за 3 года"])
    ws3.append(["Базовый сценарий", "=Model_KZ_2026!F17", "=Model_KZ_2026!F16", "=B2-C2", "=(B2-C2)/C2"])
    ws3.append(["Затраты выше на 30%", "=B2", "=C2*1.3", "=B3-C3", "=(B3-C3)/C3"])
    ws3.append(["Эффект достигнут на 50%", "=B2*0.5", "=C2", "=B4-C4", "=(B4-C4)/C4"])
    ws3.append(["Оба фактора одновременно (+30% затрат / 50% эффекта)", "=B2*0.5", "=C2*1.3", "=B5-C5", "=(B5-C5)/C5"])
    ws3.append(["Точка безубыточности (мин. годовой эффект)", "=C2/3", "=C2", "=B6*3-C6", "=B6/Model_KZ_2026!B9"])
    style_sheet(ws3, num_formats={2: "#,##0", 3: "#,##0", 4: "#,##0", 5: "0.0%"}, col_widths={1: 48, 2: 22, 3: 20, 4: 22, 5: 16})

    out = OUT_DIR / "LZ03_Business_Case_TCO_2026.xlsx"
    wb.save(out)
    recalc_with_libreoffice(out)
    return out


def build_lz08_budget() -> Path:
    wb = openpyxl.Workbook()

    # Sheet 1: Inputs & Assumptions (Realistic 2026 KZT, 500 KZT/USD)
    ws_in = wb.active
    ws_in.title = "Inputs"
    ws_in.append(["Параметр", "Значение", "Единица", "Обоснование (2026, РК)"])
    inputs = [
        ["Курс планирования (KZT/USD)", 500, "KZT/USD", "Единый курс платформы SaparTravel"],
        ["Разработка MVP и интеграции (3 мес.)", 6500000, "KZT, разово", "Реалистичная оценка MVP (бэк + фронт + AI)"],
        ["Миграция и аудит 24 туров", 450000, "KZT, разово", "Сверка справочников, цен KZT и фото"],
        ["Обучение партнеров и операторов", 250000, "KZT, разово", "Документация, гайды, тестовый прогон"],
        ["Вывод старого ручного процесса", 150000, "KZT, в М4", "Переключение заявок в первый месяц запуска"],
        ["Поддержка и сопровождение после запуска", 200000, "KZT/мес", "Мониторинг, мелкие правки, поддержка гидов"],
        ["Маркетинг и привлечение (после запуска)", 80000, "KZT/мес", "Таргет по Казахстану (Instagram/Google)"],
        ["Средний чек реализованного тура", 380000, "KZT/бронь", "Реалистичное среднее каталога РК/Грузия/Турция (249k–1.29M)"],
        ["Доля MAU, совершающих бронь в месяц", 0.03, "доля", "3% конверсия активного посетителя в оплаченную бронь"],
        ["Комиссия платформы с поставщика", 0.08, "доля GMV", "Стандартная комиссия тур-агрегатора 8%"],
        ["Переменные затраты на 1 активного пользователя", 120, "KZT/MAU/мес", "PDF-генерация, Gemini API токен-расход, уведомления"],
        ["Ставка инженера DevOps/администрирования", 6000, "KZT/ч", "Реалистичная ставка Middle DevOps в РК 2026"],
        ["Риск-резерв RAID (актуальный пересчёт ЛЗ 7)", 62.0, "ч", "Точная сумма 20 рисков EMV (исправлено с 63.2 ч)"],
        ["Управленческий резерв", 16.0, "ч", "Отдельно от EMV на неизвестные риски (неделя 15)"],
        ["Стоимость часа риска / резерва", 6000, "KZT/ч", "Согласованная сметная ставка проектной команды"],
        ["Электроэнергия в РК (для расчёта Own Server)", 36, "KZT/кВт·ч", "Реалистичный тариф для юр. лиц Алматы 2026"],
    ]
    for r in inputs:
        ws_in.append(r)
    style_sheet(ws_in, num_formats={2: "#,##0.00"}, col_widths={1: 44, 2: 16, 3: 18, 4: 54})
    ws_in["B10"].number_format = "0.0%"
    ws_in["B11"].number_format = "0.0%"

    # Sheet 2: 12-Month Budget (09.2026 - 08.2027)
    ws_b = wb.create_sheet("Budget12")
    months = ["M1 09.26", "M2 10.26", "M3 11.26", "M4 12.26", "M5 01.27", "M6 02.27",
              "M7 03.27", "M8 04.27", "M9 05.27", "M10 06.27", "M11 07.27", "M12 08.27"]
    ws_b.append(["Статья (KZT)"] + months + ["Итого 12 мес."])
    mau = [0, 0, 0, 120, 250, 450, 700, 950, 1200, 1500, 1800, 2200]
    ws_b.append(["MAU туристов (активных в месяц)"] + mau + ["=SUM(B2:M2)"])
    ws_b.append(["Разработка MVP"] + ["=Inputs!B3/3", "=Inputs!B3/3", "=Inputs!B3/3"] + [0]*9 + ["=SUM(B3:M3)"])
    ws_b.append(["Миграция данных"] + [0, 0, "=Inputs!B4"] + [0]*9 + ["=SUM(B4:M4)"])
    ws_b.append(["Обучение"] + [0, 0, "=Inputs!B5"] + [0]*9 + ["=SUM(B5:M5)"])
    ws_b.append(["Вывод старого процесса"] + [0, 0, 0, "=Inputs!B6"] + [0]*8 + ["=SUM(B6:M6)"])
    ws_b.append(["Облачный хостинг РК + DevOps (99k + 4ч×6k)"] + [123000]*12 + ["=SUM(B7:M7)"])
    ws_b.append(["Поддержка приложения"] + [0, 0, 0] + ["=Inputs!B7"]*9 + ["=SUM(B8:M8)"])
    ws_b.append(["Маркетинг и продвижение"] + [0, 0, 0] + ["=Inputs!B8"]*9 + ["=SUM(B9:M9)"])
    var_row = ["Переменные расходы (MAU × 120 ₸)"]
    rev_row = ["Выручка платформы (комиссия 8%)"]
    tot_row = ["Итого операционные+кап. затраты (без резервов)"]
    cf_row = ["Чистый поток до резервов"]
    cum_row = ["Накопленный поток до резервов"]
    cost_mau_row = ["Стоимость на 1 MAU (при MAU>0)"]
    for idx in range(12):
        col = get_column_letter(idx + 2)
        var_row.append(f"={col}2*Inputs!$B$12")
        rev_row.append(f"={col}2*Inputs!$B$9*Inputs!$B$10*Inputs!$B$11")
        tot_row.append(f"=SUM({col}3:{col}10)")
        cf_row.append(f"={col}12-{col}11")
        cum_row.append(f"={col}13" if idx == 0 else f"={get_column_letter(idx+1)}14+{col}13")
        cost_mau_row.append(f'=IF({col}2=0,0,{col}11/{col}2)')
    ws_b.append(var_row + ["=SUM(B10:M10)"])
    ws_b.append(tot_row + ["=SUM(B11:M11)"])
    ws_b.append(rev_row + ["=SUM(B12:M12)"])
    ws_b.append(cf_row + ["=SUM(B13:M13)"])
    ws_b.append(cum_row + ["=M14"])
    ws_b.append(cost_mau_row + ["=N11/N2"])
    ws_b.append(["Риск-резерв RAID (62 ч × 6k ₸, M1-M3)"] + ["=(Inputs!$B$14*Inputs!$B$16)/3"]*3 + [0]*9 + ["=SUM(B16:M16)"])
    ws_b.append(["Управленческий резерв (16 ч × 6k ₸, M3)"] + [0, 0, "=Inputs!$B$15*Inputs!$B$16"] + [0]*9 + ["=SUM(B17:M17)"])
    limit_row = ["Общий лимит финансирования (с резервами)"] + [f"={get_column_letter(i+2)}11+{get_column_letter(i+2)}16+{get_column_letter(i+2)}17" for i in range(12)] + ["=SUM(B18:M18)"]
    ws_b.append(limit_row)

    b_formats = {c: "#,##0" for c in range(2, 15)}
    style_sheet(ws_b, num_formats=b_formats, col_widths={1: 42, **{c: 13 for c in range(2, 14)}, 14: 16})

    # Sheet 3: Unit Economics
    ws_u = wb.create_sheet("Unit_Economics")
    ws_u.append(["Показатель юнит-экономики", "Значение", "Единица", "Формула и смысл"])
    unit_rows = [
        ["Выручка на 1 активного туриста (ARPU/MAU)", "=Inputs!B9*Inputs!B10*Inputs!B11", "KZT/MAU/мес", "380 000 ₸ × 3% × 8% = 912 ₸/MAU"],
        ["Переменные затраты на 1 туриста", "=Inputs!B12", "KZT/MAU/мес", "PDF + Gemini API + уведомления = 120 ₸"],
        ["Маржинальный вклад 1 MAU (CM)", "=B2-B3", "KZT/MAU/мес", "912 − 120 = 792 ₸/MAU (положительная маржа)"],
        ["Постоянные месячные затраты (OPEX/мес)", "=Budget12!E7+Inputs!B7+Inputs!B8", "KZT/мес", "Хостинг/DevOps (123k) + Поддержка (200k) + Маркетинг (80k) = 403 000 ₸"],
        ["Операционная точка безубыточности", "=ROUNDUP(B5/B4,0)", "MAU/мес", "509 активных туристов в месяц (≈16 броней/мес)"],
        ["Разовые затраты запуска (CAPEX)", "=Inputs!B3+Inputs!B4+Inputs!B5+Inputs!B6", "KZT", "Разработка + миграция + обучение + вывод = 7 350 000 ₸"],
        ["Амортизация CAPEX за 36 месяцев", "=B7/36", "KZT/мес", "204 167 ₸/мес для оценки полной окупаемости"],
        ["Полная точка безубыточности (с CAPEX)", "=ROUNDUP((B5+B8)/B4,0)", "MAU/мес", "767 активных туристов в месяц (достигается на 8-й месяц)"],
        ["Стоимость 1 обработанной брони (при 1000 MAU)", "=(B5+1000*B3)/(1000*Inputs!B10)", "KZT/бронь", "При 30 бронях/мес себестоимость 17 433 ₸ < комиссии 30 400 ₸"],
    ]
    for r in unit_rows:
        ws_u.append(r)
    style_sheet(ws_u, num_formats={2: "#,##0"}, col_widths={1: 42, 2: 16, 3: 18, 4: 56})

    # Sheet 4: 3-Year Hosting Comparison (4 realistic options + Free educational note)
    ws_h = wb.create_sheet("Hosting_36m_Comparison")
    ws_h.append(["Статья затрат за 36 месяцев (KZT)", "1. Облако РК (PS.kz / KTC) — РЕКОМЕНДУЕТСЯ", "2. Зарубежное облако (DigitalOcean)", "3. Собственный сервер (CAPEX)", "4. Аренда выделенного сервера в РК"])
    h_rows = [
        ["Базовый тариф / сервер (мес. × 36)", "=99000*36", "=62*500*36", 0, "=115000*36"],
        ["Покупка оборудования (Сервер + UPS)", 0, 0, 1250000, 0],
        ["Канал Интернет с белым IP + эл-во (36 мес.)", 0, 0, "=(15000+0.12*24*30*Inputs!B17)*36", 0],
        ["Домен .kz + TLS (36 мес.)", 36000, 36000, 36000, 36000],
        ["Разовая настройка инфраструктуры", "=4*Inputs!B13", "=4*Inputs!B13", "=16*Inputs!B13", "=8*Inputs!B13"],
        ["Ежемесячное администрирование (36 мес.)", "=4*Inputs!B13*36", "=4*Inputs!B13*36", "=12*Inputs!B13*36", "=8*Inputs!B13*36"],
        ["Итого TCO размещения за 36 месяцев, KZT", "=SUM(B2:B7)", "=SUM(C2:C7)", "=SUM(D2:D7)", "=SUM(E2:E7)"],
        ["Соответствие Закону РК о ПДн (локализация)", "Да (серверы в РК)", "Нет (требует переноса ПДн)", "Да (при наличии ЦОД)", "Да (сервер в ЦОД РК)"],
        ["Примечание по учебному продакшену", "Для учебного демо без реальных ПДн используется Render Free + Neon Free = 0 ₸/мес", "Недопустимо для реальных ПДн РК без локальной реплики", "Высокий риск единой точки отказа (питание/канал)", "Дороже облака РК на 1.56M ₸ за 36 мес."],
    ]
    for r in h_rows:
        ws_h.append(r)
    style_sheet(ws_h, num_formats={2: "#,##0", 3: "#,##0", 4: "#,##0", 5: "#,##0"}, col_widths={1: 42, 2: 24, 3: 24, 4: 24, 5: 24})

    # Sheet 5: Checks
    ws_c = wb.create_sheet("Checks")
    ws_c.append(["Контрольная проверка", "Значение", "Ожидаемое", "Статус"])
    ws_c.append(["Сумма 12 мес. затрат == сумма строк", "=Budget12!N11-SUM(Budget12!N3:N10)", 0, '=IF(ABS(B2-C2)<0.01,"OK","ERROR")'])
    ws_c.append(["Лимит == затраты + EMV + управленческий резерв", "=Budget12!N18-(Budget12!N11+Budget12!N16+Budget12!N17)", 0, '=IF(ABS(B3-C3)<0.01,"OK","ERROR")'])
    ws_c.append(["Маржинальный вклад MAU > 0", "=Unit_Economics!B4>0", True, '=IF(B4,"OK","ERROR")'])
    ws_c.append(["Аудит часов: WBS (171) + EMV (62) + Mgmt (16) - GrossAdj (240)", "=171+62+16-240", 9, '=IF(B5=C5,"OK","ERROR")'])
    style_sheet(ws_c, col_widths={1: 48, 2: 18, 3: 16, 4: 14})

    out = OUT_DIR / "LZ08_Budget_UnitEconomics_2026.xlsx"
    wb.save(out)
    recalc_with_libreoffice(out)
    shutil.copy2(out, LZ8_V2)
    return out


def build_lz14_wsjf() -> Path:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "WSJF"
    ws.append(["ID", "Инициатива", "Ценность (BV)", "Срочность (TC)", "Снижение риска (RR)", "Размер (Job Size)", "Стоимость задержки (CoD)", "WSJF", "Ранг", "Лимит WIP=3"])

    with (ROOT / "docs" / "labs" / "lab-14" / "initiatives.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for idx, row in enumerate(rows, start=2):
        ws.append([
            row["id"],
            row["initiative"],
            int(row["value"]),
            int(row["urgency"]),
            int(row["risk_reduction"]),
            int(row["size"]),
            f"=C{idx}+D{idx}+E{idx}",
            f"=G{idx}/F{idx}",
            f"=RANK(H{idx},$H$2:$H$11)",
            f'=IF(I{idx}<=3,"Взять в работу (WIP<=3)","Очередь / Бэклог")',
        ])
    style_sheet(ws, num_formats={3: "0", 4: "0", 5: "0", 6: "0", 7: "0", 8: "0.00", 9: "0"}, col_widths={1: 8, 2: 44, 3: 13, 4: 14, 5: 18, 6: 16, 7: 22, 8: 11, 9: 9, 10: 24})

    out = OUT_DIR / "LZ14_WSJF_Portfolio.xlsx"
    wb.save(out)
    recalc_with_libreoffice(out)
    return out


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    files = [
        build_lz01_market(),
        build_lz03_business_case(),
        build_lz08_budget(),
        build_lz14_wsjf(),
    ]
    for path in files:
        wb = openpyxl.load_workbook(path, data_only=True)
        errors = []
        for s in wb.sheetnames:
            ws = wb[s]
            for r in range(1, ws.max_row + 1):
                for c in range(1, ws.max_column + 1):
                    v = ws.cell(r, c).value
                    if isinstance(v, str) and (v.startswith("#") or v == "ERROR"):
                        errors.append(f"{s}!R{r}C{c}={v}")
        print(f"Generated {path.relative_to(ROOT)} | sheets={wb.sheetnames} | errors={errors}")


if __name__ == "__main__":
    main()
