# Run SHMAX locally

[Русский](../ru/development.md) · [All guides](README.md)

Use Python 3.12 or later. For the frontend use Node.js 22.x (22.12 or later) or 24.x. From the repository root, install the development dependencies.

```bash
cd backend && python3.12 -m venv .venv
.venv/bin/pip install -e '.[dev]'
cd ../frontend && npm ci
```

In one terminal, run `.venv/bin/python -m uvicorn shmax.main:app --host 127.0.0.1 --port 8765` from `backend`. In another, run `npm run dev` from `frontend`.

Keep PyMax, aiogram and Telethon in the adapters. The core stays independent of those libraries. The auxiliary `telegram_members` service uses Telethon for bot-only member discovery. Edit in-app help in `frontend/src/help.tsx` and read the version from `backend/shmax/VERSION`.

[Testing](testing.md) · [Release process](release-process.md) · [Contributing](../../CONTRIBUTING.md)
