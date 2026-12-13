# Weekly status draft — причина падения и исправление (13.12.2026)

**Симптом.** Workflow `Weekly status draft` падает с 27.11.2026 (runs 46056088613, 47401107901, 48922743036): шаг «Generate a file for human review» завершается с кодом 1 за ~20 с.

**Причина (воспроизведена локально).** Коммит 4a47179 (27.11) добавил в workflow `GEMINI_MODEL: ${{ vars.GEMINI_MODEL }}`. Если переменная репозитория `GEMINI_MODEL` не создана, GitHub передаёт пустую строку. `scripts/course/gemini_api.py` брал `os.environ.get("GEMINI_MODEL", DEFAULT_MODEL)` → `""` → проверка имени модели падала: `ValueError: GEMINI_MODEL contains unsupported characters`. До 27.11 эта переменная не передавалась, поэтому прогоны 30.10–20.11 были успешными.

Логи GitHub Actions без входа недоступны, поэтому вторая возможная причина — отсутствие секрета `GEMINI_API_KEY` — не исключена. Для неё добавлена явная проверка с понятным сообщением.

**Исправление.**
- `scripts/course/gemini_api.py`: пустое значение `GEMINI_MODEL` считается «не задано» → используется `gemini-3.5-flash-lite`.
- `.github/workflows/weekly-status.yml`: если секрет `GEMINI_API_KEY` пуст, шаг завершается с аннотацией `::error::` и ссылкой на инструкцию.
- `tests/course/test_gemini_api.py`: 3 теста (пустая переменная → модель по умолчанию; явная модель; небезопасное имя отклоняется). Старый код не проходит первый тест.

**Проверка.** `stubbed-run-2026-11-23/` — полный прогон `weekly_status.build` на сохранённом снимке GitHub от 04.12.2026 (`docs/labs/lab-10/evidence/github-public-2026-12-04.json`), период 23.11–30.11. **Вызов Gemini заменён заглушкой** (локально нет API-ключа), поэтому текст черновика — тестовый, а не ответ модели. Проверены: выбор модели при пустой переменной, расчёт фактов, машинная проверка чисел, `status: draft_requires_human_review`.

**Что осталось команде.** Отправить исправление в `main` и запустить workflow вручную (Actions → Weekly status draft → Run workflow), убедиться в зелёном прогоне, скачать артефакт. См. `team_action_required/github_admin_tasks.md`.
