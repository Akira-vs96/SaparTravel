# Полный подробный отчёт и карта всех документов по 15 ЛЗ SaparTravel

Актуализировано: **01.12.2026** (реестр `manifest.json`, покрытие **15/15 ЛЗ · 275/275 шагов методички**).
Этот документ — **единая карта всех файлов, расчётов, доказательств, скриптов и результатов** по каждой лабораторной работе, а также подробный разбор роли **Owner + Fullstack + Backend Developer** для защиты.

Связанные справочники: [Шпаргалка по терминам и формулам](CHEATSHEET_15_LABS.md) · [Реестр 15 ЛЗ](labs/README.md) · [Итоговое портфолио](portfolio/final-portfolio.md) · [Архитектура](architecture.md)

---

## Сводная таблица всех 15 лабораторных

| ЛЗ | Тема | Основной отчёт | Учебный разбор (100%) | Статус шагов (факт) | Ключевой результат |
|---:|---|---|---|---|---|
| **ЛЗ 01** | Реверс-инжиниринг рынка труда и разбор провального проекта | [labs/lab-01/README.md](labs/lab-01/README.md) | [labs/lab-01/practice/README.md](labs/lab-01/practice/README.md) | 10/16 | Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. |
| **ЛЗ 02** | Выбор модели поставки и рабочее пространство проекта | [labs/lab-02/README.md](labs/lab-02/README.md) | [labs/lab-02/practice/README.md](labs/lab-02/practice/README.md) | 11/17 | Сверка GitHub Project 31. |
| **ЛЗ 03** | Бизнес-кейс, устав и финансовая модель | [labs/lab-03/README.md](labs/lab-03/README.md) | [labs/lab-03/practice/README.md](labs/lab-03/practice/README.md) | 13/17 | Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. |
| **ЛЗ 04** | Story map, бэклог и спецификация НФТ | [labs/lab-04/README.md](labs/lab-04/README.md) | [labs/lab-04/practice/README.md](labs/lab-04/practice/README.md) | 14/16 | Исходные 18 историй ST-01–ST-18 сохранены. |
| **ЛЗ 05** | WBS, план релизов и карта зависимостей | [labs/lab-05/README.md](labs/lab-05/README.md) | [labs/lab-05/practice/README.md](labs/lab-05/practice/README.md) | 13/16 | Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. |
| **ЛЗ 06** | Вероятностный прогноз сроков (Монте-Карло) | [labs/lab-06/README.md](labs/lab-06/README.md) | [labs/lab-06/practice/README.md](labs/lab-06/practice/README.md) | 11/16 | Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. |
| **ЛЗ 07** | Реестр рисков, модель угроз и чек-лист соответствия | [labs/lab-07/README.md](labs/lab-07/README.md) | [labs/lab-07/practice/README.md](labs/lab-07/practice/README.md) | 15/17 | Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. |
| **ЛЗ 08** | SoW, SLA/SLO и бюджет проекта. Рубежный контроль 1 | [labs/lab-08/README.md](labs/lab-08/README.md) | [labs/lab-08/practice/README.md](labs/lab-08/practice/README.md) | 16/18 | Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. |
| **ЛЗ 09** | Симуляция двух спринтов | [labs/lab-09/README.md](labs/lab-09/README.md) | [labs/lab-09/simulation/README.md](labs/lab-09/simulation/README.md) | 4/17 | Учебная симуляция ЛЗ 9 полностью выполнена: 17/17 требований разобраны в отдельном отчёте, смоделированы два недельных спринта, 20 SIM-задач, WIP, CFD, закон Литтла и 30-минутная ретроспектива с одним изменением. |
| **ЛЗ 10** | CI/CD-пайплайн и дашборд DORA | [labs/lab-10/README.md](labs/lab-10/README.md) | [labs/lab-10/practice/README.md](labs/lab-10/practice/README.md) | 18/21 | 06. |
| **ЛЗ 11** | План тестирования, UAT и разбор инцидента | [labs/lab-11/README.md](labs/lab-11/README.md) | [labs/lab-11/practice/README.md](labs/lab-11/practice/README.md) | 17/23 | Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. |
| **ЛЗ 12** | План ИИ-функции: evals, стоимость, риски | [labs/lab-12/README.md](labs/lab-12/README.md) | [labs/lab-12/practice/README.md](labs/lab-12/practice/README.md) | 15/20 | Основная функция проекта — Gemini-подбор туров из естественного языка; live endpoint проверен отдельно. |
| **ЛЗ 13** | Собственный ИИ-ассистент менеджера проекта | [labs/lab-13/README.md](labs/lab-13/README.md) | [labs/lab-13/practice/README.md](labs/lab-13/practice/README.md) | 14/21 | Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. |
| **ЛЗ 14** | Приоритизация портфеля и статус-отчёт руководству | [labs/lab-14/README.md](labs/lab-14/README.md) | [labs/lab-14/practice/README.md](labs/lab-14/practice/README.md) | 15/21 | 31. |
| **ЛЗ 15** | Защита проекта и симуляция собеседования | [labs/lab-15/README.md](labs/lab-15/README.md) | [labs/lab-15/practice/README.md](labs/lab-15/practice/README.md) | 5/19 | Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. |

---

## Подробная карта документов по каждой ЛЗ (ЛЗ 1 — ЛЗ 15)

### ЛЗ 01. Реверс-инжиниринг рынка труда и разбор провального проекта

**Основной отчёт:** `docs/labs/lab-01/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-01/practice/README.md`

