# SHMAX Web UI

[Разработка](../docs/ru/development.md) · [Local setup](../docs/en/development.md)

Интерфейс работает на React. В режиме разработки Vite пересылает запросы к `/api` и `/health` на локальный сервер по адресу `127.0.0.1:8765`. Запустите сервер по [инструкции](../docs/ru/development.md), затем выполните в этом каталоге на Node.js 22.x от 22.12 или 24.x

```sh
npm ci
npm run dev
```

Open `http://127.0.0.1:5173`. The development server forwards API and health requests to the local backend on port 8765. See [Local setup](../docs/en/development.md) for the backend command.

## Проверка и сборка / Checks and build

```sh
npm run typecheck
npm run test:unit
npm run build
```

Готовые файлы появятся в `dist/`. Браузерные тесты запускают свой сервер и используют локальные имитации MAX и Telegram.

The build writes the application to `dist/`. The [browser tests](../docs/en/testing.md) start a separate backend with local MAX and Telegram test services.
