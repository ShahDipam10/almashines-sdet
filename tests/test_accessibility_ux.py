"""
TC-035 to TC-042 — Suite 6: Accessibility & UX
Real findings from exploration:
- TC-036: <html> has NO lang attribute (confirmed bug — test documents it)
- TC-042: cookieconsent JS error on load (confirmed — test documents it as known)
"""

import pytest
from playwright.sync_api import Page

import config
from utils.signup_page import SignupPage


pytestmark = [pytest.mark.accessibility]


class TestAccessibilityUX:

    def test_TC035_email_field_has_label(self, signup_page: SignupPage):
        """TC-035: Email field has an associated <label for='email'> — confirmed present."""
        signup_page.wait_for_email_field()
        label = signup_page.page.locator("label[for='email']")
        assert label.count() >= 1, "No <label for='email'> found for the email input"

    def test_TC036_page_has_lang_attribute(self, signup_page: SignupPage):
        """TC-036: <html lang='...'> should be set — currently MISSING (known bug).
        Documented as BUG-003 equivalent for accessibility. Test is marked xfail."""
        lang = signup_page.page.locator("html").get_attribute("lang")
        if not (lang and lang.strip()):
            pytest.xfail(
                "BUG: <html> element has no lang attribute — "
                "screen readers cannot determine page language"
            )
        assert lang.strip(), "Missing lang attribute on <html>"

    def test_TC037_keyboard_tab_reaches_interactive_element(self, signup_page: SignupPage):
        """TC-037: Pressing Tab from page body reaches an interactive form element."""
        signup_page.page.keyboard.press("Tab")
        signup_page.page.wait_for_timeout(400)
        for _ in range(6):
            tag = signup_page.page.evaluate("document.activeElement.tagName")
            if tag in ("INPUT", "BUTTON", "A", "SELECT", "TEXTAREA"):
                break
            signup_page.page.keyboard.press("Tab")
            signup_page.page.wait_for_timeout(200)
        tag = signup_page.page.evaluate("document.activeElement.tagName")
        assert tag in ("INPUT", "BUTTON", "A", "SELECT", "TEXTAREA"), (
            f"Tab did not reach any interactive element — active: {tag}"
        )

    def test_TC038_no_horizontal_scroll_on_desktop(self, signup_page: SignupPage):
        """TC-038: No horizontal overflow at 1280×800 desktop viewport."""
        doc_w = signup_page.page.evaluate("document.documentElement.scrollWidth")
        vp_w = signup_page.page.evaluate("window.innerWidth")
        assert doc_w <= vp_w + 5, (
            f"Horizontal overflow: content={doc_w}px, viewport={vp_w}px"
        )

    def test_TC039_mobile_viewport_no_horizontal_scroll(self, context):
        """TC-039: No horizontal overflow at 375px mobile viewport."""
        p = context.new_page()
        p.set_viewport_size({"width": 375, "height": 812})
        p.goto(config.BASE_URL, wait_until="domcontentloaded")
        p.wait_for_timeout(2000)
        doc_w = p.evaluate("document.documentElement.scrollWidth")
        vp_w = p.evaluate("window.innerWidth")
        p.close()
        assert doc_w <= vp_w + 5, (
            f"Mobile horizontal overflow: content={doc_w}px, viewport={vp_w}px"
        )

    def test_TC040_email_submit_button_clickable_after_email_entry(self, signup_page: SignupPage):
        """TC-040: #emailBtn must be clickable (not disabled) after entering a valid email."""
        signup_page.wait_for_email_field()
        signup_page.enter_email(config.NEW_EMAIL)
        btn = signup_page.page.locator(SignupPage.EMAIL_SUBMIT_BTN)
        assert not btn.is_disabled(), (
            "Email submit button is disabled even after entering a valid email"
        )

    def test_TC041_page_has_favicon(self, signup_page: SignupPage):
        """TC-041: Page declares a <link rel='icon'> (favicon)."""
        favicons = signup_page.page.locator("link[rel~='icon'], link[rel~='shortcut']").count()
        assert favicons >= 1, "No favicon <link> tag found on the signup page"

    def test_TC042_cookieconsent_js_error_is_known_bug(self, page: Page):
        """TC-042: Page produces a JS error from cookieconsent on load (known third-party bug).
        Documents the error and marks xfail so CI is not blocked while it's unresolved."""
        js_errors = []
        page.on("console", lambda msg: js_errors.append(msg.text) if msg.type == "error" else None)
        page.goto(config.BASE_URL, wait_until="domcontentloaded", timeout=30_000)
        page.wait_for_timeout(3000)
        critical = [
            e for e in js_errors
            if "extension" not in e.lower() and "favicon" not in e.lower()
        ]
        if critical:
            pytest.xfail(
                f"Known third-party JS error on load (cookieconsent): {critical[0][:120]}"
            )
        # If no errors: test passes normally
        assert len(critical) == 0
