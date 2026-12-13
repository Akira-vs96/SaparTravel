# Аудит проекта SaparTravel (12.12.2026)

## Состояние репозитория
- Ветка `main` локально: ahead 1 (3642611, аннотации ЛЗ12, PR #87 открыт) / behind 5 от `origin/main` (f429f01 и др.: валидация travelers #39, kk aboutTitle #40, DORA-документы, header overflow, CI timeout). Pull не выполнялся. Скриншоты сделаны с локального кода.
- Пользовательские незакоммиченные изменения (README.md, docs/README.md, docs/lab-6-customer-slide.pptx, docs/lab-8/…xlsx, load/k6/catalog-health.js, docs/PM_DEFENSE.md, docs/QA_DEFENSE.md) не трогались.
- Мои изменения кода: `frontend/src/pages/Manage.jsx`, `frontend/src/i18n.js`, `backend/app/seed_data.json`, новая миграция `backend/migrations/versions/0008_patagonia_photo.py`. Новые папки: `report/`, `screenshots/`, `documentation/`. Коммитов и push нет.

## GitHub (публичный API)
- 96 коммитов в origin/main: Akira-vs96 84, Amir 7, Bibinurb 2, Copilot 2, aidarrnara 1.
- PR: 4 (#31, #38 слиты; #86 закрыт без слияния — проверка блокировки при красном CI; #87 открыт).
- CI: 97 запусков (70 success, 26 failure, 1 cancelled); последний 04.12 — все 6 jobs зелёные (run 47298233804).
- Deploy public site: 41 запуск (29 success, 12 skipped, 0 failure).
- «Weekly status draft» падает (04.12 и 12.12).
- Репозиторий публичный (ЛЗ2 требовала private). GitHub Project №2 приватный (404 без входа).
- Защита main: обязательные проверки backend, frontend, browser, course, security, containers; strict; прямой push администратора разрешён.

## Артефакты 15 ЛЗ
66 обязательных артефактов: 56 «Дайын», 9 «Ішінара орындалған», 1 «Тексеру мүмкін емес», 0 «Жоқ». Детально — `report/artifact_checklist.xlsx` и Приложение А отчёта.

Частично выполнено: 2 интервью (не проведены), planning poker (учебный пример), WIP-доска/throughput/cycle time/CFD/ретро (симуляция), UAT (самоприёмка PO, нет независимой), автоматизация ЛЗ13 (workflow падает), презентация (только на русском). Не проверяемо: доска Project (приватная).

## Архитектура (по коду)
37 таблиц БД, 91 декоратор маршрутов API, 8 миграций Alembic, i18n 583 ключа × 3 языка, frontend ≈10,8 тыс. строк, backend ≈6,5 тыс. строк, 754 отслеживаемых файла.
