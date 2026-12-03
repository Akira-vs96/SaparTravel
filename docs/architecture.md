# Архитектура продукта и материалов курса

Версия 03.12.2026. Точки входа: [продукт](../README.md), [оглавление документации](README.md),
[таблица реализации 15 ЛЗ](LABS_IMPLEMENTATION_TABLE.md), [15 лабораторных](labs/README.md), [проверки релиза](verification-results.md).

## Границы

```mermaid
flowchart LR
  Visitor[Турист / поставщик / администратор] --> Web[React 19 + Three.js 3D: Celestial Tian Shan UI]
  Web --> Proxy[Nginx / Vite proxy / Render]
  Proxy --> API[FastAPI: JWT + Google OAuth2 + RBAC]
  API --> Services[Catalog / Commerce / PDF Ticket / Engagement / Gemini Concierge]
  Services --> DB[(PostgreSQL 17 / Neon: ACID + FOR UPDATE + 7 Alembic)]
  Services --> Gemini[Google Gemini API: подбор туров без галлюцинаций]
  Services --> GoogleAuth[Google tokeninfo OAuth2]
  Worker[Worker: 15-мин резервы и Outbox SMTP] --> Services
  API --> Mail[Mail delivery: outbound_emails Outbox]
  Mail --> DB
  Worker --> Mail
  Mail --> SMTP[Gmail SMTP: smtp.gmail.com:587 STARTTLS]
  Ops[CI/CD GitHub Actions + Playwright + backup/restore] --> Proxy
  Ops --> DB
  Course[Инструменты курса] --> GitHub[GitHub: задачи, переходы, CI, deployments]
  Course --> GeminiCourse[Google Gemini API: evals ЛЗ12 и PM-черновики ЛЗ13]
  Course --> Evidence[Снимки фактов и расчёты ЛЗ]
  Evidence --> Reports[15 отчётов, презентации и дашборд]
```

Модульный монолит сохраняет одну транзакционную границу бронирования, оплаты
и мест (`SELECT ... FOR UPDATE`). Отдельные микросервисы для лабораторных не требуются. Расчёты курса
не импортируются приложением и не имеют доступа к рабочей БД.

## Структура репозитория

| Каталог | Назначение |
|---|---|
| `backend/app/` | Модульный монолит FastAPI: `api/` (REST, Google OAuth2, Gemini), `services/` (цены KZT, `ticket_pdf.py`, `mail_service.py`), `domain/` (SQLAlchemy 2), `adapters/`, `worker.py` |
| `backend/migrations/` | 7 последовательных миграций Alembic PostgreSQL 17 (`0001` .. `0007_realistic_kzt_prices`) |
| `backend/tests/` | 246+ автотестов pytest (бронирования, `test_concurrency.py`, Google Auth, PDF, SMTP, RBAC) |
| `frontend/src/` | React 19 + Router 7 + Vite 8 + Three.js (`TravelGlobe3D.jsx`, `MountainTerrain3D.jsx`), Light/Dark (`nomad-theme.css`), `ru/kk/en`, `KZT/USD/EUR` |
| `tests/` | Браузерные E2E и визуальные проверки Playwright (`360/768/1440px × ru/kk/en`) |
| `docs/` | Единая документация ([оглавление](README.md)): `labs/`, `adr/`, `requirements/`, `plan/`, `security/`, `qa/`, `ops/`, `projects/`, `portfolio/`, `archive/` |
| `scripts/` | Скрипты эксплуатации, деплоя, генерации презентаций и `scripts/course/` (инструменты 15 ЛЗ) |
| `notebooks/`, `evals/`, `data/` | Воспроизводимые расчёты Монте-Карло (ЛЗ 6), наборы evals (ЛЗ 12) и исходные данные |
| `.github/workflows/` | CI/CD (`ci.yml`, `deploy-public.yml`, `service-level-acceptance.yml`, `weekly-status.yml`) |
| `Dockerfile.public`, `docker-compose.yml`, `render.yaml` | Контейнеризация для локального запуска и продакшена Render + Neon |

| Слой | Основной каталог | Ответственность |
|---|---|---|
| Интерфейс | [frontend/src/pages](../frontend/src/pages/), [components](../frontend/src/components/) | Сценарии пользователя, ru/kk/en, доступность; без самостоятельного пересчёта денег |
| HTTP | [backend/app/api](../backend/app/api/) | Схемы, роли, владение, HTTP-ответы |
| Прикладные правила | [backend/app/services](../backend/app/services/) | Серверная цена, резерв, возврат, поддержка, поиск |
| Данные | [domain](../backend/app/domain/), [migrations](../backend/migrations/) | Ограничения БД и исторические снимки; миграции добавляются последовательно |
| Интеграции | [adapters](../backend/app/adapters/), [mail service](../backend/app/services/mail_service.py) | Тестовый платёжный провайдер; SMTP с очередью и повторами, отдельный частный локальный почтовый режим |
| Эксплуатация | [scripts](../scripts/), [ops](ops/) | Проверки сервиса, backup/restore, отчёт SLI и расписания |
| Курс | [scripts/course](../scripts/course/), [docs/labs](labs/) | Получение фактов, расчёты и отчёты; отдельная команда запуска |

