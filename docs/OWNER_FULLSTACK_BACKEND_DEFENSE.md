# Личный гайд защиты: Owner + Fullstack + Backend Developer (SaparTravel)

Единый справочник для индивидуальной защиты и технического собеседования по проекту **SaparTravel** (`https://sapartravel.onrender.com` · `github.com/Akira-vs96/SaparTravel`).

Содержит:
1. **Все ключевые термины и механизмы**, которые должен знать **Owner / Fullstack / Backend**.
2. **Карту показа «Что спросят → Что ответить → Где открыть и показать»** (точные пути к коду, документам ЛЗ 1–15 и живым страницам).
3. **Готовую презентацию** по твоей роли: `docs/labs/lab-15/owner-fullstack-backend-defense.pptx` и `.pdf`.

---

## 1. Твоя зона ответственности в одном абзаце (90-секундный питч)

> «В проекте **SaparTravel** я выполнял роли **Owner, Fullstack и Backend Developer**. Как владелец продукта я зафиксировал границы MVP, архитектуру (`ADR-001`–`ADR-006`), настроил GitHub Projects, CI/CD и облачную инфраструктуру Render + Neon PostgreSQL. Как Backend-разработчик я спроектировал модульный монолит на **FastAPI + SQLAlchemy 2 + Alembic** (7 миграций), серверный расчёт цен в KZT, защиту от овербукинга через `SELECT ... FOR UPDATE`, безопасную авторизацию (JWT с серверным logout, Argon2, реальный **Google Sign-In OAuth2**, реальное восстановление пароля через **Gmail SMTP** + Outbox Worker), интеграцию **Google Gemini API** для подбора туров и нативную генерацию **PDF-билетов** с QR-матрицей. Как Fullstack-разработчик я реализовал интерфейс **Celestial Tian Shan** на **React 19 + Vite 8 + Three.js** (интерактивный 3D-глобус из Алматы и 3D-рельеф Тянь-Шаня, Light/Dark, `ru/kk/en`, `KZT/USD/EUR`) и довёл покрытие до **246+ автотестов pytest**, **Playwright E2E по 45 экранам** и **0 high-уязвимостей**».

---

## 2. Словарь терминов, которые нужно уверенно объяснять

### А. Owner / PM-термины
| Термин | Что это значит простыми словами | Где в SaparTravel |
|---|---|---|
| **Scope (Входит / Не входит)** | Жёсткая граница проекта, защищающая от расползания задач | Устав (`docs/labs/lab-03/`), SoW (`docs/labs/lab-08/`) |
| **MVP (Walking Skeleton)** | Минимальный, но полностью работающий сквозной путь пользователя | Поиск → Бронь → Тестовая оплата → PDF-билет |
| **ADR (MADR)** | Запись важного решения с отвергнутыми вариантами и последствиями | `docs/adr/ADR-001.md` … `ADR-006.md` |
| **TCO / ROI / NPV** | Полная стоимость за 3 года / окупаемость / дисконтированный поток | `docs/finmodel.ods`, `docs/lab-8/` |
| **Cost of Delay** | Потери за каждый месяц задержки запуска (`Годовой эффект / 12`) | `docs/labs/lab-03/`, переговоры в `lab-14/` |
| **Монте-Карло (P50 / P85)** | 10 000 симуляций сроков по историческому `throughput` (с нулями!) | `notebooks/lab-6-monte-carlo.ipynb`, `docs/figures/` |
| **RAID & EMV** | Реестр рисков/допущений/проблем/зависимостей; `EMV = Σ(P × I) = 62 ч` | `docs/security/raid.md`, `docs/labs/lab-07/` |
| **SLI / SLO / SLA / Error Budget** | Метрика / внутренняя цель (`99%`) / внешний договор / запас простоя (~3 ч/мес) | `docs/labs/lab-08/`, `docs/labs/lab-11/` |
| **WSJF & WIP** | Приоритизация `(Ценность + Срочность + Риск) / Размер` и лимит задач в работе | `docs/labs/lab-09/`, `docs/labs/lab-14/` |
| **DORA** | 4 метрики поставки: Deployment Frequency, Lead Time, CFR, MTTR | `docs/labs/evidence/github-2026-11-30.json`, `lab-10/` |

