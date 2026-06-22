# AlmaShines Sign Up — Automated Test Suite

Playwright + Python + pytest automation for the Sign Up flow at  
**https://www.almashines.com/dtc/account**

---

## Project Structure

```
almashines-sdet/
├── conftest.py                    # Fixtures, auto-screenshot on failure
├── config.py                     # All test data & configuration
├── pytest.ini                    # Markers, HTML report config
├── requirements.txt              # Python dependencies
│
├── utils/
│   └── signup_page.py            # Page Object Model (POM)
│
├── tests/
│   ├── test_page_load.py         # Suite 1 — TC-001..005: Page load & render
│   ├── test_email_validation.py  # Suite 2 — TC-006..012: Email format validation
│   ├── test_existing_email.py    # Suite 3 — TC-013..018: Existing email / login redirect
│   ├── test_registration_form.py # Suite 4 — TC-019..027: Registration form validation
│   ├── test_otp_flow.py          # Suite 5 — TC-028..034: OTP verification
│   └── test_accessibility_ux.py  # Suite 6 — TC-035..042: Accessibility & UX
│
├── docs/
│   ├── manual_test_cases.md      # Task 2 — 23 manual test cases
│   └── bug_reports.md            # Task 3 — 3 real + 1 hypothetical bug reports
│
└── reports/
    ├── report.html               # Generated HTML test report
    └── screenshots/              # Auto-captured on test failure
```

---

## Setup

### Prerequisites

- Python 3.10+
- `pip`

### Install

```bash
# Clone the repo
git clone https://github.com/ShahDipam10/almashines-sdet.git
cd almashines-sdet

# Install Python dependencies
pip install -r requirements.txt

# Install Playwright browsers (Chromium only)
playwright install chromium
```

---

## Running Tests

### Full suite (excluding OTP live-email tests)

```bash
pytest -m "not manual_skip"
```

### Smoke tests only (fastest, for CI gate)

```bash
pytest -m smoke
```

### Specific suite

```bash
pytest tests/test_page_load.py
pytest tests/test_email_validation.py
pytest tests/test_existing_email.py
pytest tests/test_registration_form.py
pytest tests/test_otp_flow.py
pytest tests/test_accessibility_ux.py
```

### Run with visible browser (headed mode)

```bash
pytest --headed -m "not manual_skip"
```

### Run OTP live-email tests (requires Mailinator delivery)

```bash
pytest -m manual_skip
```

> **Note:** `manual_skip` tests require live email delivery. Run them in an environment with internet access and enough time for Mailinator to receive the OTP (usually < 60 s).

---

## Test Coverage Table

| Suite | TC-IDs | Count | Marker | Auto / Manual |
|-------|--------|-------|--------|---------------|
| Page Load & Render | TC-001–005 | 5 | `smoke` | Automated |
| Email Validation | TC-006–012 | 7 | `regression, negative` | Automated |
| Existing Email Path | TC-013–018 | 6 | `regression` | Automated |
| Registration Form | TC-019–027 | 9 | `regression` | Automated |
| OTP Flow (structural) | TC-028–032 | 5 | `regression` | Automated |
| OTP Flow (live email) | TC-033–034 | 2 | `manual_skip` | Semi-automated |
| Accessibility & UX | TC-035–042 | 8 | `accessibility` | Automated |
| **Manual cases** | M-001–023 | 23 | — | Manual only |
| **Total** | | **65** | | |

---

## Configuration

Edit `config.py` to adjust:

| Key | Default | Purpose |
|-----|---------|---------|
| `BASE_URL` | `https://www.almashines.com/dtc/account` | Target URL |
| `EXISTING_EMAIL` | `dipamshah@mailinator.com` | Known registered email (update if needed) |
| `NEW_EMAIL` | auto-generated timestamp | Fresh Mailinator inbox per run |
| `NEW_USER_NAME` | `Dipam Shah` | Name used in registration |
| `NEW_PASSWORD` | `Test@1234!` | Password for new accounts |
| `HEADLESS` | `True` | Set `False` to see the browser |
| `SLOW_MO` | `0` | Milliseconds between actions (increase for debugging) |
| `TIMEOUT` | `30000` | Default wait timeout in ms |

---

## Why Playwright?

| Factor | Playwright | Selenium |
|--------|-----------|---------|
| **Auto-wait** | Built-in smart waits | Explicit `WebDriverWait` required |
| **Network interception** | First-class (`page.route()`) | Requires proxy |
| **Multiple browsers** | Chromium, Firefox, WebKit — one API | Separate drivers per browser |
| **Async / parallel** | Native support | External grid needed |
| **Installation** | `pip install playwright` + `playwright install` | Browser drivers + bindings |
| **Speed** | Faster (no WebDriver protocol overhead) | Slower round-trips |

Playwright was chosen for its developer ergonomics, built-in smart waits, and first-class Python support.

---

## Known Limitations

1. **OTP tests need live email** — TC-033 and TC-034 depend on Mailinator delivering an OTP in real time. They are marked `manual_skip` and excluded from the default run.

2. **`EXISTING_EMAIL` must be a real registered account** — `config.EXISTING_EMAIL` must be set to an email address that is already registered on `almashines.com/dtc`. The default value may need to be updated.

3. **Role-selection step** — The role picker UI varies by community configuration. TC-034 (full happy path) selects the first available role; adjust `signup_page.select_first_role()` if the community requires a specific role.

4. **Rate limiting** — Rapid test runs may hit server-side rate limits (if implemented). Add `SLOW_MO = 500` in `config.py` if you see intermittent failures.

5. **JS console error test (TC-042)** — Browser extensions installed on the test machine may inject JS errors. The test filters out extension-related errors, but run in a clean Chromium profile for reliable results.

---

## Report

After running tests, open `reports/report.html` in any browser to see the full HTML test report with pass/fail status, duration, and failure screenshots.
