# Testing

[Русский](../ru/testing.md) · [All guides](README.md)

## How we tested [SHMAX v0.2.2](https://github.com/SHMAX-Project/SHMAX/releases/tag/v0.2.2)

We installed the signed archive over v0.2.1 on a Debian 13 amd64 test machine. On the first attempt we forced a failure after the new version started. SHMAX restored the previous image and its data from the cold backup. The second attempt completed normally. We checked database records, settings, sessions and file permissions after both attempts.

[GitHub Actions](https://github.com/SHMAX-Project/SHMAX/actions/runs/51180428807) passed 1,068 backend tests. Ten required a separate environment. We also ran 59 dashboard tests, 30 Chromium scenarios at desktop and mobile widths and seven Xray configuration checks on Debian.

An optional browser test still expected a link to the administrator form. The form now opens directly. We corrected the test and checked both `/setup` and `/setup/admin` against the same archive. All three page checks passed. See the [release report](https://github.com/SHMAX-Project/SHMAX/releases/download/v0.2.2/validation.json) for details.

## Run the checks yourself

Set up the [development environment](development.md) first. Run each command from the project root in a separate terminal.

- Run `cd backend && .venv/bin/python -m pytest` in a single process.
- Run `cd frontend && npm run test:unit && npm run build` to test and build the dashboard.
- After the build, run `cd frontend && npm run test:e2e`. The tests start the SHMAX server and simulate MAX and Telegram. You don’t need live accounts.
- Run `python scripts/benchmark-journal.py --output measurements.json` to generate 100,000 test events and measure storage, memory use and query times.

After updating a live server, check that messages arrive in both directions. See the [update guide](updates.md).