**Суть выполненной работы и выводы:**
Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. Исследованы 10 первичных публикаций работодателей; сохранены дата/URL, требования в пересказе, частотная матрица и формулы. Анализ явно учитывает смешение стран и senior/junior. Кейс HealthCare.gov основан на GAO/HHS, выводы применены к проекту отдельно. Личная самооценка, конкретный внешний заказчик и разговор с ним ещё требуют участников. 31.10 сохранены 9 HTTP-копий; JOB-03 возвращает 404, полная исчезнувшая публикация не восстановлена. Обновление 30.11.2026: продукт SaparTravel обновлён до дизайна Nomad Horizon (3D-глобус, 3D-рельеф гор, Light/Dark, 24 новых фото, реалистичные цены KZT) и развёрнут на Render + Neon.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-01/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-01/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-01/practice/results.json` |
| competencies.md | `docs/labs/lab-01/competencies.md` |
| case-study.md | `docs/labs/lab-01/case-study.md` |
| vacancies.json | `docs/labs/lab-01/evidence/vacancies.json` |
| frequency.csv | `docs/labs/lab-01/evidence/frequency.csv` |
| market-sample.xlsx | `docs/labs/lab-01/evidence/market-sample.xlsx` |
| Датированные HTTP-копии вакансий | `docs/labs/lab-01/evidence/source-captures/index.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python -m scripts.course.market --input docs/labs/lab-01/evidence/vacancies.json --output-directory test-results/market
```

---

### ЛЗ 02. Выбор модели поставки и рабочее пространство проекта

**Основной отчёт:** `docs/labs/lab-02/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-02/practice/README.md`

**Суть выполненной работы и выводы:**
Сверка GitHub Project 31.10.2026: реестр 81 работы, семь статусов, 27 полей и девять сохранённых представлений; у каждой карточки есть Owner, Size, Priority, источники и связь с ЛЗ. Исходные тексты issues сохранены. Репозиторий публичный, Project приватный; четыре участника известны из предыдущего снимка, доступ преподавателя по-прежнему не подтверждён. Есть ADR, Wiki и шаблоны задач; фактические кейсы преподавателя и согласование командных правил требуют отдельного подтверждения.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-02/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-02/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-02/practice/results.json` |
| cases.md | `docs/labs/lab-02/cases.md` |
| space.json | `docs/labs/lab-02/evidence/space.json` |
| ADR-001.md | `docs/adr/ADR-001.md` |
| project-board-workflow.md | `docs/project-board-workflow.md` |
| ISSUE_TEMPLATE | `.github/ISSUE_TEMPLATE` |
| wiki-publication.json | `docs/labs/lab-02/evidence/wiki-publication.json` |
| environment.md | `docs/labs/environment.md` |
| environment.json | `docs/labs/lab-02/evidence/environment.json` |
| contributors.json | `docs/labs/lab-02/evidence/contributors.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |
| Проверка Project, Wiki и дашборда — 31.10.2026 | `docs/projects/evidence/verification-2026-10-31.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
gh project field-list 2 --owner Akira-vs96 --format json
gh project item-list 2 --owner Akira-vs96 --format json --limit 100
.venv/bin/python -m scripts.course.project_sync --check --output test-results/project-check.json
```

---

### ЛЗ 03. Бизнес-кейс, устав и финансовая модель

**Основной отчёт:** `docs/labs/lab-03/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-03/practice/README.md`

**Суть выполненной работы и выводы:**
Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. Устав, четыре альтернативы, TCO/ROI/NPV/срок окупаемости и три стресс-сценария присутствуют. Расчёт воспроизведён: TCO 46 000 USD, NPV 9 632,11 USD при 15%, ROI за 3 года около 41,52%. Это историческая модель выгод внутренней автоматизации. Нет недели замеров заказчика, подтверждённой ставки/горизонта и факта защиты; не выдаём допущения за результаты бизнеса.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-03/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-03/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-03/practice/results.json` |
| SaparTravel_Business_Case_LZ3.docx | `SaparTravel_Business_Case_LZ3.docx` |
| SaparTravel_Charter_V1.0.docx | `SaparTravel_Charter_V1.0.docx` |
| project-charter.md | `docs/project-charter.md` |
| finmodel.ods | `docs/finmodel.ods` |
| business-case.json | `data/labs/lab-03/business-case.json` |
| business-case.json | `docs/labs/lab-03/evidence/business-case.json` |
| defense.md | `docs/labs/lab-03/defense.md` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python -m scripts.course.business_case --input data/labs/lab-03/business-case.json --output test-results/business-case.json
```

---

### ЛЗ 04. Story map, бэклог и спецификация НФТ

**Основной отчёт:** `docs/labs/lab-04/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-04/practice/README.md`

**Суть выполненной работы и выводы:**
Исходные 18 историй ST-01–ST-18 сохранены. В Project теперь 33 функциональные карточки: 31 с реализованным поведением и проверками, частичная банковская оплата и не начатая внешняя синхронизация. Добавлены отсутствовавшие возможности сайта, ссылки на код/тесты, положительные и отрицательные критерии, текущая готовность и зависимости. Исходная граница MVP отделена от фактически добавленных функций; два пользовательских дефекта открыты отдельно. Story map, матрица стейкхолдеров и числовые НФТ сохранены; два реальных интервью не подтверждены. Обновление 30.11.2026: реализованы переключатель Light/Dark, валюта отображения KZT/USD/EUR, быстрые фильтры настроения, плавающая панель сравнения и 3D-визуализация с fallback для доступности.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-04/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-04/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-04/practice/results.json` |
| stakeholders.md | `docs/requirements/stakeholders.md` |
| communication-plan.md | `docs/requirements/communication-plan.md` |
| interviews.md | `docs/requirements/interviews.md` |
| story-map.md | `docs/requirements/story-map.md` |
| story-map.png | `docs/requirements/story-map.png` |
| non-functional-requirements.md | `docs/requirements/non-functional-requirements.md` |
| github-2026-10-30.json | `docs/labs/evidence/github-2026-10-30.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |
| Проверка Project, Wiki и дашборда — 31.10.2026 | `docs/projects/evidence/verification-2026-10-31.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
gh issue list --repo Akira-vs96/SaparTravel --state all --limit 100
.venv/bin/python -m scripts.course.project_sync --check --output test-results/project-check.json
```

---

### ЛЗ 05. WBS, план релизов и карта зависимостей

**Основной отчёт:** `docs/labs/lab-05/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-05/practice/README.md`

**Суть выполненной работы и выводы:**
Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. WBS содержит 20 пакетов третьего уровня на 171 ч, пять словарных карточек, три инкремента, RACI, зависимости и ICS. Проверены сумма и один A в каждой строке RACI. Исходная net capacity 204 ч уже исключает резерв 36 ч; после исправленного EMV 62 и management 16 остаётся дефицит 9 ч. Нужны подтверждения фактической доступности и внешних владельцев; согласование CR не выдумано.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-05/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-05/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-05/practice/results.json` |
| wbs.md | `docs/plan/wbs.md` |
| dependencies.md | `docs/plan/dependencies.md` |
| dependency-reminders.ics | `docs/plan/dependency-reminders.ics` |
| sapartravel-models.drawio | `docs/plan/sapartravel-models.drawio` |
| planning-checks.json | `docs/labs/lab-05/evidence/planning-checks.json` |
| planning.json | `docs/labs/evidence/planning.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python -m scripts.course.audit --output test-results/course-audit.json
```

