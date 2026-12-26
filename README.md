# Saucedemo E2E Tests

UI tests for [saucedemo.com](https://www.saucedemo.com), written in Python with Playwright and pytest.

The main test covers a full purchase: login, sort by price, add the two cheapest products, checkout and order confirmation. Other tests cover login errors, the inventory page, checkout validation and navigation.


## Setup

Requires Python 3.15 (the version used in CI).

```bash
git clone https://github.com/mariosnatsios/saucedemo-playwright-python.git
cd saucedemo-playwright-python
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
```

## Run the tests

```bash
pytest                        # all tests
pytest -m smoke               # critical tests only
pytest tests/test_login.py    # one file
pytest --headed               # with a visible browser
```

## Run with Docker

Only Docker is needed. Python and the browser are already in the image.

```bash
git clone https://github.com/mariosnatsios/saucedemo-playwright-python.git
cd saucedemo-playwright-python
cp .env.example .env
docker build -t saucedemo-tests .
docker run --rm --env-file .env saucedemo-tests
```

## Reports

- `reports/report.html`: HTML report of the last run
- `test-results/`: screenshot and trace of each failed test

To view a trace, open its `trace.zip` at [trace.playwright.dev](https://trace.playwright.dev).

## CI

GitHub Actions runs:

- the smoke tests on every pull request
- all tests on every push to `main`, every night, and on demand

It also records a video of each failed test. The reports are kept for 3 days in the `test_reports` artifact.

## Structure

```text
.github/workflows/    CI pipeline
pages/                page objects, one per page
pages/components/     parts shared or repeated across pages: header, product card, side menu
tests/                tests, grouped by feature
conftest.py           shared fixtures
config.py             reads the credentials from environment variables
utils.py              price parsing
pytest.ini            base URL, markers and report options
Dockerfile            runs the tests in a container
```

## Tech stack

- **Playwright** waits for elements automatically. With Selenium I had to write explicit waits for almost every action. It also has built-in traces, screenshots and video, which make CI failures easier to debug.
- **Python and pytest** keep the tests short and easy to read. Fixtures handle the setup, and `parametrize` runs the same test with different data.

## Trade-offs

- **New tool:** I had to learn Playwright instead of using Selenium, which I had used before.
- **Login with a cookie:** most tests skip the login form. This is faster, but less realistic than a real user login, so the login tests and the main purchase test still use the form.
- **One browser:** the tests run only in Chromium, which keeps the pipeline fast. Firefox and WebKit are not covered yet.

## Assumptions

- saucedemo.com is available, since the tests run against the live public site.
- The inventory has exactly 6 products, as stated in the assignment.