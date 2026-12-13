# Тесттер — 13.12.2026, жергілікті Docker ортасы (кодқа енгізілген түзетулерден кейін)

| Тексеру | Нәтиже |
|---|---|
| backend pytest (PostgreSQL 17, таза `sapartravel_test`) | 114 passed |
| unittest discover -s tests (course + service) | 146 OK (143 + 3 жаңа `test_gemini_api`) |
| npm audit (prod және толық) | 0 осалдық |
| Docker web build (Vite) | сәтті, контейнер жаңа кодпен жұмыс істейді |
| browser_visual | PASS — 45 экран/тіл/ен комбинациясы |
| browser_invalid_response | PASS |
| browser_engagement | PASS |
| browser_localization | PASS |
| browser_roles_visual | PASS (ru/kk/en, 360/768/1440) |
| browser_service_levels | PASS |
| browser_management | PASS — тест жаңартылды: басқару карточкасы енді тур атауын интерфейс тілінде көрсетеді |
| browser_smoke | FAIL тек промокод қадамында: жергілікті БД-дағы `SAPAR10` (әкімші 30.10 жасаған, 30 күн) 29.11.2026 мерзімі өтті. Промокодсыз уақытша көшірмеде брондау→төлем→PDF→ICS→бас тарту өтті; тек жеңілдік бекітуі сәтсіз (күтілетін). CI-да таза seed (365 күн) қолданылады. |
| Trivy / Gitleaks | Жергілікті іске қосылмады (сканерлерді жүктеу қажет, macOS-та Linux бинарлары жұмыс істемейді). Соңғы CI `security` job (f429f01, 04.12.2026) — success. Жаңа өзгерістер push жасалғаннан кейін CI арқылы тексерілуі тиіс. |

Құпия сөздер логтарға жазылмаған: әкімші логині тек орта айнымалылары арқылы берілді.