---

### ЛЗ 06. Вероятностный прогноз сроков (Монте-Карло)

**Основной отчёт:** `docs/labs/lab-06/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-06/practice/README.md`

**Суть выполненной работы и выводы:**
Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. Прежний учебный ряд 4/6/0/... сохранён как история и заменён реальными закрытиями Flask: 26 завершённых недель, 33 закрытия, 11 нулевых недель. 10 000 прогонов, seed=42, оба графика; notebook исполнен с чистого ядра. Для N=11: P50 9 недель, P85 13 недель. Это перенос внешнего темпа, не обещание даты SaparTravel. Покер и фактические SP/velocity ждут людей.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-06/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-06/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-06/practice/results.json` |
| lab-6-monte-carlo.ipynb | `notebooks/lab-6-monte-carlo.ipynb` |
| throughput.csv | `data/labs/lab-06/throughput.csv` |
| provenance.json | `data/labs/lab-06/provenance.json` |
| forecast.json | `docs/labs/lab-06/evidence/forecast.json` |
| notebook.json | `docs/labs/lab-06/evidence/notebook.json` |
| customer-slide.md | `docs/labs/lab-06/customer-slide.md` |
| customer-slide.pptx | `docs/labs/lab-06/customer-slide.pptx` |
| planning-poker.md | `docs/labs/lab-06/planning-poker.md` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python -m scripts.course.forecast --history data/labs/lab-06/throughput.csv --backlog 11 --as-of 2026-10-30 --output test-results/forecast.json
.venv/bin/python -m nbconvert --to notebook --execute notebooks/lab-6-monte-carlo.ipynb --output-dir test-results
```

---

### ЛЗ 07. Реестр рисков, модель угроз и чек-лист соответствия

**Основной отчёт:** `docs/labs/lab-07/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-07/practice/README.md`

**Суть выполненной работы и выводы:**
Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. 20 рисков и STRIDE/чек-лист сохранены; арифметическая ошибка EMV исправлена 63,2→62,0 ч. Запущены настоящие Trivy 0.76.1 и Gitleaks 8.30.1: HIGH/CRITICAL и новых секретов нет. Шесть старых тестовых литералов исключены только exact fingerprints после проверки; широкого исключения файлов нет. Pre-mortem, правовые основания и правила вуза требуют подтверждения людей. 31.10 повторно прошли Gitleaks истории/рабочих файлов и Trivy зависимостей. Карточки B-01–B-03 в GitHub Project получили источники реализации, основания проверки и Risk ID; потребность в независимом review сохранена. Используется успешный CI функциональной версии 5a29a61.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-07/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-07/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-07/practice/results.json` |
| raid.md | `docs/security/raid.md` |
| threat-model.md | `docs/security/threat-model.md` |
| threat-model.json | `docs/security/threat-model.json` |
| compliance-checklist.md | `docs/security/compliance-checklist.md` |
| security-backlog.md | `docs/security/security-backlog.md` |
| security-scan-report.md | `docs/security/security-scan-report.md` |
| summary.json | `docs/labs/lab-07/evidence/2026-10-30/summary.json` |
| handoff.json | `docs/labs/evidence/handoff.json` |
| Свежие Gitleaks/Trivy — 31.10.2026 | `docs/labs/lab-07/evidence/2026-10-31/summary.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |
| Проверка Project, Wiki и дашборда — 31.10.2026 | `docs/projects/evidence/verification-2026-10-31.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python -m scripts.course.security_scan --output-directory test-results/security
.venv/bin/python -m scripts.course.project_sync --check --output test-results/project-check.json
```

---

### ЛЗ 08. SoW, SLA/SLO и бюджет проекта. Рубежный контроль 1

**Основной отчёт:** `docs/labs/lab-08/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-08/practice/README.md`

