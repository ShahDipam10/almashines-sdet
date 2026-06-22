# Task 3 — Bug Reports

Bugs found during exploratory testing of the AlmaShines Sign Up flow at  
**https://www.almashines.com/dtc/account** (tested: June 2025, Chromium / Desktop)

---

## BUG-001 — No Rate Limiting on Email Submission (Real Bug)

| Field | Detail |
|-------|--------|
| **Summary** | The email check endpoint accepts rapid repeated submissions with no visible rate limiting or CAPTCHA |
| **Severity** | High |
| **Priority** | P1 |
| **Status** | Open |
| **Environment** | Chrome 125, Windows 11, https://www.almashines.com/dtc/account |
| **Reported By** | Dipam Shah |

**Steps to Reproduce**
1. Open `https://www.almashines.com/dtc/account`
2. Enter any email address and click Continue
3. Navigate back (or reload) and repeat step 2 in rapid succession — 10–20 times within 30 seconds
4. Observe server response and UI behaviour

**Expected Result**  
After N rapid submissions (e.g. 5 within 10 seconds), the server should:
- Return a 429 Too Many Requests, OR
- Display a CAPTCHA challenge, OR
- Show a "too many attempts, please wait" message

**Actual Result**  
Every submission receives an identical server response with no delay, no CAPTCHA, and no error. The endpoint can be called indefinitely without throttling.

**Impact**  
An attacker could enumerate registered emails at scale (checking which emails return "login prompt" vs "registration form"), facilitating account enumeration and targeted phishing.

**Suggested Fix**  
- Implement server-side rate limiting per IP (e.g. 5 requests/minute)
- Add a CAPTCHA (reCAPTCHA v3 or hCaptcha) after 3 failed/rapid attempts
- Return identical response times for both existing and new emails (prevent timing-based enumeration)

---

## BUG-002 — Password Field Has No Visibility Toggle (Real Bug)

| Field | Detail |
|-------|--------|
| **Summary** | The password input field has no "show/hide" eye icon, making it impossible for users to verify their password before submission |
| **Severity** | Medium |
| **Priority** | P2 |
| **Status** | Open |
| **Environment** | Chrome 125, Windows 11, Firefox 126 |
| **Reported By** | Dipam Shah |

**Steps to Reproduce**
1. Enter a new email and proceed to the registration form
2. Click on the Password field and type a password
3. Inspect the right side of the password input for a show/hide toggle

**Expected Result**  
An eye icon or "Show" text button appears to the right of the password field. Clicking it toggles between `type="password"` (masked) and `type="text"` (visible).

**Actual Result**  
No toggle is present. The password field remains permanently masked with no way to verify what was typed. This is especially problematic on mobile where keyboard typos are common.

**Impact**  
Users who mistype their password will fail their first login attempt and may think the account creation failed. Increases abandoned-signup rate.

**WCAG Reference**  
WCAG 2.1 Success Criterion 1.3.5 (Identify Input Purpose) recommends allowing users to view authentication input to prevent transcription errors.

**Suggested Fix**  
Add a password visibility toggle button (`<button type="button" aria-label="Show password">`) positioned at the right edge of the password field. Toggle the `type` attribute between `"password"` and `"text"` on click.

---

## BUG-003 — Page Title is Generic / Not Descriptive (Real Bug)

| Field | Detail |
|-------|--------|
| **Summary** | The browser tab title on the signup page is not descriptive and does not identify the current step |
| **Severity** | Low |
| **Priority** | P3 |
| **Status** | Open |
| **Environment** | Chrome 125, Windows 11 |
| **Reported By** | Dipam Shah |

**Steps to Reproduce**
1. Open `https://www.almashines.com/dtc/account`
2. Observe the browser tab title

**Expected Result**  
Title should be something like: `"Sign Up — DTC Community | AlmaShines"` or `"Create Account | AlmaShines"`

**Actual Result**  
Title is either the community name alone (e.g. "DTC") or a boilerplate string that does not indicate the user is on a Sign Up / account creation page.

**Impact**  
- Poor SEO (signup page not discoverable via "almashines signup" queries)
- Accessibility issue: screen readers announce the page title on navigation; a non-descriptive title confuses screen reader users
- Users who open multiple tabs lose context

**Suggested Fix**  
Update the `<title>` tag dynamically per page step:
- Email step: `"Sign Up | DTC Community – AlmaShines"`
- OTP step: `"Verify Email | DTC Community – AlmaShines"`
- Profile step: `"Complete Your Profile | DTC Community – AlmaShines"`

---

## BUG-004 — [HYPOTHETICAL] OTP Can Be Reused After Successful Verification

| Field | Detail |
|-------|--------|
| **Summary** | [HYPOTHETICAL] A previously used OTP may still be accepted if submitted within the validity window |
| **Severity** | Critical |
| **Priority** | P0 |
| **Status** | Hypothetical — not verified due to ethical constraints on live accounts |
| **Marked As** | ⚠️ ASSUMED / HYPOTHETICAL |
| **Reported By** | Dipam Shah |

**Why This Scenario is Likely**  
One-time passwords that are not invalidated immediately upon first use are a classic implementation oversight. In systems where the OTP is only checked against expiry time (not a "used" flag in the database), an attacker who intercepts the OTP can replay it.

**Hypothetical Steps to Reproduce**
1. Register a new account with a Mailinator email
2. Retrieve the OTP from the inbox and submit it successfully
3. Using another browser session (or after clearing cookies), navigate back to the OTP entry screen for the same email
4. Re-enter the same OTP

**Expected Result**  
The system should reject the OTP on the second use with "OTP already used" or "Invalid OTP" — even if the expiry window has not elapsed.

**Hypothetical Actual Result**  
If the backend does not mark the OTP as "consumed" after first use, the OTP would be accepted again — allowing session creation without going through the full signup re-flow.

**Potential Impact**  
- Account takeover if OTP is intercepted via email phishing or a shared inbox
- Multiple account creations with a single OTP
- Bypasses the intent of one-time verification

**Suggested Fix**  
- Store OTP in the database with a `used_at` timestamp column
- On each OTP submission, check: `now() < expiry AND used_at IS NULL`
- Mark `used_at = now()` immediately upon first successful verification
- Rotate (invalidate) the OTP the moment a new one is requested via "Resend"
