"""Open the installed dashboard in Chromium and check the owner form.

Use a fresh test instance with no administrator. Set SHMAX_SPA_URL to
enable the browser checks. The setup checks also need a one-time token
or access to the local setup secret. They leave the account uncreated.

Usage::

    SHMAX_SPA_URL=http://localhost:8787 \
    SHMAX_SETUP_TOKEN=<LOCAL_EPHEMERAL_SETUP_TOKEN> \
    pytest backend/tests/test_spa_renders.py
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest


PLAYWRIGHT_URL = os.environ.get("SHMAX_SPA_URL")
SETUP_TOKEN = os.environ.get("SHMAX_SETUP_TOKEN")


pytestmark = pytest.mark.skipif(
    not PLAYWRIGHT_URL,
    reason=(
        "SHMAX_SPA_URL not set; Playwright smoke test is opt-in "
        "so it does not run in a normal CI pytest invocation."
    ),
)


def _new_token_via_backend(base_url: str) -> str | None:
    """Mint a fresh setup token without consuming the owner's."""
    import urllib.request

    secret_path = Path("/var/lib/shmax/state/setup_secret")
    if not secret_path.is_file():
        return None
    secret = secret_path.read_text(encoding="utf-8").strip()
    req = urllib.request.Request(
        f"{base_url}/api/setup/token",
        method="POST",
        headers={"X-Shmax-Setup-Secret": secret},
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode())
            return data.get("token")
    except Exception:
        return None


def _resolve_token() -> str:
    if SETUP_TOKEN:
        return SETUP_TOKEN
    token = _new_token_via_backend(PLAYWRIGHT_URL)
    if not token:
        pytest.skip(
            "no SHMAX_SETUP_TOKEN and no /var/lib/shmax/state/setup_secret "
            "reachable from this test host"
        )
    return token


@pytest.mark.asyncio
async def test_setup_page_renders_visible_content():
    playwright = pytest.importorskip("playwright.async_api")
    setup_token = _resolve_token()
    url = f"{PLAYWRIGHT_URL.rstrip('/')}/setup?t={setup_token}"
    console_errors: list[str] = []
    network_failures: list[str] = []

    async with playwright.async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        try:
            context = await browser.new_context()
            page = await context.new_page()

            def _on_console(msg):
                if msg.type in ("error", "warning"):
                    console_errors.append(f"{msg.type}: {msg.text}")

            def _on_failed(request):
                network_failures.append(
                    f"{request.method} {request.url} :: {request.failure}"
                )

            page.on("console", _on_console)
            page.on("requestfailed", _on_failed)

            try:
                await page.goto(url, wait_until="networkidle", timeout=15_000)
                await page.wait_for_timeout(750)
                body_text = await page.locator("body").inner_text(timeout=5_000)
                assert body_text.strip(), (
                    "SPA rendered an empty body — React never mounted "
                    "or no Route matched the URL"
                )
                assert any(
                    needle in body_text
                    for needle in (
                        "SHMAX",
                        "Добро пожаловать",
                        "Создать администратора",
                        "🦆",
                    )
                ), f"SPA body has no expected UI text. Got: {body_text!r}"
            finally:
                await context.close()
        finally:
            await browser.close()

    # 401 from /api/auth/session and 403 from /api/setup/admin
    # are EXPECTED during the unauthenticated setup phase — the
    # SPA explicitly probes these endpoints to decide whether
    # to render the wizard or the dashboard. Only fail on
    # JavaScript errors (uncaught exceptions / module load
    # failures / etc).
    fatal = [
        e
        for e in console_errors
        if e.startswith("error:")
        and "401" not in e
        and "403" not in e
    ]
    assert not fatal, f"console errors during page load: {fatal}"
    # Network failures that are merely HTTP 401/403 are not
    # actually failed requests — they are completed
    # transactions the SPA chose to treat as denials.
    fatal_net = [
        n for n in network_failures if "401" not in n and "403" not in n
    ]
    assert not fatal_net, (
        f"network failures during page load: {fatal_net}"
    )


@pytest.mark.asyncio
async def test_admin_form_on_setup_and_direct_link():
    playwright = pytest.importorskip("playwright.async_api")
    setup_token = _resolve_token()
    base = PLAYWRIGHT_URL.rstrip("/")

    async with playwright.async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        try:
            context = await browser.new_context()
            page = await context.new_page()
            try:
                # The wizard starts on the owner form. The original direct
                # link must still work without creating an account.
                for path in ("/setup", "/setup/admin"):
                    await page.goto(f"{base}{path}?t={setup_token}", timeout=15_000)
                    form = page.locator('form:has(input[autocomplete="username"])')
                    await playwright.expect(form.locator('input[autocomplete="username"]')).to_be_editable()
                    passwords = form.locator('input[type="password"][autocomplete="new-password"]')
                    await playwright.expect(passwords).to_have_count(2)
                    for index in range(2):
                        await playwright.expect(passwords.nth(index)).to_be_editable()
                    await playwright.expect(form.get_by_role("button")).to_be_enabled()
            finally:
                await context.close()
        finally:
            await browser.close()


@pytest.mark.asyncio
async def test_dashboard_route_loads():
    """The root ``/`` route must also render visible content.

    The Dashboard is the operator's first page after the setup
    wizard — it must not be a black screen either."""
    playwright = pytest.importorskip("playwright.async_api")
    url = f"{PLAYWRIGHT_URL.rstrip('/')}/"

    async with playwright.async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        try:
            context = await browser.new_context()
            page = await context.new_page()
            try:
                await page.goto(url, wait_until="networkidle", timeout=15_000)
                await page.wait_for_timeout(500)
                body_text = await page.locator("body").inner_text(timeout=5_000)
                assert body_text.strip(), (
                    "Dashboard rendered an empty body — root route broken"
                )
            finally:
                await context.close()
        finally:
            await browser.close()
