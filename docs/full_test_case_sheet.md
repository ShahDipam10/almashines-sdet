# AlmaShines Sign Up — Complete Manual Test Case Sheet

**URL:** https://www.almashines.com/dtc/account  
**Tester:** Dipam Shah  
**Version:** 1.0 | June 2025  
**Total Cases:** 65

---

## Instructions for Google Sheets / Excel
Copy the table below and paste into Google Sheets using **Paste Special → Paste values only**.  
Or import this file directly: Sheets → File → Import → Upload.

---

| TC ID | Test Name | Module | Priority | Type | Preconditions | Test Steps | Expected Result | Actual Result | Status | Automated? | Notes |
|-------|-----------|--------|----------|------|---------------|------------|-----------------|---------------|--------|------------|-------|
| TC-001 | Page loads successfully | Page Load | P1 | Smoke | Browser open, internet available | 1. Open https://www.almashines.com/dtc/account | Page loads with HTTP 200, no error screen | | Not Run | Yes | |
| TC-002 | Page title is descriptive | Page Load | P2 | Smoke | Page loaded | 1. Check browser tab title | Title reads "Sign In / Sign Up" or similar — not blank | | Not Run | Yes | Actual: "Sign In / Sign Up" |
| TC-003 | Email input visible on load | Page Load | P1 | Smoke | Page loaded | 1. Check for email input field | Email input field visible and interactable | | Not Run | Yes | Selector: input[name='email'] |
| TC-004 | Submit button visible on load | Page Load | P1 | Smoke | Page loaded | 1. Check for submit/arrow button | Submit button (#emailBtn) visible on page | | Not Run | Yes | Icon button, no visible text |
| TC-005 | Page loads within 10 seconds | Page Load | P2 | Performance | Network available | 1. Record time before navigation 2. Navigate to URL 3. Wait for networkidle 4. Record end time | Total load time under 10 seconds | | Not Run | Yes | |
| TC-006 | No-@ email rejected | Email Validation | P1 | Negative | Page loaded | 1. Enter "notanemail" in email field 2. Click submit | Error message shown, form does not advance | | Not Run | Yes | Error: "Please enter a valid E-mail Address" |
| TC-007 | No-domain email rejected | Email Validation | P1 | Negative | Page loaded | 1. Enter "missing@" 2. Click submit | Error message shown | | Not Run | Yes | |
| TC-008 | No-local-part email rejected | Email Validation | P1 | Negative | Page loaded | 1. Enter "@nodomain.com" 2. Click submit | Error message shown | | Not Run | Yes | |
| TC-009 | Email with spaces rejected | Email Validation | P2 | Negative | Page loaded | 1. Enter "spaces in@test.com" 2. Click submit | Error message shown | | Not Run | Yes | |
| TC-010 | Empty email rejected | Email Validation | P1 | Negative | Page loaded | 1. Leave email field blank 2. Click submit | Error message shown, form does not advance | | Not Run | Yes | |
| TC-011 | Valid new email accepted | Email Validation | P1 | Positive | Page loaded, fresh Mailinator email ready | 1. Enter a new unique email (e.g. test_123@mailinator.com) 2. Click submit | Registration form appears (first name, last name, password fields) | | Not Run | Yes | |
| TC-012 | Email field re-writable after error | Email Validation | P2 | Usability | Page loaded | 1. Enter invalid email 2. Click submit (error shown) 3. Clear field and enter valid email | Field accepts new input correctly | | Not Run | Yes | |
| TC-013 | Existing email shows entry-exists message | Existing Email | P1 | Positive | A fully verified registered email is known | 1. Enter a known registered email 2. Click submit | "Entry already exists." message appears with "Login Now" link | | Not Run | Yes* | *Requires verified account. Server discards unverified pending accounts |
| TC-014 | Login Now link present for existing email | Existing Email | P1 | Positive | Same as TC-013 | 1. Enter known registered email 2. Click submit 3. Observe page | "Login Now" clickable link appears alongside exists message | | Not Run | Yes* | |
| TC-015 | Login Now link opens login form | Existing Email | P1 | Positive | TC-013 preconditions met | 1. Enter existing email 2. Click submit 3. Click "Login Now" | Password/login form appears | | Not Run | Yes* | |
| TC-016 | Fresh email shows no entry-exists message | Existing Email | P1 | Negative | Page loaded | 1. Enter a brand new unique email 2. Click submit | Registration form appears — NO "Entry already exists." message | | Not Run | Yes | |
| TC-017 | Email check is case-insensitive | Existing Email | P2 | Regression | A verified registered email is known | 1. Enter known email in UPPERCASE 2. Click submit | Same "Entry already exists." message shown | | Not Run | Yes* | Bug: currently case-sensitive |
| TC-018 | Invalid format email shows error | Existing Email | P2 | Negative | Page loaded | 1. Enter "notvalid@@" 2. Click submit | "Please enter a valid E-mail Address" error shown | | Not Run | Yes | |
| TC-019 | Registration form appears for new email | Registration Form | P1 | Positive | Fresh email ready | 1. Enter new email 2. Click submit | First name, last name, password, re-type password fields visible | | Not Run | Yes | |
| TC-020 | Empty first name blocked | Registration Form | P1 | Negative | Registration form visible | 1. Leave first name blank 2. Fill last name, password 3. Click SIGN UP | Form does not advance to OTP step | | Not Run | Yes | |
| TC-021 | Empty last name accepted (product gap) | Registration Form | P2 | Negative | Registration form visible | 1. Fill first name 2. Leave last name blank 3. Fill password 4. Click SIGN UP | Bug: form accepts empty last name and advances to OTP | | Not Run | Yes | Product gap — last name should be required |
| TC-022 | Password "123" rejected (too short) | Registration Form | P1 | Negative | Registration form visible | 1. Fill name fields 2. Enter "123" as password 3. Click SIGN UP | Error: password too short (minimum 8 characters) | | Not Run | Yes | |
| TC-023 | Password "password" accepted (no complexity rule) | Registration Form | P2 | Negative | Registration form visible | 1. Fill name fields 2. Enter "password" 3. Click SIGN UP | Bug: "password" accepted — no complexity rule enforced | | Not Run | Yes | Product gap |
| TC-024 | 7-character password rejected | Registration Form | P1 | Negative | Registration form visible | 1. Fill name fields 2. Enter "abcdefg" (7 chars) 3. Click SIGN UP | Error: minimum 8 characters required | | Not Run | Yes | |
| TC-025 | Password mismatch blocked | Registration Form | P1 | Negative | Registration form visible | 1. Fill name fields 2. Enter "TestPass@123" as password 3. Enter "WrongPass@123" as re-type 4. Click SIGN UP | Error shown, OTP step NOT reached | | Not Run | Yes | |
| TC-026 | Valid form proceeds to OTP | Registration Form | P1 | Positive | Registration form visible | 1. Enter valid first name, last name 2. Enter matching password ≥8 chars 3. Click SIGN UP | OTP verification screen appears | | Not Run | Yes | |
| TC-027 | Password field is masked | Registration Form | P1 | Security | Registration form visible | 1. Click on password field 2. Type any text 3. Observe characters | Characters shown as dots/asterisks — not visible | | Not Run | Yes | input type="password" confirmed |
| TC-028 | OTP field appears after registration | OTP Flow | P1 | Positive | Valid registration form submitted | 1. Complete registration form with valid data 2. Click SIGN UP | OTP input field (input[name='otp_input']) appears | | Not Run | Yes | Intermittent under rate-limiting |
| TC-029 | Wrong OTP keeps user on OTP screen | OTP Flow | P1 | Negative | OTP screen visible | 1. Enter "000000" as OTP 2. Click VERIFY | Error shown or user stays on OTP screen | | Not Run | Yes | |
| TC-030 | OTP input type is correct | OTP Flow | P2 | Functional | OTP screen visible | 1. Inspect OTP input field | Field type is "textbox", accepts only numeric input | | Not Run | Yes | type="textbox" confirmed |
| TC-031 | Resend OTP link exists | OTP Flow | P2 | Functional | OTP screen visible | 1. Check OTP screen for resend option | "Resend OTP" link visible | | Not Run | Yes | <a ng-click="requestOTP(field)"> |
| TC-032 | Empty OTP does not advance | OTP Flow | P1 | Negative | OTP screen visible | 1. Leave OTP field blank 2. Click VERIFY | User stays on OTP screen | | Not Run | Yes | |
| TC-033 | Correct OTP advances to role step | OTP Flow | P1 | Positive | OTP received in Mailinator inbox | 1. Enter correct OTP from Mailinator 2. Click VERIFY | User moves past OTP screen to role/join step | | Not Run | Manual | Requires live email delivery |
| TC-034 | Full end-to-end happy path signup | OTP Flow | P1 | E2E | Fresh Mailinator email, internet access | 1. Enter new email 2. Fill registration form 3. Enter correct OTP from Mailinator 4. Select role 5. Accept terms 6. Click Join | Signup complete, user redirected to dashboard/feed | | Not Run | Manual | Full happy path |
| TC-035 | Email field has accessible label | Accessibility | P2 | Accessibility | Page loaded | 1. Inspect email input for <label> or aria-label | <label for="email"> present and readable | | Not Run | Yes | Confirmed: label exists |
| TC-036 | HTML element has lang attribute | Accessibility | P2 | Accessibility | Page loaded | 1. View page source 2. Check <html> tag | <html lang="en"> or similar present | | Not Run | Yes | BUG: lang attribute missing |
| TC-037 | Tab key reaches interactive element | Accessibility | P2 | Accessibility | Page loaded | 1. Click somewhere on page 2. Press Tab key 3. Observe focused element | Focus moves to an input, button, or link | | Not Run | Yes | |
| TC-038 | No horizontal scroll at desktop (1280px) | Accessibility | P2 | Responsive | Page loaded at 1280×800 | 1. Load page at 1280px width 2. Check for horizontal scrollbar | No horizontal overflow | | Not Run | Yes | |
| TC-039 | No horizontal scroll on mobile (375px) | Accessibility | P2 | Responsive | Browser at 375px width | 1. Set viewport to 375×812 2. Load page 3. Check for horizontal scrollbar | No horizontal overflow on mobile | | Not Run | Yes | |
| TC-040 | Submit button clickable after email entry | Accessibility | P1 | Functional | Page loaded | 1. Enter valid email in field 2. Check submit button state | Button is enabled and clickable | | Not Run | Yes | |
| TC-041 | Page has favicon | Accessibility | P3 | Branding | Page loaded | 1. Check browser tab for favicon 2. Inspect <head> for <link rel="icon"> | Favicon present | | Not Run | Yes | |
| TC-042 | No critical JS errors on load | Accessibility | P2 | Functional | Page loaded | 1. Open browser DevTools → Console 2. Reload page 3. Check for red errors | No JS errors in console | | Not Run | Yes | Known bug: cookieconsent error from third-party script |
| M-001 | OTP delivered within 60 seconds | OTP / Email | P1 | Performance | Mailinator inbox open | 1. Complete registration form 2. Click SIGN UP 3. Record time 4. Check Mailinator inbox | OTP email arrives within 60 seconds | | Not Run | No | Depends on mail server SLA |
| M-002 | OTP email has correct sender name | OTP / Email | P2 | Functional | OTP email received | 1. Open OTP email in Mailinator 2. Check "From" field | Sender shown as "AlmaShines" or platform name | | Not Run | No | Mailinator API limited on free tier |
| M-003 | OTP expires after validity window | OTP / Email | P1 | Security | OTP email received | 1. Receive OTP 2. Wait 10+ minutes 3. Enter old OTP 4. Click VERIFY | Error: "OTP expired" or similar | | Not Run | No | Requires waiting real time |
| M-004 | Resend OTP sends a new code | OTP / Email | P1 | Functional | OTP screen visible | 1. Note first OTP from Mailinator 2. Click "Resend OTP" 3. Check Mailinator for second email 4. Compare OTPs | Second OTP is different from first; first OTP no longer valid | | Not Run | No | Requires comparing two live emails |
| M-005 | Resend OTP has cooldown/rate limit | OTP / Email | P2 | Security | OTP screen visible | 1. Click Resend OTP 5 times rapidly | After N resends, button is disabled or cooldown timer shown | | Not Run | No | Cannot assert cooldown duration reliably |
| M-006 | OTP email not sent for already-registered email | OTP / Email | P2 | Negative | Known registered email | 1. Enter registered email 2. Check Mailinator inbox after submit | No OTP email dispatched for existing accounts | | Not Run | No | Checking absence of mail — unreliable in automation |
| M-007 | Sign up with Google account | Social Auth | P1 | Positive | Google account credentials available | 1. Click "CONNECT WITH GOOGLE" 2. Complete Google OAuth 3. Observe result | User signed up and redirected to dashboard | | Not Run | No | Google OAuth popup not automatable |
| M-008 | Sign up with Facebook account | Social Auth | P1 | Positive | Facebook account available | 1. Click "CONNECT WITH FACEBOOK" 2. Complete Facebook login | User signed up | | Not Run | No | Facebook auth is sandboxed |
| M-009 | Sign up with LinkedIn account | Social Auth | P2 | Positive | LinkedIn account available | 1. Click "CONNECT WITH LINKEDIN" 2. Complete LinkedIn login | User signed up | | Not Run | No | Same reason as FB |
| M-010 | Social signup recognises existing social email | Social Auth | P2 | Regression | Google/Facebook account already registered | 1. Sign up via Google 2. Try registering same email via form | System recognises existing account from social SSO | | Not Run | No | Requires real social account |
| M-011 | Each available role can be selected | Role Selection | P1 | Functional | OTP verified, role selection screen visible | 1. For each role option, click it 2. Observe selection state | Each role is selectable; role-specific fields appear | | Not Run | No | Role options vary by community config |
| M-012 | Mandatory association fields enforced | Role Selection | P1 | Negative | Role selection visible | 1. Select a role 2. Leave required fields blank 3. Click Join | Required field errors shown, cannot proceed | | Not Run | No | Fields vary per community |
| M-013 | Terms & Conditions link opens in new tab | Role Selection | P2 | Functional | Role selection visible, T&C link present | 1. Click the Terms & Conditions link | T&C document opens in a new browser tab | | Not Run | No | Legal content verification is manual |
| M-014 | Joining without accepting terms blocked | Role Selection | P1 | Negative | Role selection visible | 1. Select role 2. Leave terms checkbox unchecked 3. Click Join | Error shown or Join button disabled | | Not Run | No | Avoid polluting live platform with test accounts |
| M-015 | Privacy Policy link present and reachable | Role Selection | P3 | Functional | Page loaded | 1. Look for Privacy Policy link 2. Click it | Privacy Policy page loads (no 404) | | Not Run | No | Legal content is manual by nature |
| M-016 | Signup works on Firefox | Cross-Browser | P2 | Compatibility | Firefox installed | 1. Open signup URL in Firefox 2. Complete flow up to OTP | All UI elements render correctly; flow works | | Not Run | No | Test env is Chromium-only |
| M-017 | Signup works on Safari/WebKit | Cross-Browser | P2 | Compatibility | Safari or WebKit available | 1. Open signup URL in Safari 2. Complete flow | Flow works without layout breaks | | Not Run | No | Requires macOS or WebKit agent |
| M-018 | Signup works on Android Chrome (real device) | Cross-Browser | P2 | Compatibility | Android device available | 1. Access URL on Android Chrome 2. Complete form | Forms are touch-friendly; keyboard does not cover inputs | | Not Run | No | Real device required |
| M-019 | iOS Safari keyboard does not obscure inputs | Cross-Browser | P2 | Usability | iPhone or iOS simulator | 1. Open URL on iPhone Safari 2. Tap email field | Virtual keyboard opens but does not hide input field | | Not Run | No | iOS behavior requires real device |
| M-020 | SQL injection in email field | Security | P1 | Security | Page loaded | 1. Enter ' OR 1=1 -- as email 2. Click submit | Validation error shown; no database error leaks in response | | Not Run | No | Active security testing requires explicit authorization |
| M-021 | XSS payload in name field | Security | P1 | Security | Registration form visible | 1. Enter <script>alert(1)</script> as first name 2. Complete and submit form | Script is not executed; input is escaped/sanitised | | Not Run | No | Out of scope for live platform testing |
| M-022 | Very long input (1000 chars) in email field | Security | P2 | Boundary | Page loaded | 1. Paste 1000-character string in email field 2. Click submit | Graceful error shown; no server 500 error | | Not Run | No | Risk of impacting server |
| M-023 | HTTP redirects to HTTPS | Security | P1 | Security | HTTP URL access | 1. Navigate to http://www.almashines.com/dtc/account | Automatically redirected to HTTPS version | | Not Run | No | Network-layer redirect; may involve CDN |

---

## Summary

| Category | Count |
|----------|-------|
| Automated (pytest) | 40 |
| Manual only | 23 |
| Skipped in automation (manual_skip) | 2 |
| **Total** | **65** |

| Priority | Count |
|----------|-------|
| P1 (Critical) | 34 |
| P2 (High) | 26 |
| P3 (Low) | 3 |
| **Total** | **65** |

| Type | Count |
|------|-------|
| Positive / Happy Path | 18 |
| Negative / Validation | 22 |
| Security | 5 |
| Accessibility | 9 |
| Performance | 2 |
| Cross-Browser / Compatibility | 4 |
| Regression | 3 |
| E2E | 1 |
| **Total** | **65** |
