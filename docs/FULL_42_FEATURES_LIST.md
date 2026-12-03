# Полный реестр всех 42 реализованных функций SaparTravel (До и После)

> Этот документ даёт исчерпывающий, пронумерованный от **1 до 42** перечень всех пользовательских, административных и уникальных функций веб-платформы **SaparTravel**, с разбивкой по этапам **«До» (план MVP, 15 историй)** и **«После» (расширение бэклога в GitHub Project #2, продакшен-доработки и уникальность под рынок РК)**, а также честную фиксацию **2** исключений, вынесенных за границы учебного MVP.

---

## Сводка по этапам эволюции (15 → 31 → 39 → 42)

| Этап эволюции продукта | Количество функций | Источник фиксации | Статус |
|---|---:|---|---|
| **1. Исходный план MVP («До», ЛЗ 4)** | **15** (`№ 1–15`) | `ST-01`–`ST-15` ([story-map.md](requirements/story-map.md), [items-2026-10-31.csv](projects/evidence/items-2026-10-31.csv)) | 100% реализовано |
| **2. Добавлено при сверке GitHub Project #2 («После»)** | **+16** (`№ 16–31`) | Карточки `ST-17 (#29)` и `#41`–`#55` ([projects/plan.json](projects/plan.json)) | 100% реализовано *(итого 31)* |
| **3. Финальные продакшен-доработки перед защитой («После»)** | **+8** (`№ 32–39`) | Миграция `0007`, `ticket_pdf.py`, Google OAuth2, Gmail SMTP, Three.js, Theme/Currency | 100% реализовано *(итого 39)* |
| **4. Уникальность под рынок РК `Nomad Intelligence` («После»)** | **+3** (`№ 40–42`) | `travel_intelligence.py`, `/planner`, `RoutePassport.jsx`, сплиттер бюджета | 100% реализовано *(итого **42**)* |
| **Вне учебного MVP (честные ограничения Устава)** | **2** (`ST-16`, `ST-18`) | Реальный банковский эквайринг (заменён 4242) и внешняя ERP/GDS-синхронизация | Вне границ коммерческих интеграций |

---

## Полный пронумерованный список всех 42 функций (№ 1 — № 42)

| № | Код / Issue | Название функции | Этап («До / После») | Что именно делает | Где в коде и на сайте |
|---:|---|---|---|---|---|
| 1 | `ST-01 (#13)` | **Каталог опубликованных туров** | 1. План MVP (До) | Вывод активных туров с ценой в KZT, длительностью, страной и категорией; скрытие черновиков. | [routes.py](../backend/app/api/routes.py) · `/catalog` |
| 2 | `ST-02 (#14)` | **Полнотекстовый поиск туров** | 1. План MVP (До) | Поиск по названию, направлению и описанию на RU/KK/EN без перезагрузки страницы. | [Catalog.jsx](../frontend/src/pages/Catalog.jsx) · `/catalog?q=` |
| 3 | `ST-03 (#15)` | **Фильтры цены, длительности и категорий** | 1. План MVP (До) | Фильтрация каталога по бюджету, числу дней, стране, категории и сортировке. | [routes.py](../backend/app/api/routes.py) · `/catalog` |
| 4 | `ST-04 (#16)` | **Детальная карточка тура** | 1. План MVP (До) | Программа по дням, фото, включённые услуги, отзывы и тариф в KZT. | [Trip.jsx](../frontend/src/pages/Trip.jsx) · `/trips/:slug` |
| 5 | `ST-05 (#17)` | **Выбор даты выезда (`Departure`)** | 1. План MVP (До) | Выбор конкретного выезда с датой старта и статусом набора группы. | [Trip.jsx](../frontend/src/pages/Trip.jsx) · `/trips/:slug` |
| 6 | `ST-06 (#18)` | **Контроль свободных мест и защита от овербукинга** | 1. План MVP (До) | 15-минутный холд и пессимистическая блокировка `SELECT ... FOR UPDATE` в PostgreSQL. | [commerce_service.py](../backend/app/services/commerce_service.py) · [test_concurrency.py](../backend/tests/test_concurrency.py) |
| 7 | `ST-07 (#19)` | **Регистрация и вход по email и паролю** | 1. План MVP (До) | JWT (HS256), Argon2id, `DUMMY_HASH` против timing-атак и rate limiting. | [identity.py](../backend/app/api/identity.py) · `/login` |
| 8 | `ST-08 (#20)` | **Создание и редактирование туров поставщиком** | 1. План MVP (До) | Кабинет `/vendor` для управления турами, переводами и выездами (запрет квоты < занятых). | [routes.py](../backend/app/api/routes.py) · `/vendor` |
| 9 | `ST-09 (#21)` | **Обработка входящих заявок поставщиком** | 1. План MVP (До) | Подтверждение, отклонение и отмена заявок с проверкой допустимых переходов статусов. | [commerce_routes.py](../backend/app/api/commerce_routes.py) · `/vendor`, `/manage` |
| 10 | `ST-10 (#22)` | **История заявок в личном кабинете туриста** | 1. План MVP (До) | Просмотр собственных броней, статусов (`hold`, `confirmed`, `cancelled`, `refunded`) и сумм. | [Account.jsx](../frontend/src/pages/Account.jsx) · `/account` |
| 11 | `ST-11 (#23)` | **Самостоятельная отмена заявки туристом** | 1. План MVP (До) | Отмена активной/подтверждённой заявки с возвратом свободных мест в пул выезда. | [commerce_routes.py](../backend/app/api/commerce_routes.py) · `/bookings/:id` |
| 12 | `ST-12 (#24)` | **Снятие тура с публикации администратором** | 1. План MVP (До) | Скрытие/публикация маршрутов на витрине без повреждения старых броней. | [routes.py](../backend/app/api/routes.py) · `/manage` |
| 13 | `ST-13 (#25)` | **Ролевая модель RBAC и управление ролями** | 1. План MVP (До) | Роли `traveler`, `vendor`, `admin` и запрет снятия прав у последнего администратора. | [engagement.py](../backend/app/api/engagement.py) · `/manage` |
| 14 | `ST-14 (#26)` | **Мультиязычная локализация `RU / KK / EN`** | 1. План MVP (До) | Перевод всего UI, фильтров, ошибок, паспорта маршрута и туров на 3 языка. | [i18n.js](../frontend/src/i18n.js) · шапка сайта |
| 15 | `ST-15 (#27)` | **Изолированный реестр заявок поставщика** | 1. План MVP (До) | Поставщик видит заявки только по своим турам; чужие заказы закрыты (`403 Forbidden`). | [routes.py](../backend/app/api/routes.py) · `/vendor` |
| 16 | `ST-17 (#29)` | **Отзывы о турах и премодерация** | 2. Project #2 (После) | Отзывы с оценкой 1–5 по поездкам и панель одобрения/отклонения администратором. | [engagement.py](../backend/app/api/engagement.py) · `/trips/:slug` |
| 17 | `PRJ-41 (#41)` | **Восстановление пароля с токеном SHA-256** | 2. Project #2 (После) | Одноразовый SHA-256 токен (TTL 30 мин), защита от перебора email и постановка в очередь писем. | [identity.py](../backend/app/api/identity.py) · `/forgot-password` |
| 18 | `PRJ-42 (#42)` | **Профиль, смена пароля и отзыв JWT-сессий** | 2. Project #2 (После) | Редактирование профиля, смена пароля и серверный blacklist `jti` при logout. | [Account.jsx](../frontend/src/pages/Account.jsx) · `/account` |
| 19 | `PRJ-43 (#43)` | **Постоянное избранное (Wishlist)** | 2. Project #2 (После) | Серверное хранение избранных туров туриста в PostgreSQL. | [routes.py](../backend/app/api/routes.py) · `/favorites` |
| 20 | `PRJ-44 (#44)` | **Сравнение до трёх туров** | 2. Project #2 (После) | Сопоставление 2–3 маршрутов по цене, длительности, рейтингу и условиям. | [TravelTools.jsx](../frontend/src/pages/TravelTools.jsx) · `/compare` |
| 21 | `PRJ-45 (#45)` | **Сохранённые поисковые запросы** | 2. Project #2 (После) | Быстрый возврат к сохранённым пресетам фильтров (бюджет, страна, дни). | [engagement.py](../backend/app/api/engagement.py) · `/account` |
| 22 | `PRJ-46 (#46)` | **Внутрисистемные уведомления и статус прочтения** | 2. Project #2 (После) | Лента событий по броням/возвратам/тикету со счётчиком непрочитанных. | [engagement.py](../backend/app/api/engagement.py) · `/notifications` |
| 23 | `PRJ-47 (#47)` | **Служба поддержки и SLA в рабочие минуты** | 2. Project #2 (После) | Тикеты `P1/P2/P3` с авто-расчётом срока первичного ответа по рабочему календарю. | [engagement.py](../backend/app/api/engagement.py) · `/support` |
| 24 | `PRJ-48 (#48)` | **Серверный расчёт заказа, допуслуги и промокоды** | 2. Project #2 (После) | Трансфер, питание и промокод `SAPAR10` со снепшотом итоговой суммы в `Booking`. | [Checkout.jsx](../frontend/src/pages/Checkout.jsx) · `/checkout` |
| 25 | `PRJ-49 (#49)` | **Платёжный сценарий (карта 4242, 3DS, отказ, повтор)** | 2. Project #2 (После) | Полный цикл демо-оплаты с симуляцией 3-D Secure и повторной оплатой без реальных списаний. | [commerce_routes.py](../backend/app/api/commerce_routes.py) · `/checkout` |
| 26 | `PRJ-50 (#50)` | **Возвраты (Refund) и защита от повторного возврата** | 2. Project #2 (После) | Расчёт и проведение возврата с идемпотентной блокировкой повторного возмещения. | [commerce_routes.py](../backend/app/api/commerce_routes.py) · `/bookings/:id` |
| 27 | `PRJ-51 (#51)` | **HTML-подтверждение и экспорт в календарь `.ics`** | 2. Project #2 (После) | Посадочный экран брони и выгрузка дат поездки в файл iCalendar `.ics`. | [commerce_routes.py](../backend/app/api/commerce_routes.py) · `/bookings/:id` |
| 28 | `PRJ-52 (#52)` | **Управление направлениями, категориями, услугами и промокодами** | 2. Project #2 (После) | Панель администратора для ведения всех справочников платформы. | [ManageDestinations.jsx](../frontend/src/pages/ManageDestinations.jsx) · `/manage/destinations` |
| 29 | `PRJ-53 (#53)` | **Аналитика кабинетов и экспорт CSV** | 2. Project #2 (После) | Выручка, конверсия броней и нагрузка по направлениям с выгрузкой CSV. | [analytics.py](../backend/app/api/analytics.py) · `/manage` |
| 30 | `PRJ-54 (#54)` | **Монитор почтовой очереди администратора и повтор** | 2. Project #2 (После) | Контроль статусов таблицы `outbound_emails` и принудительный retry отправки. | [MailDelivery.jsx](../frontend/src/pages/MailDelivery.jsx) · `/manage/mail` |
| 31 | `PRJ-55 (#55)` | **ИИ-консультант на Gemini API + рекомендации** | 2. Project #2 (После) | Диалоговый подбор через Gemini `gemini-3.5-flash-lite` -> JSON-фильтр -> SQL-выдача PostgreSQL. | [travel_assistant.py](../backend/app/api/travel_assistant.py) · `/assistant`, `/recommendations` |
| 32 | `PROD-32` | **Нативный PDF-билет (`ticket.pdf`) с векторным QR** | 3. Прод-доработки (После) | Генерация офлайн-ваучера на `fpdf2` (`DejaVuSans`, RU/KK/EN/`₸`) с векторным QR из `sha256`. | [ticket_pdf.py](../backend/app/services/ticket_pdf.py) · `/api/v1/bookings/:id/ticket.pdf` |
| 33 | `PROD-33` | **Реальный вход через Google Sign-In (OAuth 2.0 In production)** | 3. Прод-доработки (После) | Вход через любой Google-аккаунт с серверной проверкой токена через `tokeninfo`. | [identity.py](../backend/app/api/identity.py) · `/login` |
| 34 | `PROD-34` | **Реальный Gmail SMTP через Transactional Outbox** | 3. Прод-доработки (После) | Доставка писем через `smtp.gmail.com:587` (`STARTTLS`) и фоновый `worker.py`. | [mail_service.py](../backend/app/services/mail_service.py) · [worker.py](../backend/app/worker.py) |
| 35 | `PROD-35` | **Двойная тема Light / Dark (`Celestial Tian Shan`)** | 3. Прод-доработки (После) | Переключение светлой и тёмной палитры оформления с контрастом WCAG >= 4.5:1. | [nomad-theme.css](../frontend/src/nomad-theme.css) · [Layout.jsx](../frontend/src/components/Layout.jsx) |
| 36 | `PROD-36` | **Интерактивный 3D-глобус Алматы и 3D-горы Тянь-Шаня** | 3. Прод-доработки (После) | WebGL-сцены на `Three.js` с очисткой GPU-памяти `dispose()` и fallback без WebGL. | [TravelGlobe3D.jsx](../frontend/src/components/TravelGlobe3D.jsx) · [MountainTerrain3D.jsx](../frontend/src/components/MountainTerrain3D.jsx) |
| 37 | `PROD-37` | **Валюты `KZT / USD / EUR` и миграция `0007`** | 3. Прод-доработки (После) | Конвертация витрины в 3 валютах + реалистичные цены 24 туров (`249k–1,29M ₸`). | [i18n.js](../frontend/src/i18n.js) · [0007_realistic_kzt_prices.py](../backend/migrations/versions/0007_realistic_kzt_prices.py) |
| 38 | `PROD-38` | **Плавающая панель сравнения, теги настроения и Share** | 3. Прод-доработки (После) | Быстрый отбор до 3 туров на лету, фильтры настроения и кнопка «Поделиться маршрутом». | [Catalog.jsx](../frontend/src/pages/Catalog.jsx) · [Trip.jsx](../frontend/src/pages/Trip.jsx) |
| 39 | `PROD-39` | **Живое управление администраторами и аудит с `request_id`** | 3. Прод-доработки (После) | Администрирование и полная трассировка критичных операций на живом Render + Neon. | [Manage.jsx](../frontend/src/pages/Manage.jsx) · [engagement_service.py](../backend/app/services/engagement_service.py) |
| 40 | `UNIQ-40` | **Конструктор экспедиций `Nomad Expedition Planner`** | 4. Уникальность РК (После) | SVG-радар перелётов из Алматы + фильтры безвизового режима РК, прямых рейсов и сезона. | [ExpeditionPlanner.jsx](../frontend/src/pages/ExpeditionPlanner.jsx) · `/planner` |
| 41 | `UNIQ-41` | **Цифровой «Паспорт маршрута» (`Route Passport`) и умный чек-лист сборов** | 4. Уникальность РК (После) | Виза для РК, часы лёта из Алматы, высота, сложность 1–5, 12 мес. сезона, офлайн-совет и чек-лист в `localStorage`. | [RoutePassport.jsx](../frontend/src/components/RoutePassport.jsx) · [travel_intelligence.py](../backend/app/services/travel_intelligence.py) |
| 42 | `UNIQ-42` | **Калькулятор разделения бюджета на компанию (`Group Cost Splitter`)** | 4. Уникальность РК (После) | Серверный расчёт на 1/2/4/6 туристов с допуслугами и `SAPAR10` + копирование сметы для друзей в 1 клик. | [intelligence.py](../backend/app/api/intelligence.py) · [RoutePassport.jsx](../frontend/src/components/RoutePassport.jsx) |

---

## Что честно осталось за границами учебного MVP (2 интеграции)

| Код / Issue | Функция | Статус | Причина и ссылка на артефакт |
|---|---|---|---|
| `ST-16 (#28 / #11)` | Прямой банковский интернет-эквайринг со списанием живых денег | `Partial` | Демо-карта `4242`, 3DS, отказ и возвраты работают; живые платежи запрещены учебным Уставом до договора PCI DSS (`P09`). См. [project-charter.md](project-charter.md) |
| `ST-18 (#30)` | Внешняя двусторонняя ERP/GDS-синхронизация сторонних туроператоров | `Not started` | Требует коммерческих API партнёров и декомпозиции `L`; вынесена за пределы MVP. См. [story-map.md](requirements/story-map.md) |

> Этот же полный пронумерованный реестр (`1–42`) встроен напрямую в Word-отчёты [ЛЗ_04](word_reports/ЛЗ_04_Story_Map_бэклог_и_спецификация_НФТ.docx), [ЛЗ_05](word_reports/ЛЗ_05_WBS_план_релизов_и_карта_зависимостей.docx) и [ЛЗ_15](word_reports/ЛЗ_15_Итоговая_защита_портфолио_уроки_и_резюме.docx).