**Суть выполненной работы и выводы:**
Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. SOW дополнен явным отсутствием бессрочной поддержки и механикой обмена объёма при фиксированном сроке. Сохраняются сценарии, error budget и расчёты размещения. Новая версия XLSX исправляет EMV и двойной резерв, сохраняет формулы и проходит LibreOffice/Checks. База 13 081 550,17 KZT; лимит 13 430 943,37 KZT. Пакет 23 октября оставлен историческим, тарифы не переименованы в текущие оферты. Согласование площадки для ПДн и защита пакета ещё нужны.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-08/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-08/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-08/practice/results.json` |
| sow-sla-slo-sli.md | `docs/sow-sla-slo-sli.md` |
| corrections.md | `docs/labs/lab-08/corrections.md` |
| SaparTravel_LZ8_Financial_Model.xlsx | `docs/labs/lab-08/evidence/SaparTravel_LZ8_Financial_Model.xlsx` |
| finance-validation.json | `docs/labs/lab-08/evidence/finance-validation.json` |
| SaparTravel_LZ8_Report.pdf | `docs/lab-8/SaparTravel_LZ8_Report.pdf` |
| budget_12_months.csv | `docs/lab-8/budget_12_months.csv` |
| remote-acceptance.json | `docs/labs/lab-10/evidence/remote-acceptance.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python -m scripts.course.finance --output-directory test-results/finance
```

---

### ЛЗ 09. Симуляция двух спринтов

**Основной отчёт:** `docs/labs/lab-09/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-09/simulation/README.md`

**Суть выполненной работы и выводы:**
Учебная симуляция ЛЗ 9 полностью выполнена: 17/17 требований разобраны в отдельном отчёте, смоделированы два недельных спринта, 20 SIM-задач, WIP, CFD, закон Литтла и 30-минутная ретроспектива с одним изменением. Выпуск 10/10; среднее время цикла 31,2 → 33,5 ч, p85 50,925 → 49,3 ч. Гипотеза улучшения не подтвердилась; отрицательный эффект сохранён и проверен контрольным сценарием. Все события и участники явно модельные. Реальные снимки GitHub и рабочий журнал сохранены отдельно; нижняя таблица отражает фактические подтверждения. При сверке GitHub Project 31.10.2026 текущие карточки согласованы с существующими закрытиями issues и подтверждённой реализацией. Независимая приёмка ожидается в FOR TEST; текущий Review=0. Это административная переклассификация, не эффект спринта. Исторический снимок, журнал и выводы двух исторических окон не переписаны.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Полный учебный отчёт — 17/17 требований | `docs/labs/lab-09/simulation/README.md` |
| Воспроизводимый сценарий | `docs/labs/lab-09/simulation/scenario.json` |
| Проверка всех требований симуляции | `docs/labs/lab-09/simulation/evidence/acceptance.json` |
| Модельный спринт 1 | `docs/labs/lab-09/simulation/sprint-1.md` |
| Модельный спринт 2 | `docs/labs/lab-09/simulation/sprint-2.md` |
| Модельная ретроспектива | `docs/labs/lab-09/simulation/retrospective.md` |
| Сравнение метрик модели | `docs/labs/lab-09/simulation/evidence/comparison.csv` |
| Эффект одного изменения | `docs/labs/lab-09/simulation/evidence/effect.json` |
| CFD модельного спринта 1 | `docs/labs/lab-09/simulation/evidence/cfd-sprint-1.png` |
| CFD модельного спринта 2 | `docs/labs/lab-09/simulation/evidence/cfd-sprint-2.png` |
| Генератор учебной симуляции | `scripts/course/lab09_simulation.py` |
| Проверки учебной симуляции | `tests/course/test_lab09_simulation.py` |
| project-board-workflow.md | `docs/project-board-workflow.md` |
| github-flow.json | `docs/labs/lab-09/evidence/github-flow.json` |
| flow.json | `docs/labs/lab-09/evidence/flow.json` |
| cfd.json | `docs/labs/lab-09/evidence/cfd.json` |
| observed-flow.png | `docs/labs/lab-09/evidence/observed-flow.png` |
| sprint-experiment.md | `docs/labs/lab-09/sprint-experiment.md` |
| observed-flow.json | `docs/labs/lab-09/evidence/observed-flow.json` |
| cfd.csv | `docs/labs/lab-09/evidence/cfd.csv` |
| transitions.csv | `docs/labs/lab-09/evidence/transitions.csv` |
| data-quality.json | `docs/labs/lab-09/evidence/data-quality.json` |
| analysis.md | `docs/labs/lab-09/evidence/analysis.md` |
| flow_report.py | `scripts/course/flow_report.py` |
| test_flow.py | `tests/course/test_flow.py` |
| test_github_facts.py | `tests/course/test_github_facts.py` |
| comparison.csv | `docs/labs/lab-09/evidence/comparison.csv` |
| item-times.csv | `docs/labs/lab-09/evidence/item-times.csv` |
| item-times.json | `docs/labs/lab-09/evidence/item-times.json` |
| daily-wip.csv | `docs/labs/lab-09/evidence/daily-wip.csv` |
| daily-wip.json | `docs/labs/lab-09/evidence/daily-wip.json` |
| board-policy.json | `docs/labs/lab-09/evidence/board-policy.json` |
| board-current.json | `docs/labs/lab-09/evidence/board-current.json` |
| board-current-policy.json | `docs/labs/lab-09/evidence/board-current-policy.json` |
| calc-percentile-check.json | `docs/labs/lab-09/evidence/calc-percentile-check.json` |
| policies-published.json | `docs/labs/lab-09/evidence/policies-published.json` |
| verification.json | `docs/labs/lab-09/evidence/verification.json` |
| retrospective.md | `docs/labs/lab-09/retrospective.md` |
| journal/README.md | `docs/labs/lab-09/journal/README.md` |
| journal/journal.json | `docs/labs/lab-09/journal/journal.json` |
| journal/events.jsonl | `docs/labs/lab-09/journal/events.jsonl` |
| flow_journal.py | `scripts/course/flow_journal.py` |
| test_flow_journal.py | `tests/course/test_flow_journal.py` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |
| Проверка Project, Wiki и дашборда — 31.10.2026 | `docs/projects/evidence/verification-2026-10-31.json` |
| Текущая выгрузка 81 работы Project в CSV | `docs/projects/evidence/items-2026-10-31.csv` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.lab09_simulation --scenario docs/labs/lab-09/simulation/scenario.json --output docs/labs/lab-09/simulation
.venv/bin/python -m unittest tests.course.test_lab09_simulation -v
.venv/bin/python -m scripts.course.flow_report --snapshot docs/labs/lab-09/evidence/github-flow.json --start 2026-09-21T00:00:00Z --end 2026-10-05T00:00:00Z --output-directory docs/labs/lab-09/evidence
.venv/bin/python -m unittest discover -s tests/course -p 'test_*.py' -v
.venv/bin/python -m scripts.course.flow_journal --directory docs/labs/lab-09/journal export --output test-results/lab09-journal.json
.venv/bin/python -m scripts.course.project_sync --check --output test-results/project-check.json
```

---

### ЛЗ 10. CI/CD-пайплайн и дашборд DORA

**Основной отчёт:** `docs/labs/lab-10/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-10/practice/README.md`

