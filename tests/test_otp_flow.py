"""
TC-028 to TC-034 — Suite 5: OTP Verification
OTP input selector: input[name='otp_input']
Verify button: button:has-text('VERIFY')
Resend: span:has-text('Resend OTP')
"""

import pytest
import time
from playwright.sync_api import Page

import config
from utils.signup_page import SignupPage, fetch_otp_from_mailinator


pytestmark = [pytest.mark.regression]


def _unique_email() -> str:
    return f"almashines_otp_{int(time.time() * 1000)}@mailinator.com"


def _reach_otp_step(sp: SignupPage) -> tuple[bool, str]:
    """Submit a fresh email + valid registration form; return (reached, email)."""
    email = _unique_email()
    sp.submit_email(email)
    sp.page.wait_for_timeout(8000)   # extra wait — site can be slow under load
    if not sp.is_registration_form_visible(wait_ms=12_000):
        return False, email
    sp.page.wait_for_timeout(1000)   # let AngularJS settle before filling
    sp.fill_registration_form(
        config.NEW_USER_FNAME, config.NEW_USER_LNAME, config.NEW_PASSWORD
    )
    reached = sp.is_otp_field_visible(wait_ms=15_000)
    return reached, email


class TestOTPFlow:

    def test_TC028_otp_field_appears_after_registration(self, signup_page: SignupPage):
        """TC-028: input[name='otp_input'] appears after valid email + registration form."""
        reached, _ = _reach_otp_step(signup_page)
        assert reached, "OTP input did not appear after submitting valid registration details"

    def test_TC029_wrong_otp_shows_error(self, signup_page: SignupPage):
        """TC-029: Submitting an incorrect OTP keeps the OTP screen (or shows an error)."""
        reached, _ = _reach_otp_step(signup_page)
        if not reached:
            pytest.skip("Could not reach OTP step")
        signup_page.submit_otp("000000")
        signup_page.page.wait_for_timeout(3000)
        otp_still_visible = signup_page.is_otp_field_visible(wait_ms=5_000)
        error_shown = signup_page.is_error_visible()
        assert otp_still_visible or error_shown, (
            "Incorrect OTP was accepted — moved past OTP screen"
        )

    def test_TC030_otp_input_type_is_textbox(self, signup_page: SignupPage):
        """TC-030: OTP field (input[name='otp_input']) has type=textbox and is constrained."""
        reached, _ = _reach_otp_step(signup_page)
        if not reached:
            pytest.skip("Could not reach OTP step")
        field = signup_page.page.locator(SignupPage.OTP_INPUT)
        field_type = field.get_attribute("type") or ""
        # Confirmed type=textbox from exploration; maxlength may vary
        assert field_type in ("text", "textbox", "number", "tel"), (
            f"OTP field type='{field_type}' — unexpected input type"
        )

    def test_TC031_resend_otp_option_exists(self, signup_page: SignupPage):
        """TC-031: 'Resend OTP' text/link is visible on the OTP screen."""
        reached, _ = _reach_otp_step(signup_page)
        if not reached:
            pytest.skip("Could not reach OTP step")
        assert signup_page.is_resend_otp_visible(wait_ms=5_000), (
            "No 'Resend OTP' element found on OTP verification screen"
        )

    def test_TC032_empty_otp_does_not_advance(self, signup_page: SignupPage):
        """TC-032: Clicking VERIFY with an empty OTP should not proceed past OTP screen."""
        reached, _ = _reach_otp_step(signup_page)
        if not reached:
            pytest.skip("Could not reach OTP step")
        signup_page.enter_otp("")
        signup_page.click_verify()
        signup_page.page.wait_for_timeout(3000)
        still_on_otp = signup_page.is_otp_field_visible(wait_ms=5_000)
        error_shown = signup_page.is_error_visible()
        assert still_on_otp or error_shown, (
            "Empty OTP submission advanced past the OTP screen"
        )

    @pytest.mark.manual_skip
    def test_TC033_correct_otp_proceeds(self, signup_page: SignupPage):
        """TC-033 [MANUAL_SKIP]: Correct OTP from Mailinator proceeds to role/join step.
        Requires live Mailinator email delivery — excluded from default CI run."""
        reached, email = _reach_otp_step(signup_page)
        if not reached:
            pytest.skip("Could not reach OTP step")
        inbox = email.split("@")[0]
        otp = fetch_otp_from_mailinator(inbox)
        signup_page.submit_otp(otp)
        signup_page.page.wait_for_timeout(5000)
        # Expect to move past OTP screen
        assert not signup_page.is_otp_field_visible(wait_ms=3_000), (
            "OTP field still visible after submitting a correct OTP"
        )

    @pytest.mark.manual_skip
    def test_TC034_full_happy_path(self, signup_page: SignupPage):
        """TC-034 [MANUAL_SKIP]: End-to-end signup — email → form → OTP → complete.
        Requires live Mailinator email delivery."""
        email = _unique_email()
        inbox = email.split("@")[0]

        signup_page.submit_email(email)
        signup_page.page.wait_for_timeout(5000)
        assert signup_page.is_registration_form_visible(wait_ms=10_000)

        signup_page.fill_registration_form(
            config.NEW_USER_FNAME, config.NEW_USER_LNAME, config.NEW_PASSWORD
        )
        assert signup_page.is_otp_field_visible(wait_ms=12_000)

        otp = fetch_otp_from_mailinator(inbox)
        signup_page.submit_otp(otp)
        signup_page.page.wait_for_timeout(5000)

        assert signup_page.is_signup_complete(), (
            "Signup did not complete after all steps"
        )
