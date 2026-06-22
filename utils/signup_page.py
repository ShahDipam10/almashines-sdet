"""
Page Object Model for the AlmaShines Sign Up flow.
URL: https://www.almashines.com/dtc/account

Selectors verified against the live AngularJS app (June 2025).
"""

import re
import time
import requests
from playwright.sync_api import Page


class SignupPage:
    """Encapsulates all interactions with the AlmaShines Sign Up flow."""

    # --- Step 1: Email entry ---
    EMAIL_INPUT        = "input[name='email']"           # ng-model=formData.email
    EMAIL_SUBMIT_BTN   = "button#emailBtn"               # icon-send button
    EMAIL_ERROR        = "span.mdl-textfield__error"     # "Please enter a valid E-mail Address"

    # --- Step 2a: Existing email ---
    ENTRY_EXISTS_MSG   = "span:has-text('Entry already exists')"
    LOGIN_NOW_LINK     = "span[ng-click='showLoginForm()']"   # "Login Now"

    # --- Step 2b: Registration form (new email) ---
    FNAME_INPUT        = "input[name='fname']"
    LNAME_INPUT        = "input[name='lname']"
    PASSWORD_INPUT     = "input[name='password']"
    REPASSWORD_INPUT   = "input[name='repassword']"
    SIGNUP_BTN         = "button[ng-click*='validationFirstStep']"   # "SIGN UP"
    BACK_BTN           = "button[ng-click='hideDetailsForm()']"

    # --- Step 3: OTP ---
    OTP_INPUT          = "input[name='otp_input']"       # ng-model=options.user_input
    VERIFY_BTN         = "button:has-text('VERIFY')"
    RESEND_OTP         = "a[ng-click*='requestOTP'], a:has-text('Resend OTP')"

    # --- Success / dashboard ---
    SUCCESS_INDICATORS = ["dashboard", "feed", "home", "welcome", "profile", "inapp"]

    def __init__(self, page: Page, timeout: int = 30_000):
        self.page = page
        self.timeout = timeout

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def navigate(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded", timeout=self.timeout)
        self.page.wait_for_timeout(3000)   # allow AngularJS to bootstrap

    def get_title(self) -> str:
        return self.page.title()

    def get_url(self) -> str:
        return self.page.url

    # ------------------------------------------------------------------
    # Step 1 – Email entry
    # ------------------------------------------------------------------

    def wait_for_email_field(self):
        self.page.wait_for_selector(self.EMAIL_INPUT, timeout=self.timeout)

    def is_email_field_visible(self) -> bool:
        try:
            self.page.wait_for_selector(self.EMAIL_INPUT, timeout=5_000)
            return self.page.locator(self.EMAIL_INPUT).first.is_visible()
        except Exception:
            return False

    def enter_email(self, email: str):
        field = self.page.locator(self.EMAIL_INPUT).first
        field.wait_for(state="visible", timeout=self.timeout)
        field.clear()
        field.fill(email)

    def click_email_submit(self):
        btn = self.page.locator(self.EMAIL_SUBMIT_BTN)
        btn.wait_for(state="visible", timeout=self.timeout)
        btn.click()

    def submit_email(self, email: str):
        self.enter_email(email)
        self.click_email_submit()

    def get_email_error_text(self) -> str:
        try:
            el = self.page.locator(self.EMAIL_ERROR).first
            return el.inner_text(timeout=5_000)
        except Exception:
            return ""

    def is_email_error_visible(self) -> bool:
        try:
            self.page.wait_for_selector(self.EMAIL_ERROR, timeout=5_000)
            return self.page.locator(self.EMAIL_ERROR).first.is_visible()
        except Exception:
            return False

    # ------------------------------------------------------------------
    # Step 2a – Existing email: "Entry already exists" + "Login Now"
    # ------------------------------------------------------------------

    def is_entry_exists_visible(self, wait_ms: int = 8_000) -> bool:
        try:
            self.page.wait_for_selector(self.ENTRY_EXISTS_MSG, timeout=wait_ms)
            return True
        except Exception:
            return False

    def is_login_now_visible(self, wait_ms: int = 8_000) -> bool:
        try:
            self.page.wait_for_selector(self.LOGIN_NOW_LINK, timeout=wait_ms)
            return self.page.locator(self.LOGIN_NOW_LINK).is_visible()
        except Exception:
            return False

    def click_login_now(self):
        link = self.page.locator(self.LOGIN_NOW_LINK)
        link.wait_for(state="visible", timeout=self.timeout)
        link.click()

    # ------------------------------------------------------------------
    # Step 2b – New email: registration form
    # ------------------------------------------------------------------

    def is_registration_form_visible(self, wait_ms: int = 8_000) -> bool:
        """True when the fname field is visible AND no 'Entry already exists' shown."""
        try:
            self.page.wait_for_selector(self.FNAME_INPUT, timeout=wait_ms)
            fname_visible = self.page.locator(self.FNAME_INPUT).is_visible()
            exists_msg = self.is_entry_exists_visible(wait_ms=500)
            return fname_visible and not exists_msg
        except Exception:
            return False

    def enter_first_name(self, name: str):
        f = self.page.locator(self.FNAME_INPUT)
        f.wait_for(state="visible", timeout=self.timeout)
        f.clear()
        f.fill(name)

    def enter_last_name(self, name: str):
        f = self.page.locator(self.LNAME_INPUT)
        f.wait_for(state="visible", timeout=self.timeout)
        f.clear()
        f.fill(name)

    def enter_password(self, password: str):
        f = self.page.locator(self.PASSWORD_INPUT)
        f.wait_for(state="visible", timeout=self.timeout)
        f.clear()
        f.fill(password)

    def enter_confirm_password(self, password: str):
        f = self.page.locator(self.REPASSWORD_INPUT)
        f.wait_for(state="visible", timeout=self.timeout)
        f.clear()
        f.fill(password)

    def click_signup(self):
        btn = self.page.locator(self.SIGNUP_BTN)
        btn.wait_for(state="visible", timeout=self.timeout)
        btn.click()

    def fill_registration_form(self, first_name: str, last_name: str, password: str):
        """Fill all registration fields and click SIGN UP."""
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_password(password)
        self.enter_confirm_password(password)
        self.click_signup()

    def is_password_error_visible(self, wait_ms: int = 5_000) -> bool:
        """Check for password-specific errors (wrong length, mismatch, etc.)."""
        try:
            errors = self.page.locator(self.EMAIL_ERROR).all()
            return any(e.is_visible() for e in errors)
        except Exception:
            return False

    # ------------------------------------------------------------------
    # Step 3 – OTP verification
    # ------------------------------------------------------------------

    def is_otp_field_visible(self, wait_ms: int = 10_000) -> bool:
        try:
            self.page.wait_for_selector(self.OTP_INPUT, timeout=wait_ms)
            return self.page.locator(self.OTP_INPUT).is_visible()
        except Exception:
            return False

    def enter_otp(self, otp: str):
        f = self.page.locator(self.OTP_INPUT)
        f.wait_for(state="visible", timeout=self.timeout)
        f.clear()
        f.fill(otp)

    def click_verify(self):
        btn = self.page.locator(self.VERIFY_BTN)
        btn.wait_for(state="visible", timeout=self.timeout)
        btn.click()

    def submit_otp(self, otp: str):
        self.enter_otp(otp)
        self.click_verify()

    def is_resend_otp_visible(self, wait_ms: int = 5_000) -> bool:
        try:
            self.page.wait_for_selector(self.RESEND_OTP, timeout=wait_ms)
            return True
        except Exception:
            return False

    def click_resend_otp(self):
        el = self.page.locator(self.RESEND_OTP).first
        el.wait_for(state="visible", timeout=self.timeout)
        el.click()

    # ------------------------------------------------------------------
    # General error helpers
    # ------------------------------------------------------------------

    def is_error_visible(self) -> bool:
        """Any visible error on the current screen."""
        for sel in [self.EMAIL_ERROR, self.ENTRY_EXISTS_MSG,
                    ".error", "[class*='error']", "span.ng-binding:visible"]:
            try:
                if self.page.locator(sel).first.is_visible():
                    return True
            except Exception:
                pass
        return False

    def get_visible_error_text(self) -> str:
        for sel in [self.EMAIL_ERROR, self.ENTRY_EXISTS_MSG]:
            try:
                el = self.page.locator(sel).first
                if el.is_visible():
                    return el.inner_text(timeout=3_000)
            except Exception:
                pass
        return ""

    # ------------------------------------------------------------------
    # Success / signup complete
    # ------------------------------------------------------------------

    def is_signup_complete(self, wait_ms: int = 10_000) -> bool:
        try:
            self.page.wait_for_url(
                lambda url: any(k in url for k in self.SUCCESS_INDICATORS),
                timeout=wait_ms,
            )
            return True
        except Exception:
            return False

    # ------------------------------------------------------------------
    # Screenshot
    # ------------------------------------------------------------------

    def screenshot(self, path: str):
        self.page.screenshot(path=path, full_page=True)


# ------------------------------------------------------------------
# Mailinator helper
# ------------------------------------------------------------------

def fetch_otp_from_mailinator(inbox: str, max_retries: int = 6, interval: int = 5) -> str:
    """
    Poll Mailinator public inbox and return the 6-digit OTP from the most recent email.
    Works with free public inboxes (no API token required).
    """
    url = f"https://www.mailinator.com/api/v2/domains/mailinator.com/inboxes/{inbox}"
    for attempt in range(max_retries):
        time.sleep(interval)
        try:
            resp = requests.get(url, timeout=10)
            if resp.status_code == 200:
                msgs = resp.json().get("msgs", [])
                if msgs:
                    msg_id = msgs[-1]["id"]
                    msg_url = (
                        f"https://www.mailinator.com/api/v2/domains/mailinator.com"
                        f"/inboxes/{inbox}/messages/{msg_id}"
                    )
                    msg_resp = requests.get(msg_url, timeout=10)
                    if msg_resp.status_code == 200:
                        body = str(msg_resp.json())
                        match = re.search(r"\b(\d{4,8})\b", body)
                        if match:
                            return match.group(1)
        except Exception:
            pass
    raise TimeoutError(
        f"OTP not received in Mailinator inbox '{inbox}' after {max_retries * interval}s"
    )