**Суть выполненной работы и выводы:**
06.11.2026 сайт опубликован: https://sapartravel.onrender.com, Render Free + Neon Free. CI 42187795470 и публичный выпуск 42189769502 успешны; GitHub Deployment 7596018502 подтверждён внешним smoke. 84 API-операции, 107 backend-тестов, покрытие 85,83%, 8 CI браузерных сценариев; публичные каталог/подбор RU/KK/EN и вход администратора проверены отдельно. Публичные DORA и отдельная проверка восстановления не смешиваются. Красный PR #86 заблокирован и закрыт без слияния. Сохраняются границы: разрешённый admin push, неподтверждённое соглашение команды о ветках и отсутствие исторических человеко-часов. Почта публичного сайта ещё не подключена. Измеренные результаты — в measured-results.md. Обновление 30.11.2026: CI/CD включает PostgreSQL-миграции, 242+ автотеста, Playwright E2E по 45 экранам, npm audit (0 уязвимостей), автодеплой Render + Neon и свежий снимок GitHub API от 30.11.2026.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Фактический отчёт 06.11.2026 | `docs/labs/lab-10/measured-results.md` |
| Успешный публичный выпуск на бесплатных тарифах | `docs/labs/lab-10/evidence/public-deployment-2026-11-06.json` |
| Проверка внешнего сайта, API и администратора | `docs/labs/lab-10/evidence/public-verification-2026-11-06.json` |
| DORA публичной среды по реальному GitHub Deployment | `docs/labs/lab-10/evidence/dora-public.json` |
| Зелёный CI и опубликованные образы | `docs/labs/lab-10/evidence/remote-ci-current.json` |
| Причина и исправление сбоя CI | `docs/labs/lab-10/evidence/ci-recovery-fix.json` |
| Фактическое обновление сайта и проверенная копия БД | `docs/labs/lab-10/evidence/deployment-2026-11-06.json` |
| Реальный отказ слияния PR с красным CI | `docs/labs/lab-10/evidence/red-ci-proof.json` |
| Исходный снимок GitHub API | `docs/labs/lab-10/evidence/github-2026-11-06.json` |
| DORA основного сайта | `docs/labs/lab-10/evidence/dora-current.json` |
| Четыре DORA-метрики отдельного стенда | `docs/labs/lab-10/evidence/drill-dora.json` |
| Диаграмма четырёх измеренных показателей | `docs/labs/lab-10/evidence/drill-dora.png` |
| Журнал реальных отказов отдельного стенда | `docs/labs/lab-10/evidence/observed-incidents.json` |
| Фактическое восстановление и длительность исправления | `docs/labs/lab-10/evidence/recovery-drill-2026-11-06.json` |
| Текущая защита main: исключение администратора сохранено | `docs/labs/lab-10/evidence/branch-protection-2026-11-06.json` |
| Проверка публикации определений в Wiki | `docs/labs/lab-10/evidence/wiki-publication-2026-11-06.json` |
| Выполненное учебное упражнение | `docs/labs/lab-10/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-10/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-10/practice/results.json` |
| ci.yml | `.github/workflows/ci.yml` |
| service-level-acceptance.yml | `.github/workflows/service-level-acceptance.yml` |
| release-plan.md | `docs/ops/release-plan.md` |
| github_facts.py | `scripts/course/github_facts.py` |
| metrics.py | `scripts/course/metrics.py` |
| Исторический расчёт 30.10 без deployments | `docs/labs/lab-10/evidence/dora.json` |
| backend-coverage.json | `docs/labs/lab-10/evidence/backend-coverage.json` |
| handoff.json | `docs/labs/evidence/handoff.json` |
| wiki-publication.json | `docs/labs/lab-02/evidence/wiki-publication.json` |
| branch-protection.json | `docs/labs/lab-10/evidence/branch-protection.json` |
| remote-ci.json | `docs/labs/lab-10/evidence/remote-ci.json` |
| acceptance-initial-failure.json | `docs/labs/lab-10/evidence/acceptance-initial-failure.json` |
| remote-acceptance.json | `docs/labs/lab-10/evidence/remote-acceptance.json` |
| Текущая защита main и исключение администратора | `docs/labs/lab-10/evidence/branch-protection-current.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |
| Проверка Project, Wiki и дашборда — 31.10.2026 | `docs/projects/evidence/verification-2026-10-31.json` |
| Актуальный снимок GitHub и DORA от 30.11.2026 | `docs/labs/evidence/github-2026-11-30.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.github_facts --skip-project --output test-results/github-current.json
.venv/bin/python -m scripts.course.metrics --snapshot docs/labs/lab-10/evidence/github-2026-11-06.json --start 2026-10-30T06:29:57.457631+00:00 --end 2026-11-06T06:29:57.457631+00:00 --kind dora --environment lab10-recovery-drill --incidents docs/labs/lab-10/evidence/observed-incidents.json --output test-results/dora-drill.json --plot
.venv/bin/python -m scripts.course.dashboard
.venv/bin/python -m unittest tests.course.test_dora_register -v
.venv/bin/python -m scripts.course.practice --check
```

---

### ЛЗ 11. План тестирования, UAT и разбор инцидента

**Основной отчёт:** `docs/labs/lab-11/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-11/practice/README.md`

**Суть выполненной работы и выводы:**
Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. Восемь браузерных сценариев и API прошли на отдельной БД. Новый тест воспроизвёл падение на HTTP 200 с null/HTML и подтвердил исправление. Отмена сотрудником без причины теперь отклоняется, причина сохраняется в истории. Есть 10 бизнес-сценариев UAT, стратегия, данные/среды/приоритеты дефектов и postmortem фактического CI-дефекта. Внешний UAT и runbook на другом человеке не подменены автотестами. В GitHub Project добавлены ссылки на 96 серверных тестов и восемь браузерных наборов функциональной версии 5a29a61. Дефекты #39 и #40 остаются открытыми, отсутствие внешнего UAT выделено отдельной зависимостью. Автоматические проверки не заменяют независимую приёмку. Обновление 30.11.2026: добавлена миграция 0007_realistic_kzt_prices для живой БД Neon и проверена совместимость Playwright-сценариев по всем 3 локалям (ru/kk/en).

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-11/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-11/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-11/practice/results.json` |
| test-plan.md | `docs/qa/test-plan.md` |
| uat-protocol.md | `docs/qa/uat-protocol.md` |
| postmortem.md | `docs/qa/postmortem.md` |
| runbook.md | `docs/ops/runbook.md` |
| browser.json | `docs/labs/lab-11/evidence/browser.json` |
| test_catalog_contract.py | `backend/tests/test_catalog_contract.py` |
| browser_invalid_response.py | `tests/browser_invalid_response.py` |
| catalog-load.json | `docs/ops/evidence/2026-10-30/catalog-load.json` |
| recovery.json | `docs/ops/evidence/2026-10-30/recovery.json` |
| handoff.json | `docs/labs/evidence/handoff.json` |
| remote-acceptance.json | `docs/labs/lab-10/evidence/remote-acceptance.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |
| Проверка Project, Wiki и дашборда — 31.10.2026 | `docs/projects/evidence/verification-2026-10-31.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python tests/browser_invalid_response.py --base-url http://127.0.0.1:5173
.venv/bin/python -m scripts.course.project_sync --check --output test-results/project-check.json
```

---

### ЛЗ 12. План ИИ-функции: evals, стоимость, риски

**Основной отчёт:** `docs/labs/lab-12/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-12/practice/README.md`

**Суть выполненной работы и выводы:**
Основная функция проекта — Gemini-подбор туров из естественного языка; live endpoint проверен отдельно. Для неё есть 34 синтетических кейса, rule baseline, zero/few-shot прогоны, сырые ответы, токены, error analysis, стоимость, risk card и ADR-006. Результаты остаются диагностическими: датасет синтетический, baseline разработан вместе с примерами, конверсия не измерена. Для финальной сдачи нужны реальные обезличенные запросы, две независимые человеческие разметки, PO-арбитраж и holdout. Предыдущий PM-routing эксперимент оставлен как дополнительный артефакт и не подменяет туристическую функцию. Обновление 30.11.2026: все ИИ-скрипты (включая scripts/course/ai.py и /assistant) переведены на Google Gemini API без использования Ollama и локальных моделей.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-12/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-12/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-12/practice/results.json` |
| dataset.jsonl | `evals/pm-routing/dataset.jsonl` |
| ai.py | `scripts/course/ai.py` |
| local_model.py | `scripts/course/local_model.py` |
| ADR-005.md | `docs/adr/ADR-005.md` |
| results.json | `docs/labs/lab-12/evidence/results.json` |
| cost.json | `docs/labs/lab-12/evidence/cost.json` |
| provenance.json | `docs/labs/lab-12/evidence/provenance.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |
| Набор и методика eval туристического консультанта | `evals/travel-assistant/README.md` |
| 34 синтетических запроса туристического поиска | `evals/travel-assistant/dataset.jsonl` |
| Слепая форма разметчика A | `evals/travel-assistant/annotation-a.csv` |
| Слепая форма разметчика B | `evals/travel-assistant/annotation-b.csv` |
| Генератор и измерение rule/zero-shot/few-shot | `scripts/course/travel_assistant_eval.py` |
| Сравнение независимых человеческих аннотаций | `scripts/course/compare_travel_annotations.py` |
| Пояснение к артефактам туристического eval | `docs/labs/lab-12/travel-assistant-evidence/README.md` |
| Метрики и поштучные ошибки Gemini | `docs/labs/lab-12/travel-assistant-evidence/results.json` |
| Поштучный разбор ошибок Gemini | `docs/labs/lab-12/travel-assistant-evidence/error-analysis.md` |
| Фактические токены и оценка стоимости | `docs/labs/lab-12/travel-assistant-evidence/cost.json` |
| Сырые zero-shot ответы Gemini | `docs/labs/lab-12/travel-assistant-evidence/zero-shot.jsonl` |
| Сырые few-shot ответы Gemini | `docs/labs/lab-12/travel-assistant-evidence/few-shot.jsonl` |
| Предсказания детерминированного baseline | `docs/labs/lab-12/travel-assistant-evidence/rules.jsonl` |
| Карточка рисков Gemini-подбора | `docs/labs/lab-12/travel-risk-card.md` |
| ADR-006: ограниченный пилот туристического поиска | `docs/adr/ADR-006.md` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python -m scripts.course.ai --dataset evals/pm-routing/dataset.jsonl --output-directory test-results/evals
.venv/bin/python -m scripts.course.travel_assistant_eval
```