### Б. Backend-термины
| Термин | Что это значит простыми словами | Где показать в коде |
|---|---|---|
| **Модульный монолит** | Один сервис, разбитый на слои `api / services / domain / adapters` ради ACID-транзакций | `backend/app/` (`docs/architecture.md`) |
| **ACID и `SELECT ... FOR UPDATE`** | Пессимистическая блокировка строки выезда в PostgreSQL — 0 овербукингов при пике | `backend/app/services/commerce_service.py`, `test_concurrency.py` |
| **Alembic-миграции** | Версионирование схемы и данных БД (`0001` → `0007`, включая `0007_realistic_kzt_prices.py`) | `backend/migrations/versions/` |
| **Идемпотентность** | Повторный запуск не создаёт дублей (`pg_advisory_xact_lock` в `seed.py`, повтор платежа) | `backend/app/seed.py`, `backend/tests/test_seed.py` |
| **JWT + Server-side Logout** | Подписанный токен + таблица `RevokedAccessToken` (чёрный список `jti` при выходе) | `backend/app/core/security.py`, `backend/app/api/identity.py` |
| **Argon2 + `DUMMY_HASH`** | Криптостойкое хэширование паролей + одинаковое время ответа против timing-атак | `backend/app/core/security.py`, `identity.py` |
| **RBAC** | Ролевой доступ: `traveler`, `vendor` (только свои туры), `admin` (полное управление) | `backend/app/core/security.py` (`Admin`, `Manager`, `CurrentUser`) |
| **Google OAuth2 ID Token** | Бэкенд проверяет Google JWT на `oauth2.googleapis.com/tokeninfo` по `aud` и `email_verified` | `backend/app/api/identity.py` (`POST /auth/google`), `test_google_auth.py` |
| **Outbox + Worker + SMTP** | Письма сброса пароля пишутся в `outbound_emails` в транзакции; `worker.py` шлёт их по Gmail STARTTLS (587) и снимает истёкшие резервы | `backend/app/worker.py`, `backend/app/services/mail_service.py` |
| **SHA-256 Reset Token + TTL** | В БД хранится только хэш одноразового токена сброса на 30 мин (`PasswordReset`) | `backend/app/api/identity.py` (`/forgot-password`, `/reset-password`) |
| **Structured JSON (Gemini API)** | ИИ возвращает только JSON-фильтры; цены и места отдаёт PostgreSQL; retry с backoff на `429` | `backend/app/services/travel_assistant_service.py`, `scripts/course/gemini_api.py` |
| **Нативный PDF (`fpdf2`)** | Генерация PDF-билета в памяти со встроенными TTF-шрифтами DejaVu (`ru/kk/en/₸`) и QR-матрицей | `backend/app/services/ticket_pdf.py`, `test_ticket_pdf.py` |

### В. Fullstack & DevOps-термины
| Термин | Что это значит простыми словами | Где показать |
|---|---|---|
| **SPA (React 19 + Router 7)** | Одностраничное приложение без перезагрузок + `AppContext` (`user`, `lang`, `theme`, `currency`) | `frontend/src/main.jsx`, `frontend/src/context.jsx` |
| **Design System & CSS Variables** | Единая палитра **Celestial Tian Shan** (`Light` / `Dark` через `[data-theme="dark"]`) | `frontend/src/nomad-theme.css`, `frontend/src/styles.css` |
| **Three.js / WebGL 3D** | 3D-глобус с дугами из Алматы + 3D-рельеф Тянь-Шаня, `dispose()` памяти и fallback без WebGL | `TravelGlobe3D.jsx`, `MountainTerrain3D.jsx` |
| **Multi-stage Docker** | Этап 1 (Node 22 собирает React) → Этап 2 (Python 3.12-slim запускает FastAPI + статику + Worker) | `Dockerfile.public`, `docker-compose.yml` |
| **CI/CD (GitHub Actions)** | Автопроверки на каждый push → автодеплой на **Render Free + Neon PostgreSQL** | `.github/workflows/ci.yml`, `deploy-public.yml`, `render.yaml` |
| **Пирамида тестов + ИБ** | `pytest` (246+ тестов) + `Playwright E2E` (45 экранов) + `k6` + `ruff` + `npm audit` (0 high) + `gitleaks` + `Trivy` | `backend/tests/`, `tests/`, `.github/workflows/ci.yml` |