## Архитектура документов

У каждой ЛЗ есть `docs/labs/lab-NN/README.md`: цель, результат, собственные
артефакты, команды, незавершённые требования. Подробные общепроектные документы
сохраняют единственный основной экземпляр по тематике: `requirements`, `plan`,
`security`, `qa`, `ops`, `adr`. Отчёт ЛЗ ссылается на него, а не копирует.
Пакет ЛЗ8 остаётся в историческом `docs/lab-8`, чтобы сохранить действующие ссылки.

| Вид | Место | Правило |
|---|---|---|
| Требования методички | [manifest.json](labs/manifest.json) | Один ID на каждый нумерованный шаг; исходник и его SHA-256 |
| Отчёт отдельной ЛЗ | `docs/labs/lab-NN/README.md` | Вход, метод, результат, доказательства, границы |
| Снимки источников | [общие факты](labs/evidence/), `lab-NN/evidence` | Дата получения, источник, параметры; секреты исключены |
| GitHub Project | [реестр и инструкция](projects/README.md), [план](projects/plan.json), [актуальный снимок](projects/evidence/current.json) | Один общий источник карточек/полей/представлений; ЛЗ2/4/9/10/11/14/15 ссылаются на него |
| Данные расчётов | [data/labs](../data/labs/) | Наблюдения отделены от оценок и допущений |
| Notebook / eval | [notebooks](../notebooks/), [evals](../evals/) | Воспроизводимый запуск, версия, параметры и сырые ответы |
| Историческая версия | `lab-NN/archive` | Не становится актуальным фактом; дата сохранена |
| Выполненное учебное упражнение | `lab-NN/practice/`, [модель ЛЗ9](labs/lab-09/simulation/) | Сценарий, расчёт и разбор; SIM-участники и события отделены от фактических подтверждений |
| Навигация | [оглавление](labs/README.md), [портфолио](portfolio/final-portfolio.md) | Ссылки на все 15 работ и общий статус |

## Направление данных и проверка

`github_facts` только читает API. `metrics` считает поток и DORA; зелёный CI
не превращается в deployment. `forecast` использует наблюдаемую недельную
историю. `ai` хранит ответы и серверные token counts; разметка ассистентом
не объявляется человеческим эталоном. `weekly_status` пишет черновик в файл,
не отправляет его заказчику. `dashboard` читает зафиксированные результаты,
не создаёт факты и не меняет туристическое приложение.

`project_sync` сверяет GitHub Project с явным реестром. По умолчанию он только
читает; `--apply` обновляет собственные разделы issues, поля, представления
и статус-отчёт, сохраняя исходные сообщения. `--check` требует точного
повторного чтения результата, отсутствия незаполненных работ и дубликатов.
Автоматические закрытия и восстановление исторических дат не выполняются.
Дашборд читает свежий снимок Project и отдельно исторические измерения ЛЗ9;
техническая реализация показана отдельно от приёмки.

`scripts.course.audit` проверяет структуру и ссылки отдельно от завершения
курса. С `--require-complete` он возвращает ошибку, пока отсутствуют интервью,
независимая разметка, UAT или другие обязательные подтверждения людей.
Текст каждого требования сверяется с непустым OOXML-абзацем исходной методички;
включаются текст таблиц и сохранённые правки, которые обычный `paragraph.text`
может не показать. Индексация явно задана в manifest.

`scripts.course.practice` пересчитывает [учебный комплект](labs/course-completion.md)
и сопоставляет артефакты всем 275 шагам ЛЗ. С `--check` он проверяет актуальность
сценария, кода и результата без записи. Этот режим не выдаёт учебную модель за
проведённое человеческое событие. Два административных требования находятся
в [листе сдачи](labs/submission.md); продукт не импортирует инструменты курса.

Крупные финансовые XLSX/ODS, DOCX и презентации — публикуемые представления
расчёта. Источник чисел и дата версии указываются в отчёте ЛЗ; бюджетный план
не заменяет бухгалтерский факт. Изменение учебного документа не меняет
порогов эксплуатационного SLA задним числом.
