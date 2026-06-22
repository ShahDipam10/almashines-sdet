# Task 2 — Manual Test Cases

These are scenarios I identified during exploratory testing of the AlmaShines Sign Up flow that were **not automated**, along with the reasoning.

---

## Legend

| Column | Meaning |
|--------|---------|
| **TC-ID** | Test case identifier |
| **Priority** | P1 (Critical) / P2 (High) / P3 (Medium) |
| **Status** | Not Executed / Observed / Hypothetical |

---

## Section A — OTP & Email Delivery

| TC-ID | Test Name | Steps | Expected Result | Why Not Automated |
|-------|-----------|-------|-----------------|-------------------|
| M-001 | OTP delivered within SLA (< 60s) | 1. Register with fresh Mailinator email 2. Record time OTP email is sent 3. Record time OTP is received in inbox | OTP arrives in inbox within 60 seconds | Depends on live mail servers + Mailinator public API rate limits; flaky in CI |
| M-002 | OTP email contains correct sender name | 1. Complete registration 2. Open OTP email in Mailinator inbox | From-name is "AlmaShines" or similar brand name | Mailinator API returns limited metadata on free tier |
| M-003 | OTP expires after validity window | 1. Receive OTP 2. Wait > 10 minutes 3. Enter old OTP | System rejects expired OTP with "OTP expired" message | Requires waiting real minutes — impractical in automated suite |
| M-004 | Resend OTP sends a new (different) code | 1. Reach OTP screen 2. Click "Resend OTP" 3. Compare new email OTP vs original | New OTP is different from first; first OTP is invalidated | Requires comparing two live email deliveries with timing |
| M-005 | Resend OTP has cooldown / rate limit | 1. Click Resend OTP 2. Immediately click again 3. Repeat 5× | After N resends the button is disabled or shows a cooldown timer | Hard to assert cooldown duration reliably in automation |
| M-006 | OTP email is not sent to an already-registered address | 1. Use existing email for registration flow | No OTP email dispatched; system redirects to login instead | Relies on checking inbox for *absence* of mail — no reliable negative assertion via API |

---

## Section B — Social / SSO Signup (Out of Scope for Automation)

| TC-ID | Test Name | Steps | Expected Result | Why Not Automated |
|-------|-----------|-------|-----------------|-------------------|
| M-007 | Sign up with Google account | 1. Click "Sign Up with Google" 2. Complete Google OAuth | User is signed up and redirected to dashboard | Google OAuth pops up a browser window not controllable via Playwright without credentials/mocking |
| M-008 | Sign up with Facebook | 1. Click "Sign Up with Facebook" 2. Complete FB login | User is signed up | Same reason as M-007; Facebook auth is sandboxed |
| M-009 | Social signup creates account with matching email | 1. Sign up via Google 2. Try registering same Google email via form | System recognizes existing account from Google SSO | Requires a real Google account in the test environment |

---

## Section C — Role Selection & Join Step

| TC-ID | Test Name | Steps | Expected Result | Why Not Automated |
|-------|-----------|-------|-----------------|-------------------|
| M-010 | Each available role can be selected | 1. Reach role-selection step 2. Select each role option one by one | Each role is selectable; role-specific fields appear (if any) | Role options may vary by community; brittle to enumerate statically |
| M-011 | Mandatory community-association fields are enforced | 1. Try to join without filling required "association" fields | Form shows required-field errors | Requires knowing which fields are mandatory — varies by community config |
| M-012 | Terms & Conditions link opens in new tab | 1. Click T&C link | T&C document opens in a new browser tab | Opening new tabs is testable in Playwright, but verifying legal doc content is out of scope |
| M-013 | Joining without accepting terms is blocked | 1. Leave terms checkbox unchecked 2. Click Join | Error or button remains disabled | Checkbox state + submit blocking is testable, but skipped to avoid state pollution on live platform |
| M-014 | Privacy Policy link is present and reachable | 1. Check footer / signup form for Privacy Policy link 2. Click it | Privacy Policy page loads without 404 | Legal content verification is manual by nature |

---

## Section D — Cross-Browser & Device

| TC-ID | Test Name | Steps | Expected Result | Why Not Automated |
|-------|-----------|-------|-----------------|-------------------|
| M-015 | Signup works on Firefox | 1. Open signup URL in Firefox 2. Complete registration form | All UI elements render; flow works end to end | Playwright supports Firefox but test environment is Chromium-only for this submission |
| M-016 | Signup works on Safari (WebKit) | 1. Open in Safari / WebKit 2. Complete flow | Flow works without layout breaks | Requires macOS or WebKit-based test agent |
| M-017 | Signup works on Android Chrome (real device) | 1. Access URL on Android Chrome 2. Complete form | Forms are touch-friendly; keyboard does not cover inputs | Real device testing requires device farm (e.g. BrowserStack) |
| M-018 | iOS Safari keyboard does not obscure inputs | 1. Access URL on iPhone 2. Tap email field | Virtual keyboard opens but does not hide the active input | iOS behavior requires real device or accurate simulator |

---

## Section E — Security & Edge Cases

| TC-ID | Test Name | Steps | Expected Result | Why Not Automated |
|-------|-----------|-------|-----------------|-------------------|
| M-019 | SQL injection in email field | 1. Enter `' OR 1=1 --` as email 2. Submit | Server returns a validation error; no database error leaks | Security testing against a live production-adjacent platform requires explicit authorization |
| M-020 | XSS payload in name field | 1. Enter `<script>alert(1)</script>` as name 2. Complete registration | Script is not executed; input is escaped | Same reason — active exploitation against a live system is out of scope |
| M-021 | Very long input (1000 chars) in email field | 1. Paste 1000-character string as email | System rejects gracefully with max-length error, not a 500 | Risk of impacting server-side if 1000-char strings are stored |
| M-022 | Paste behavior — paste full email including spaces | 1. Copy ` user@example.com ` (with spaces) 2. Paste into email field | Platform trims spaces before validation | Paste behavior can differ by OS clipboard; manual verification is more reliable |
| M-023 | HTTPS enforced — HTTP redirects to HTTPS | 1. Access `http://www.almashines.com/dtc/account` | Redirected automatically to HTTPS | Network-layer redirects may involve CDN; Playwright follows them — assertion needs network intercept |

---

*Total manual test cases: 23*
*Automated test cases (see `tests/` directory): 34 (TC-001 through TC-034, with TC-033 and TC-034 marked `manual_skip`)*
