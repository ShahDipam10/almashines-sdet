"""
TC-001 to TC-005 — Suite 1: Page Load & Initial Render
Verify that the Sign Up page loads correctly and all critical UI elements are present.
"""

import pytest
from playwright.sync_api import Page

import config
from utils.signup_page import SignupPage


pytestmark = [pytest.mark.smoke]


class TestPageLoad:

    def test_TC001_page_loads_with_200(self, page: Page):
        """TC-001: Navigating to the signup URL returns a successful HTTP response."""
        response = page.goto(config.BASE_URL, wait_until="domcontentloaded")
        assert response is not None, "No response received from the server"
        assert response.status < 400, (
            f"Expected HTTP < 400 but got {response.status}"
        )

    def test_TC002_page_title_is_set(self, signup_page: SignupPage):
        """TC-002: Page has a meaningful <title> — real value is 'Sign In / Sign Up'."""
        title = signup_page.get_title()
        assert title and title.strip(), "Page title is empty"
        assert title.lower() not in ("untitled", "undefined"), (
            f"Page title looks like a placeholder: '{title}'"
        )

    def test_TC003_email_input_visible(self, signup_page: SignupPage):
        """TC-003: The email input field (input[name='email']) is visible on load."""
        assert signup_page.is_email_field_visible(), (
            "Email input not found on the signup page"
        )

    def test_TC004_email_submit_button_visible(self, signup_page: SignupPage):
        """TC-004: The #emailBtn (arrow/send icon) button is present and visible."""
        btn = signup_page.page.locator(SignupPage.EMAIL_SUBMIT_BTN)
        assert btn.is_visible(), "Email submit button (#emailBtn) is not visible"

    def test_TC005_page_loads_in_acceptable_time(self, page: Page):
        """TC-005: Page finishes loading within 10 seconds."""
        import time
        start = time.time()
        page.goto(config.BASE_URL, wait_until="networkidle", timeout=20_000)
        duration = time.time() - start
        assert duration < 10, (
            f"Page took {duration:.1f}s to load — exceeds 10s threshold"
        )