---

### ЛЗ 13. Собственный ИИ-ассистент менеджера проекта

**Основной отчёт:** `docs/labs/lab-13/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-13/practice/README.md`

**Суть выполненной работы и выводы:**
Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. Реальный сборщик фактов и локальная модель сформировали два недельных черновика; числа считает Python. Сохранены обе версии промпта, ответы и машинная проверка чисел. Ни один отчёт не отправлен. Нет трёх ручных человеческих замеров и сплошного смыслового review, поэтому экономия/окупаемость null, а улучшение качества не заявлено без проверки. Обновление 30.11.2026: PM-ассистент использует исключительно Google Gemini API с экспоненциальными повторами при HTTP 429.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-13/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-13/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-13/practice/results.json` |
| weekly_status.py | `scripts/course/weekly_status.py` |
| weekly-status.yml | `.github/workflows/weekly-status.yml` |
| instructions.md | `docs/labs/lab-13/instructions.md` |
| status.md | `docs/labs/lab-13/evidence/2026-10-12/status.md` |
| verification.json | `docs/labs/lab-13/evidence/2026-10-12/verification.json` |
| status.md | `docs/labs/lab-13/evidence/2026-10-19/status.md` |
| verification.json | `docs/labs/lab-13/evidence/2026-10-19/verification.json` |
| Поутвержденческий разбор реальных ошибок | `docs/labs/lab-13/evidence/claim-review.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python -m scripts.course.weekly_status --snapshot docs/labs/evidence/github-2026-10-30.json --start 2026-10-12T00:00:00Z --end 2026-10-19T00:00:00Z --output-directory test-results/status
```

---

### ЛЗ 14. Приоритизация портфеля и статус-отчёт руководству

**Основной отчёт:** `docs/labs/lab-14/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-14/practice/README.md`

**Суть выполненной работы и выводы:**
31.10.2026 десять инициатив ЛЗ14 опубликованы отдельными карточками GitHub Project с числовым WSJF и исходными value/urgency/risk reduction/size. Настроено представление портфеля, опубликованы статус-отчёт и README Project, добавлены представления функций, ошибок, приёмки, лабораторных и зависимостей. Шесть панелей локального дашборда читают свежий API-снимок и отделяют исторический поток. По P08 готова очередь SMTP, внешняя настройка остаётся зависимостью; исходные оценки не подгонялись. WIP портфеля равен трём; запуск инициатив и решения спонсора не объявлены состоявшимися.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-14/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-14/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-14/practice/results.json` |
| initiatives.csv | `docs/labs/lab-14/initiatives.csv` |
| wsjf.json | `docs/labs/lab-14/evidence/wsjf.json` |
| wsjf.xlsx | `docs/labs/lab-14/evidence/wsjf.xlsx` |
| dashboard.py | `scripts/course/dashboard.py` |
| status.md | `docs/labs/lab-14/status.md` |
| change-plan.md | `docs/labs/lab-14/change-plan.md` |
| priorities.md | `docs/labs/lab-14/priorities.md` |
| dashboard-browser.json | `docs/labs/lab-14/evidence/dashboard-browser.json` |
| Проверка дашборда Chromium — 31.10.2026 | `docs/labs/lab-14/evidence/dashboard-browser-2026-10-31.json` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |
| Проверка Project, Wiki и дашборда — 31.10.2026 | `docs/projects/evidence/verification-2026-10-31.json` |
| Дашборд с текущими функциями и ссылками Project: Chromium | `docs/labs/lab-14/evidence/project-dashboard-browser-2026-10-31.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python -m scripts.course.prioritize --input docs/labs/lab-14/initiatives.csv --output-directory test-results/wsjf
.venv/bin/python -m scripts.course.dashboard --serve
.venv/bin/python -m scripts.course.project_sync --check --output test-results/project-check.json
```