---

## 3. Карта показа на защите: «Что спросят → Куда кликнуть и показать»

| Вопрос комиссии | Что открыть прямо на экране | Короткий тезис ответа |
|---|---|---|
| «Покажите живой сайт и 3D» | `https://sapartravel.onrender.com` | Вращаем 3D-глобус Алматы, переключаем Light/Dark, язык `RU/ҚАЗ/EN`, валюту `KZT/USD/EUR` |
| «Как работает ИИ? Без Ollama?» | `https://sapartravel.onrender.com/assistant` + `backend/app/services/travel_assistant_service.py` | Работает **Google Gemini API** (`gemini-3.5-flash-lite`); ИИ извлекает JSON-фильтры, а туры и цены отдаёт PostgreSQL |
| «Работает ли реальный вход через Google и сброс пароля?» | `https://sapartravel.onrender.com/login` + `/api/v1/auth/providers` + `backend/app/api/identity.py` | Google OAuth в статусе **In production** (`google_enabled: true`), письма идут через реальный **Gmail SMTP** (`email_recovery_mode: "smtp"`) |
| «Покажите бронирование и билет» | `/trips/almaty-lakes-and-canyons` → оплата `•••• 4242` → **«Скачать PDF-билет»** | Серверный расчёт KZT, защита от овербукинга `FOR UPDATE`, скачивается нативный PDF с QR-матрицей и поддержкой `₸` |
| «Как устроена админка и роли?» | `https://sapartravel.onrender.com/manage` | Роли `traveler / vendor / admin`, управление турами, бронями, промокодами, пользователями и CSV-аналитикой |
| «Как проверяется качество и CI/CD?» | GitHub Actions (`ci.yml` + `deploy-public.yml`) + `docs/labs/evidence/github-2026-11-30.json` | 246+ тестов `pytest`, `alembic check`, Playwright (360/768/1440px × 3 языка), `npm audit` = 0, `gitleaks`, автодеплой на Render |
| «Где все 15 лабораторных и портфолио?» | `docs/FULL_LABS_REPORT_MAP.md` + `docs/CHEATSHEET_15_LABS.md` + `docs/labs/dashboard.html` | Все 15 ЛЗ, `275/275` шагов методички (`practice --check`), честный аудит `audit.json` |
| «Покажите финансы и Монте-Карло» | `docs/finmodel.ods`, `docs/lab-8/`, `notebooks/lab-6-monte-carlo.ipynb` | TCO на 3 года, анализ чувствительности, 10 000 прогонов Монте-Карло с зерном 42 и нулевыми неделями |

---

## 4. Команды для локальной демонстрации (запасной план, если нет сети)

```bash
# 1. Поднять весь проект локально (PostgreSQL + FastAPI + Worker + Frontend):
docker compose up --build -d
# Сайт: http://localhost:5173  |  Swagger API: http://localhost:8000/docs

# 2. Запустить локальный дашборд всех 15 ЛЗ:
.venv/bin/python -m scripts.course.dashboard --serve
# Дашборд: http://127.0.0.1:18088

# 3. Прогнать все автопроверки и тесты прямо перед комиссией:
.venv/bin/python -m pytest -q backend/tests/ tests/
.venv/bin/python -m scripts.course.practice --check
```
