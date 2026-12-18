# Тесты

[English](../en/testing.md) · [Все инструкции](README.md)

Для [SHMAX v0.2.1](https://github.com/SHMAX-Project/SHMAX/releases/tag/v0.2.1) результаты тестов и проверки подписанных архивов собраны в [отчёте выпуска](https://github.com/SHMAX-Project/SHMAX/releases/download/v0.2.1/validation.json).

В этом выпуске прошли 1067 тестов серверной части и 59 тестов интерфейса. На Debian 13 amd64 проверены обновление с v0.2.0, сохранность данных и откат при принудительном отказе. Браузерная проверка охватила главную и журнал на широком и узком экранах.

- Backend: `cd backend && .venv/bin/python -m pytest` в одном процессе. Внешние границы контролируются: MAX test-fake, локальный Bot API, инъекция GitHub HTTP, tmp_path.
- Frontend: `cd frontend && npm run test:unit && npm run build` (включает TypeScript).
- Playwright: `npm run test:e2e`, последовательно desktop-1440x900 / mobile-375x812 с настоящим backend/SPA и синтетическими внешними сервисами.
- Команда `python scripts/benchmark-journal.py --output measurements.json` измеряет объём хранилища и памяти, скорость поиска и очистки на 100 000 тестовых событий. Синтетические результаты не являются обещанием скорости реальных MAX/Telegram.
- Debian 13 amd64: реальный production Dockerfile/Xray binary, signed clean bootstrap, upgrade от опубликованной версии, forced readiness failure и холодный rollback, сохранность persistent data и журнала после restart. Session fixtures синтетические; не используйте production credentials.

Для v0.1.2: 1002 backend passed, 9 local skips; 51 frontend passed; 26 browser passed. Дополнительно Debian: 38 recovery/journal/queue/TG и 5 real-Xray tests passed. На macOS пропустили один тест systemd, три проверки интерфейса и пять тестов Xray. Их выполнили отдельно в Debian и Playwright.

Закреплены MAX listener generations/cleanup/no-SMS recovery, Xray switch/rollback, один Telegram poller, journal privacy/retention/aggregation/disk failure, постоянные delivery errors, albums/checkpoints/replies/ACL, signed updates и wheel VERSION.

[Заметки v0.1.2](../../release/v0.1.2/RELEASE_NOTES.ru.md).
[Историческая проверка v0.2.0](../../release/v0.2.0/VALIDATION.md).