---

### ЛЗ 15. Защита проекта и симуляция собеседования

**Основной отчёт:** `docs/labs/lab-15/README.md`  
**Учебный разбор (все шаги):** `docs/labs/lab-15/practice/README.md`

**Суть выполненной работы и выводы:**
Учебные недостающие действия разобраны в отдельном упражнении с исходными данными и расчётом; фактическая приёмка учитывается отдельно. Собраны редактируемая презентация на 15 минут, план/факт, конкретные уроки, текст 90-секундного рассказа, вопросы собеседования и проектная запись CV. Главные доказательства доступны из оглавления. Личная роль/резюме, репетиция с таймером, защита, финальная ретроспектива и профессиональный профиль требуют самих участников; они не оформлены как состоявшиеся события. Дополнительно записан и проверен резервный WebM реального smoke. Проверены 23 ссылки анонимно; 20 исходников доступны, Project требует доступа и часть UI ограничена 429. Пакет передачи дополнен общим реестром GitHub Project: отдельные карточки всех 15 ЛЗ, функций сайта, дефектов, внешних решений и портфеля. Ссылки на приватный Project требуют доступа; публичность и доступ преподавателя автоматически не менялись. Обновление 30.11.2026: портфолио, дашборд и публичный стенд sapartravel.onrender.com синхронизированы с финальным релизом Nomad Horizon 3D + Gemini API.

**Где лежат все документы и артефакты этой ЛЗ:**

| Документ / Артефакт | Точный путь в репозитории |
|---|---|
| Выполненное учебное упражнение | `docs/labs/lab-15/practice/README.md` |
| Исходные данные упражнения | `docs/labs/lab-15/practice/scenario.json` |
| Пересчитанные результаты | `docs/labs/lab-15/practice/results.json` |
| defense.pptx | `docs/labs/lab-15/defense.pptx` |
| defense-plan.md | `docs/labs/lab-15/defense-plan.md` |
| plan-vs-actual.md | `docs/labs/lab-15/plan-vs-actual.md` |
| lessons.md | `docs/labs/lab-15/lessons.md` |
| interview-and-cv.md | `docs/labs/lab-15/interview-and-cv.md` |
| final-portfolio.md | `docs/portfolio/final-portfolio.md` |
| demo.md | `docs/labs/lab-15/demo.md` |
| browser-demo.webm | `docs/labs/lab-15/evidence/browser-demo.webm` |
| demo-run.json | `docs/labs/lab-15/evidence/demo-run.json` |
| anonymous-links.json | `docs/labs/lab-15/evidence/anonymous-links.json` |
| defense.pdf | `docs/labs/lab-15/defense.pdf` |
| GitHub Project: карточки, поля и представления | `docs/projects/README.md` |
| Актуальный API-снимок GitHub Project | `docs/projects/evidence/current.json` |
| Проверка Project, Wiki и дашборда — 31.10.2026 | `docs/projects/evidence/verification-2026-10-31.json` |

**Команды воспроизведения и проверки:**
```bash
.venv/bin/python -m scripts.course.practice --check
.venv/bin/python -m scripts.course.audit --require-complete --output test-results/course-complete.json
.venv/bin/python -m scripts.course.project_sync --check --output test-results/project-check.json
```

---

## Твоя роль на защите: Owner + Fullstack + Backend Developer

На защите и собеседовании ты отвечаешь за **три связанных уровня** проекта SaparTravel. Ниже — точная карта того, что ты сделал и как это аргументировать перед комиссией.

