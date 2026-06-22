import time

BASE_URL = "https://www.almashines.com/dtc/account"

# An email that is already registered on the platform (used to test the "login instead" path)
EXISTING_EMAIL = "dipamshah@mailinator.com"

# Fresh Mailinator inbox generated per run (no signup yet)
_ts = int(time.time())
NEW_EMAIL = f"almashines_test_{_ts}@mailinator.com"
NEW_EMAIL_INBOX = f"almashines_test_{_ts}"

NEW_USER_FNAME = "Dipam"
NEW_USER_LNAME = "Shah"
NEW_USER_NAME = "Dipam Shah"        # full name (for display in tests)
NEW_PASSWORD = "TestPass@123"       # min 8 chars (site enforces this)
CONFIRM_PASSWORD = "TestPass@123"

# Mailinator public API (no token needed for public inboxes)
MAILINATOR_API = "https://www.mailinator.com/api/v2/domains/mailinator.com/inboxes/{inbox}"
OTP_WAIT_SECONDS = 30
OTP_POLL_INTERVAL = 5
OTP_MAX_RETRIES = 6

# Browser / Playwright
HEADLESS = True
SLOW_MO = 0          # ms between actions (increase for debugging)
TIMEOUT = 30_000     # ms

INVALID_EMAILS = [
    "notanemail",
    "missing@",
    "@nodomain.com",
    "spaces in@email.com",
    "",
]

WEAK_PASSWORDS = [
    "123",
    "password",
    "abcdefgh",
]
