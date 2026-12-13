# Скриншоты и изображения SaparTravel

Все скриншоты страниц сделаны на **казахской** версии сайта (12.12.2026), локальный Docker (`http://localhost:5173`), кроме помеченных `public` (https://sapartravel.onrender.com). Лог съёмки: `shots-log.json` (язык, размер, ошибки консоли/HTTP = 0).

| Папка | Содержимое |
|---|---|
| `pages/desktop/` | 39 PNG 1440×900, горизонтальные; длинные страницы разбиты на части `-1`, `-2`, `-3` |
| `pages/mobile/` | 4 PNG 390×844 (@2x) |
| `artifacts/architecture/` | Архитектура, CI/CD, ER (построены из кода/документации) |
| `artifacts/project-management/` | Таймлайн, коммиты по неделям, WBS, Гант, story map, компетенции, WSJF |
| `artifacts/analytics/` | TCO/ROI, чувствительность, бюджет, хостинг, Монте-Карло, RAID, CFD, DORA, ЖИ-eval, ошибки PM-ассистента |
| `artifacts/testing/` | Автотесты, UAT, кадры теста локализации kk@768, PDF-билет на казахском |
| `artifacts/github/` | Репозиторий, Actions, workflow CI/Deploy, CI run 47298233804, коммиты, issues, PR, публичный сайт |
| `images/jpg/` | Копии 24 фото туров (`frontend/public/photos`), источники — `images/sources.json` |
| `images/svg/` | Inline-favicon из `frontend/index.html` |
| `images/png`, `jpeg`, `webp`, `other` | Пусто: таких продуктовых изображений в проекте нет |

Графики пересобираются: `report/tools/build_figures.py`; страницы: `report/tools/capture_screenshots.py`; GitHub: `report/tools/capture_github.py`; аудит: `report/tools/image_audit.py`.

Не использовать в отчёте без пояснения: `20-koldau.png` и `25-admin-pikirler-moderaciyasy.png` содержат русский демо-контент (тексты тикета/отзывов), а не перевод интерфейса.

Отсутствующие скриншоты — `documentation/missing_screenshots.md`.
