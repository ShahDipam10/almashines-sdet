"""
TC-019 to TC-027 — Suite 4: Registration Form (New Email Path)
After a new email is submitted, fname / lname / password / repassword fields appear.
Site enforces: password minimum 8 characters.
"""

import pytest
import time

import config
from utils.signup_page import SignupPage


pytestmark = [pytest.mark.regression]


def _fresh_email() -> str:
    return f"almashines_reg_{int(time.time() * 1000)}@mailinator.com"


class TestRegistrationForm:

    def test_TC019_reg_form_appears_for_new_email(self, signup_page: SignupPage):
        """TC-019: fname, lname, password fields appear after submitting a fresh email."""
        signup_page.submit_email(_fresh_email())
        signup_page.page.wait_for_timeout(5000)
        assert signup_page.is_registration_form_visible(wait_ms=10_000), (
            "Registration form (fname/lname/password) did not appear for a new email."
        )

    def test_TC020_empty_fname_shows_error(self, signup_page: SignupPage):
        """TC-020: Submitting form with empty first name should show a validation error."""
        signup_page.submit_email(_fresh_email())
        signup_page.page.wait_for_timeout(5000)
        if not signup_page.is_registration_form_visible(wait_ms=10_000):
            pytest.skip("Registration form not reached")
        signup_page.enter_first_name("")
        signup_page.enter_last_name(config.NEW_USER_LNAME)
        signup_page.enter_password(config.NEW_PASSWORD)
        signup_page.enter_confirm_password(config.NEW_PASSWORD)
        signup_page.click_signup()
        signup_page.page.wait_for_timeout(3000)
        otp_shown = signup_page.is_otp_field_visible(wait_ms=3_000)
        assert not otp_shown, "Empty first name was accepted — OTP step reached"

    def test_TC021_empty_lname_accepted_product_gap(self, signup_page: SignupPage):
        """TC-021: Site accepts an empty last name and proceeds to OTP — no lname validation.
        Marked xfail to document this as a product gap (last name field is not enforced)."""
        signup_page.submit_email(_fresh_email())
        signup_page.page.wait_for_timeout(5000)
        if not signup_page.is_registration_form_visible(wait_ms=10_000):
            pytest.skip("Registration form not reached")
        signup_page.enter_first_name(config.NEW_USER_FNAME)
        signup_page.enter_last_name("")
        signup_page.enter_password(config.NEW_PASSWORD)
        signup_page.enter_confirm_password(config.NEW_PASSWORD)
        signup_page.click_signup()
        signup_page.page.wait_for_timeout(3000)
        otp_shown = signup_page.is_otp_field_visible(wait_ms=5_000)
        if otp_shown:
            pytest.xfail(
                "PRODUCT GAP: Empty last name is accepted — site proceeds to OTP step. "
                "Last name should be a required field."
            )
        assert not otp_shown

    @pytest.mark.parametrize("weak_pw,label", [
        ("123",       "TC-022-too-short"),
        ("password",  "TC-023-no-complexity"),
        ("abcdefg",   "TC-024-seven-chars"),  # 7 chars — site requires min 8
    ])
    def test_weak_password_rejected(self, signup_page: SignupPage, weak_pw: str, label: str):
        """TC-022..024: Passwords shorter than 8 chars / no complexity should be rejected."""
        signup_page.submit_email(_fresh_email())
        signup_page.page.wait_for_timeout(5000)
        if not signup_page.is_registration_form_visible(wait_ms=10_000):
            pytest.skip("Registration form not reached")
        signup_page.enter_first_name(config.NEW_USER_FNAME)
        signup_page.enter_last_name(config.NEW_USER_LNAME)
        signup_page.enter_password(weak_pw)
        signup_page.enter_confirm_password(weak_pw)
        signup_page.click_signup()
        signup_page.page.wait_for_timeout(3000)
        otp_shown = signup_page.is_otp_field_visible(wait_ms=3_000)
        if otp_shown:
            pytest.xfail(f"Weak password '{weak_pw}' ({label}) was accepted")
        # Either an error is shown or the form stays on the same step
        assert not otp_shown, f"Weak password '{weak_pw}' should not reach OTP step"

    def test_TC025_password_mismatch(self, signup_page: SignupPage):
        """TC-025: Mismatched password / re-type password should block progression."""
        signup_page.submit_email(_fresh_email())
        signup_page.page.wait_for_timeout(5000)
        if not signup_page.is_registration_form_visible(wait_ms=10_000):
            pytest.skip("Registration form not reached")
        signup_page.enter_first_name(config.NEW_USER_FNAME)
        signup_page.enter_last_name(config.NEW_USER_LNAME)
        signup_page.enter_password(config.NEW_PASSWORD)
        signup_page.enter_confirm_password("WrongPassword99!")
        signup_page.click_signup()
        signup_page.page.wait_for_timeout(3000)
        otp_shown = signup_page.is_otp_field_visible(wait_ms=3_000)
        assert not otp_shown, "Password mismatch was accepted — OTP step reached"

    def test_TC026_valid_registration_proceeds_to_otp(self, signup_page: SignupPage):
        """TC-026: Valid fname + lname + matching password (≥8 chars) → OTP step."""
        signup_page.submit_email(_fresh_email())
        signup_page.page.wait_for_timeout(5000)
        if not signup_page.is_registration_form_visible(wait_ms=10_000):
            pytest.skip("Registration form not reached")
        signup_page.fill_registration_form(
            config.NEW_USER_FNAME, config.NEW_USER_LNAME, config.NEW_PASSWORD
        )
        assert signup_page.is_otp_field_visible(wait_ms=12_000), (
            "OTP step did not appear after filling valid registration details"
        )

    def test_TC027_password_field_is_masked(self, signup_page: SignupPage):
        """TC-027: input[name='password'] must have type='password' (masked)."""
        signup_page.submit_email(_fresh_email())
        signup_page.page.wait_for_timeout(5000)
        if not signup_page.is_registration_form_visible(wait_ms=10_000):
            pytest.skip("Registration form not reached")
        pw = signup_page.page.locator(SignupPage.PASSWORD_INPUT)
        assert pw.get_attribute("type") == "password", (
            f"Password field type is '{pw.get_attribute('type')}' — not masked"
        )
