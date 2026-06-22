"""
conftest.py — shared fixtures for the AlmaShines Sign Up test suite.

Key design decisions:
- Each test gets a fresh browser context (no shared cookies / local-storage).
- Screenshots are captured automatically on test failure.
- Slow-mo and headless mode are driven by config.py.
"""

import os
import time
import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

import config
from utils.signup_page import SignupPage


# ------------------------------------------------------------------
# Session-scoped browser (one Chromium instance per pytest session)
# ------------------------------------------------------------------

@pytest.fixture(scope="session")
def browser_instance():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            headless=config.HEADLESS,
            slow_mo=config.SLOW_MO,
        )
        yield browser
        browser.close()


# ------------------------------------------------------------------
# Function-scoped fresh context + page (isolated per test)
# ------------------------------------------------------------------

@pytest.fixture()
def context(browser_instance: Browser):
    ctx: BrowserContext = browser_instance.new_context(
        viewport={"width": 1280, "height": 800},
        ignore_https_errors=False,
    )
    ctx.set_default_timeout(config.TIMEOUT)
    yield ctx
    ctx.close()


@pytest.fixture()
def page(context: BrowserContext) -> Page:
    p: Page = context.new_page()
    yield p
    p.close()


# ------------------------------------------------------------------
# Pre-navigated signup page fixture
# ------------------------------------------------------------------

@pytest.fixture()
def signup_page(page: Page) -> SignupPage:
    sp = SignupPage(page)
    sp.navigate(config.BASE_URL)
    return sp


# ------------------------------------------------------------------
# Auto-screenshot on test failure
# ------------------------------------------------------------------

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page: Page = item.funcargs.get("page")
        if page is None:
            return

        os.makedirs("reports/screenshots", exist_ok=True)
        safe_name = item.nodeid.replace("/", "_").replace("::", "__").replace(" ", "_")
        path = f"reports/screenshots/{safe_name}_{int(time.time())}.png"
        try:
            page.screenshot(path=path, full_page=True)
            report.sections.append(
                ("Screenshot", f"Saved to {path}")
            )
        except Exception as exc:
            report.sections.append(
                ("Screenshot", f"Could not capture screenshot: {exc}")
            )
