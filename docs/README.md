# Документация SaparTravel — карта каталогов

> Единая точка входа в документацию продукта и 15 лабораторных работ курса.
> Живой продакшен: **https://sapartravel.onrender.com** · Корень проекта: [README.md](../README.md)

## 1. Главные документы для защиты

| Документ | Назначение |
|---|---|
| [LABS_IMPLEMENTATION_TABLE.md](LABS_IMPLEMENTATION_TABLE.md) | **Полная таблица реализации всех 15 ЛЗ и кода**, План vs Факт и FAQ (23 вопроса комиссии) |
| [OWNER_FULLSTACK_BACKEND_DEFENSE.md](OWNER_FULLSTACK_BACKEND_DEFENSE.md) | **Личный README для защиты Owner / Fullstack / Backend Developer** (термины + карта показа) |
| [PM_DEFENSE.md](PM_DEFENSE.md) | **Гайд защиты IT Project Manager / Delivery Manager** (цифры, термины, вопросы, слабые места) |
| [QA_DEFENSE.md](QA_DEFENSE.md) | **Гайд защиты QA Engineer** (прогоны, термины, разбор дефекта, вопросы) |
| [labs/lab-15/owner-fullstack-backend-defense.pdf](labs/lab-15/owner-fullstack-backend-defense.pdf) | **Личная 10-слайдовая презентация Owner / Fullstack / Backend** ([PPTX](labs/lab-15/owner-fullstack-backend-defense.pptx)) |
| [labs/lab-15/defense.pdf](labs/lab-15/defense.pdf) | **Командная 12-слайдовая презентация по 15 ЛЗ** ([PPTX](labs/lab-15/defense.pptx)) |
| [FULL_LABS_REPORT_MAP.md](FULL_LABS_REPORT_MAP.md) | Подробный отчёт и карта всех файлов по ЛЗ 1–15 |
| [CHEATSHEET_15_LABS.md](CHEATSHEET_15_LABS.md) | Шпаргалка по терминам, формулам и расчётам курса |
| [portfolio/final-portfolio.md](portfolio/final-portfolio.md) | Итоговое портфолио проекта |

## 2. Структура папок `docs/`

| Каталог / файл | Что внутри |
|---|---|
| [labs/](labs/README.md) | Все 15 лабораторных (`lab-01` .. `lab-15`), `manifest.json`, `dashboard.html`, `course-completion.md`, `submission.md` |
| [adr/](adr/ADR-001.md) | Архитектурные решения `ADR-001` .. `ADR-006` (включая переход с Ollama на Google Gemini API — [ADR-006](adr/ADR-006.md)) |
| [architecture.md](architecture.md) | Архитектура модульного монолита, БД, интеграций (Google OAuth2, Gmail SMTP, Gemini API, PDF) и документов |
| [postgresql-schema.md](postgresql-schema.md), [er-model.md](er-model.md) | Схема PostgreSQL 17, ER-модель и правила бронирования (`SELECT ... FOR UPDATE`) |
| [requirements/](requirements/story-map.md) | Story Map (15 MVP + 3 после MVP), стейкхолдеры, интервью, план коммуникаций, НФТ |
| [plan/](plan/wbs.md) | WBS (20 пакетов, 171 ч), RACI, карта зависимостей, `.ics`, Draw.io диаграммы |
| [security/](security/raid.md) | RAID-реестр (20 рисков, EMV 62 ч), модель угроз STRIDE, чек-лист соответствия, отчёты Trivy/Gitleaks |
| [qa/](qa/test-plan.md) | План тестирования, UAT-протокол, постмортем, аудит доступности и безопасности |
| [ops/](ops/free-hosting.md) | Render + Neon хостинг, runbook, SLA/SLO, мониторинг, почтовая доставка, нагрузочные проверки |
| [projects/](projects/README.md) | Реестр GitHub Project #2 (`plan.json`, 81 работа, 9 представлений, правила доски) |
| [lab-8/](lab-8/README.md) | Исторический пакет Рубежного контроля 1 (SoW, бюджет 12 мес., финмодель, защита РК-1) |
| [archive/](archive/promt1.md) | Исходное задание (`promt1.md`) и силлабус курса, вынесенные из корня репозитория |
| [project-charter.md](project-charter.md), [sow-sla-slo-sli.md](sow-sla-slo-sli.md), [finmodel.ods](finmodel.ods) | Устав, SoW/SLA/SLO/SLI и базовая финансовая модель |
| [verification-results.md](verification-results.md), [implementation-plan.md](implementation-plan.md) | Журнал проверок релизов и план реализации |