### 1. Роль Project / Product Owner (Владелец продукта и репозитория)
- **Владение репозиторием и инфраструктурой:** настройка GitHub (`Akira-vs96/SaparTravel`), веток, защиты `main`, GitHub Projects (доска с полями `Size/Owner/Iteration`, колонками `Ready` и `Blocked`), секретов Actions, Render Free и Neon PostgreSQL.
- **Управление скоупом и приоритетами:** определение границ MVP («входит / не входит» в Уставе и SoW), фиксация архитектурных решений в `ADR-001` … `ADR-006` (выбор гибридной модели поставки, отказ от локальной Ollama в пользу Google Gemini API, ценовая политика в KZT).
- **Контроль релизов и качества:** принятие решений о релизе/откате, управление ценообразованием каталога (24 направления, реалистичные цены KZT от `249 000 ₸` до `1 290 000 ₸`), проверка честности метрик в `audit.json`.

### 2. Роль Backend Developer (Ядро FastAPI + PostgreSQL + Безопасность + ИИ)
- **HTTP-контракт и роутинг (`backend/app/api/`):** модульные роутеры `routes.py` (каталог/поиск), `commerce_routes.py` (брони, тестовые платежи, возвраты, промокоды), `identity.py` (регистрация, вход, Google OAuth2 ID Token `POST /auth/google`, смена/восстановление пароля с одноразовыми SHA-256 токенами, серверный logout через `RevokedAccessToken`), `engagement.py` (избранное, отзывы, уведомления, поддержка), `travel_assistant.py` (ИИ-подбор туров), `analytics.py`.
- **Бизнес-логика и целостность денег (`backend/app/services/`):**
  - **Серверный расчёт цены:** клиент никогда не передаёт итоговую сумму — сервер сам считает `цена_выезда × участников + допуслуги − скидка_промокода` в KZT.
  - **Защита от овербукинга:** транзакционная блокировка строк (`SELECT ... FOR UPDATE`) в PostgreSQL при резервировании мест; конкурентные тесты (`test_concurrency.py`) доказывают 0 двойных броней.
  - **Фоновый Worker (`backend/app/worker.py`):** автоматически освобождает истёкшие неоплаченные резервы (15 мин) и обслуживает очередь исходящих писем (`outbound_emails`).
- **База данных и миграции (`backend/migrations/versions/0001..0007`):** 7 последовательных Alembic-миграций на PostgreSQL 17 (Neon), включая нормализацию переводов `ru/kk/en`, политику отмен, SMTP outbox и ценовую миграцию `0007_realistic_kzt_prices.py`. Идемпотентный `seed.py` с advisory lock `pg_advisory_xact_lock`.
- **Безопасность:** пароли хэшируются `Argon2`, защита от timing-атак (`DUMMY_HASH`), `rate-limiting` на auth-эндпоинтах, аудит-лог критических действий (`audit()`), проверка Google ID token по `aud` и `email_verified`, ключи `GEMINI_API_KEY` и `SMTP_PASSWORD` хранятся строго на сервере.
- **Интеграция Google Gemini API (`travel_assistant_service.py`):** LLM переводит естественный язык в строгую JSON-схему фильтров, а FastAPI проверяет их по реальной БД — ИИ не может выдумать тур, цену или свободные места.

### 3. Роль Fullstack Developer (React 19 + Three.js 3D + E2E + DevOps)
- **Интерфейс Celestial Tian Shan (`frontend/src/`):** React 19 + Router 7 + Vite 8, единая палитра Light/Dark (`nomad-theme.css` + `styles.css`), 3 языка (`ru / kk / en`), переключатель валют отображения (`KZT / USD / EUR`), плавающая панель сравнения до 3 туров, быстрые фильтры настроения и 24 обновлённых фото.
- **3D WebGL-визуализация:** интерактивный 3D-глобус (`TravelGlobe3D.jsx`) с хабом Алматы и анимированными дугами перелётов + 3D-рельеф гор Тянь-Шаня (`MountainTerrain3D.jsx`) с graceful fallback при отключённом WebGL / `prefers-reduced-motion`.
- **Авторизация и UX:** интеграция Google Identity Services (`Auth.jsx`) с динамическим определением конфигурации через `GET /api/v1/auth/providers` + формы восстановления пароля (`Password.jsx`).
- **DevOps и тестирование:** единый `Dockerfile.public` (Nginx/FastAPI/Worker), `docker-compose.yml` для локальной разработки, GitHub Actions CI (`pytest` 245+ тестов, `alembic check`, `ruff`, `npm audit`, Playwright E2E по 45 экранам, `gitleaks`) и автоматический деплой на **Render Free + Neon Free**.

### Топ-5 вопросов комиссии к Owner / Fullstack / Backend и короткие ответы
1. **Почему модульный монолит, а не микросервисы?** — Для команды из 4 человек транзакция «резерв мест + расчёт цены + платёж» должна оставаться в одной ACID-границе PostgreSQL без распределённых саг и лишнего операционного оверхеда.
2. **Как вы гарантируете, что два туриста не купят последнее место одновременно?** — Пессимистическая блокировка в PostgreSQL (`with_for_update`) + синхронная перепроверка доступности мест + автотест `test_concurrency.py`.
3. **Почему отказались от Ollama в пользу Google Gemini API?** — Локальная 0.5B модель уступила правилам по качеству JSON, а self-hosted GPU ($64/мес) окупается только выше ~103 000 запросов/мес; Gemini 3.5 Flash Lite дал Exact Match 1.000 на dry run при цене ~$6.19 за 10 000 запросов (ADR-006).
4. **Как устроен безопасный вход через Google и сброс пароля?** — Фронтенд получает Google ID Token от Google Identity Services, бэкенд проверяет подпись/аудиторию (`aud == GOOGLE_CLIENT_ID`) и `email_verified` на сервере Google, после чего выдаёт наш JWT. Сброс пароля хранит в БД только SHA-256 хэш одноразового токена с TTL 30 мин и блокировкой строки пользователя при погашении.
5. **Что произойдёт, если Gemini API или SMTP временно упадут?** — Каталог, бронирование и оплата работают полностью автономно от Gemini; в клиенте Gemini есть retry с backoff на 429; письма сброса пароля кладутся в транзакционную таблицу `outbound_emails` с повторными попытками через Worker.
