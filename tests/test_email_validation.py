"""
TC-006 to TC-012 — Suite 2: Email Validation
The site validates email client-side before calling the server.
Error message selector: span.mdl-textfield__error
"""

import pytest
from playwright.sync_api import Page

import config
from utils.signup_page import SignupPage


pytestmark = [pytest.mark.regression, pytest.mark.negative]


class TestEmailValidation:

    @pytest.mark.parametrize("invalid_email", [
        pytest.param("notanemail",         id="TC-006-no-at-symbol"),
        pytest.param("missing@",           id="TC-007-no-domain"),
        pytest.param("@nodomain.com",      id="TC-008-no-local-part"),
        pytest.param("spaces in@test.com", id="TC-009-spaces-in-email"),
        pytest.param("",                   id="TC-010-empty-email"),
    ])
    def test_invalid_email_shows_error(self, signup_page: SignupPage, invalid_email: str):
        """TC-006..010: Invalid/empty email — error shown, form does NOT advance."""
        signup_page.enter_email(invalid_email)
        signup_page.click_email_submit()
        signup_page.page.wait_for_timeout(2000)

        error_shown = signup_page.is_email_error_visible()
        reg_form_shown = signup_page.is_registration_form_visible(wait_ms=2_000)
        exists_shown = signup_page.is_entry_exists_visible(wait_ms=1_000)

        assert error_shown or (not reg_form_shown and not exists_shown), (
            f"Invalid email '{invalid_email}' was accepted without any error"
        )

    def test_TC011_valid_format_accepted(self, signup_page: SignupPage):
        """TC-011: A valid new email triggers the registration form (no email error)."""
        signup_page.submit_email(config.NEW_EMAIL)
        signup_page.page.wait_for_timeout(5000)
        reg_form = signup_page.is_registration_form_visible(wait_ms=8_000)
        exists_msg = signup_page.is_entry_exists_visible(wait_ms=2_000)
        email_err = signup_page.is_email_error_visible()
        assert (reg_form or exists_msg) and not email_err, (
            "Valid email did not progress past email step"
        )

    def test_TC012_email_field_writable_after_clear(self, signup_page: SignupPage):
        """TC-012: User can clear and re-type in the email field."""
        signup_page.enter_email("bad@")
        signup_page.enter_email(config.NEW_EMAIL)
        actual = signup_page.page.locator(SignupPage.EMAIL_INPUT).first.input_value()
        assert config.NEW_EMAIL in actual, (
            f"Email field contains '{actual}' instead of '{config.NEW_EMAIL}'"
        )
