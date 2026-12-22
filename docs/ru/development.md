# Разработка

[English](../en/development.md) · [Все инструкции](README.md)

Для сервера нужен Python 3.12 или новее. Для интерфейса подойдёт Node.js 22.x от 22.12 или 24.x.

```bash
cd backend && python3.12 -m venv .venv
.venv/bin/pip install -e '.[dev]'
cd ../frontend && npm ci
```

В одном терминале из каталога `backend` запустите `.venv/bin/python -m uvicorn shmax.main:app --host 127.0.0.1 --port 8765`. Во втором из каталога `frontend` выполните `npm run dev`. Откройте `http://127.0.0.1:5173`.

- Структура: `backend/shmax/**` (API, bridge, xray, update, host,
  backup), `frontend/src/**`, `deploy/**`.
- Правило слоёв: ядро не импортирует транспортные библиотеки
  (PyMax/aiogram/Telethon). Эти библиотеки используются в адаптерах;
  вспомогательный сервис `telegram_members` использует Telethon для bot-only sync.
- Тексты справки меняйте в `frontend/src/help.tsx`.
- Номер версии берётся из `backend/shmax/VERSION`.
- Запуск в dev: из `backend`: `.venv/bin/python -m uvicorn shmax.main:app`;
  в отдельном терминале из `frontend`: `npm run dev`.

Подробнее: [testing.md](testing.md),
[release-process.md](release-process.md), [CONTRIBUTING.md](../../CONTRIBUTING.md).
