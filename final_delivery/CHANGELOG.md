# CHANGELOG — 13.12.2026 (не закоммичено; база: локальный HEAD 3642611 + 5 коммитов origin/main, применённых без коммита)

## Сайт и локализация
- `frontend/src/i18n.js`: единый казахский глоссарий (Басқару панелі, Брондау, Туроператор, ЖИ-кеңесші, Сүзгі, Пікірлер, Менің брондауларым…); свои форматтеры kk для дат («26 желтоқсан 2026 ж.», «12 желтоқсан 2026 ж., 14:05») и денег («249 000 ₸»); новые ключи `manageBookings`, `recommendationsEyebrow`.
- `Assistant.jsx` (бюджет через `formatNumber`), `BookingDetail.jsx`, `Home.jsx`, `TravelTools.jsx` («2 адам» вместо «2 саяхатшылар саны»), `Support.jsx` (разделитель приоритета и времени), `Manage.jsx` (вкладка «Брондаулар»), `ManageExtras.jsx` и `backend/app/api/engagement.py` (в модерации показывается название тура на языке интерфейса), `Recommendations.jsx` (локализованный eyebrow).
- Backend: казахские сообщения по глоссарию (`commerce_service`, `travel_intelligence`, `catalog_service`, `engagement_service`, `recommendation_service`, `commerce_routes`); казахский демо-контент в `demo.py`.
- Миграция `0009_kazakh_demo_content` (только точные строки seed, обратимая).
- Локальная БД: 3 тура, созданных тестом 12.12, архивированы (не публичный сайт).

## Автоматизация
- `scripts/course/gemini_api.py`: пустой `GEMINI_MODEL` → модель по умолчанию (причина падения Weekly status с 27.11).
- `.github/workflows/weekly-status.yml`: явная ошибка, если нет секрета `GEMINI_API_KEY`.
- Новый `tests/course/test_gemini_api.py` (3 теста); `tests/browser_management.py` обновлён под локализованные карточки.

## Документы
- `docs/labs/lab-15/defense.pptx` + `.pdf`: новая казахская презентация (14 слайдов), генератор `report/tools/build_defense_deck.js`.
- Отчёт `report/IT_zhobalardy_baskaru_final_report.docx/.pdf`: факты обновлены, рис. 48–49 — реальные слайды, 5 заглушек вместо 6, статусы ЛЗ согласованы (11 готово / 4 частично), глоссарий.
- `report/artifact_checklist.xlsx`: 57 Дайын / 8 Ішінара / 1 Тексеру мүмкін емес.
- `team_action_required/` (10 документов + RU-инструкция), `documentation/` обновлена, доказательства в `documentation/evidence/`.
- `report/tools/capture_screenshots.py`: исправлен путь, метрика переполнения, Chromium `--lang=kk-KZ`.
