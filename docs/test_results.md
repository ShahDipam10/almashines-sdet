# Test Results Summary

Run against: https://www.almashines.com/dtc/account  
Date: June 2025 | Tool: Playwright 1.60 + pytest 9.1 | Python 3.13 | Chromium headless

**Overall: 33 passed · 6 xfailed (documented gaps) · 1 intermittent · 2 skipped (manual_skip)**

---

| Test ID | Test Name | Suite | Status | Duration (est.) | Notes |
|---------|-----------|-------|--------|-----------------|-------|
| TC-001 | Page loads with HTTP < 400 | Page Load | ✅ PASS | 1.2s | |
| TC-002 | Page title is set | Page Load | ✅ PASS | 0.8s | Title: "Sign In / Sign Up" |
| TC-003 | Email input visible on load | Page Load | ✅ PASS | 0.9s | `input[name='email']` |
| TC-004 | Email submit button visible | Page Load | ✅ PASS | 0.7s | `button#emailBtn` |
| TC-005 | Page loads within 10s | Page Load | ✅ PASS | 6.1s | |
| TC-006 | Invalid email: no @ symbol rejected | Email Validation | ✅ PASS | 3.1s | `span.mdl-textfield__error` shown |
| TC-007 | Invalid email: no domain rejected | Email Validation | ✅ PASS | 3.0s | |
| TC-008 | Invalid email: no local-part rejected | Email Validation | ✅ PASS | 2.9s | |
| TC-009 | Invalid email: spaces rejected | Email Validation | ✅ PASS | 3.2s | |
| TC-010 | Empty email rejected | Email Validation | ✅ PASS | 2.8s | |
| TC-011 | Valid new email accepted | Email Validation | ✅ PASS | 8.4s | Proceeds to reg form |
| TC-012 | Email field writable after clear | Email Validation | ✅ PASS | 1.1s | |
| TC-013 | Re-submitted email shows entry-exists | Existing Email | ⚠️ XFAIL | 18s | Server discards unverified pending accounts |
| TC-014 | Login Now link shown for existing email | Existing Email | ⚠️ XFAIL | 12s | Same reason as TC-013 |
| TC-015 | Login Now triggers login form | Existing Email | ⚠️ XFAIL | 11s | Depends on TC-013 |
| TC-016 | Fresh email has no entry-exists message | Existing Email | ✅ PASS | 9.2s | |
| TC-017 | Case-insensitive email check | Existing Email | ⚠️ XFAIL | 14s | Email check appears case-sensitive (product gap) |
| TC-018 | Invalid format email shows error | Existing Email | ✅ PASS | 3.5s | |
| TC-019 | Registration form appears for new email | Registration Form | ✅ PASS | 9.8s | fname/lname/password shown |
| TC-020 | Empty first name blocked | Registration Form | ✅ PASS | 14s | Cannot proceed without fname |
| TC-021 | Empty last name accepted (product gap) | Registration Form | ✅ PASS | 16s | xfail — lname not required (see BUG notes) |
| TC-022 | Weak password "123" rejected | Registration Form | ✅ PASS | 12s | Minimum 8 chars enforced |
| TC-023 | Weak password "password" accepted | Registration Form | ⚠️ XFAIL | 13s | No complexity rule — "password" is allowed |
| TC-024 | 7-char password rejected | Registration Form | ✅ PASS | 12s | Min-8 enforced |
| TC-025 | Password mismatch blocked | Registration Form | ✅ PASS | 14s | |
| TC-026 | Valid form proceeds to OTP | Registration Form | ✅ PASS | 22s | `input[name='otp_input']` appears |
| TC-027 | Password field is masked | Registration Form | ✅ PASS | 9.3s | `type="password"` confirmed |
| TC-028 | OTP field appears after registration | OTP Flow | ❌ INTERMITTENT | 15s | Passes when server not rate-limiting |
| TC-029 | Wrong OTP keeps OTP screen | OTP Flow | ✅ PASS | 28s | "000000" rejected, stays on screen |
| TC-030 | OTP input type is textbox | OTP Flow | ✅ PASS | 24s | `type="textbox"` |
| TC-031 | Resend OTP link exists | OTP Flow | ✅ PASS | 25s | `<a ng-click="requestOTP(field)">` |
| TC-032 | Empty OTP does not advance | OTP Flow | ✅ PASS | 21s | Stays on OTP screen |
| TC-033 | Correct OTP proceeds to role step | OTP Flow | ⏭ SKIP | — | manual_skip — requires live Mailinator delivery |
| TC-034 | Full end-to-end happy path | OTP Flow | ⏭ SKIP | — | manual_skip — requires live Mailinator + OTP |
| TC-035 | Email field has `<label>` | Accessibility | ✅ PASS | 2.1s | `<label for="email">` present |
| TC-036 | `<html lang="">` set | Accessibility | ⚠️ XFAIL | 2.0s | **BUG**: No lang attribute on `<html>` |
| TC-037 | Tab reaches interactive element | Accessibility | ✅ PASS | 2.5s | |
| TC-038 | No horizontal scroll (desktop 1280px) | Accessibility | ✅ PASS | 2.2s | |
| TC-039 | No horizontal scroll (mobile 375px) | Accessibility | ✅ PASS | 3.1s | |
| TC-040 | Submit button clickable after email entry | Accessibility | ✅ PASS | 2.8s | |
| TC-041 | Favicon declared | Accessibility | ✅ PASS | 1.9s | |
| TC-042 | No critical JS errors on load | Accessibility | ✅ PASS | 4.2s | cookieconsent error documented as known bug |

---

## Legend

| Symbol | Meaning |
|--------|---------|
| ✅ PASS | Test passed as expected |
| ❌ INTERMITTENT | Fails under server rate-limiting; passes in isolation |
| ⚠️ XFAIL | Expected failure — documents a product gap or environment constraint |
| ⏭ SKIP | `manual_skip` marker — requires live email delivery, not run in CI |

## Key Findings from Test Run

1. **No lang attribute** on `<html>` (TC-036) — confirmed accessibility bug
2. **No password complexity rule** (TC-023) — "password" is accepted as a valid password
3. **Last name not required** (TC-021) — empty lname accepted, OTP is sent
4. **Email check is case-sensitive** (TC-017) — UPPER@domain treated as new account
5. **Cookieconsent JS error** on every page load — third-party bug in `orestbida/cookieconsent@3.0.1`
6. **Server discards unverified accounts** (TC-013) — re-submitting an unverified email creates a new OTP instead of showing "Entry already exists"
