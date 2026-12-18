# ShopTest QA Automation Framework

> A maintainable Python test suite for validating the Practice Software Testing
> Toolshop through its public REST API and browser-based customer journeys.

<h3 align="center">
  🐍 Python 3.11+
  &nbsp;•&nbsp;
  🧪 Pytest
  &nbsp;•&nbsp;
  🌐 Selenium + Chrome
  &nbsp;•&nbsp;
  ⚡ Requests
  &nbsp;•&nbsp;
  📊 Allure
</h3>
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" />
  <img src="https://img.shields.io/badge/Selenium-Automation-43B02A?style=for-the-badge&logo=selenium&logoColor=white" />
  <img src="https://img.shields.io/badge/Chrome-Browser-Automation?style=for-the-badge&logo=googlechrome&logoColor=white" />
  <img src="https://img.shields.io/badge/Requests-HTTP-2CA5E0?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Allure-Reports-FF6A00?style=for-the-badge" />
</p>

This repository is an automation framework, not the ShopTest website itself.
It exercises the public demo at [practicesoftwaretesting.com](https://practicesoftwaretesting.com)
and its API at [api.practicesoftwaretesting.com](https://api.practicesoftwaretesting.com).
Those external services can change or become unavailable independently of this project.

## What it covers

| Area | Verified scenarios |
|---|---|
| Products API | List, detail, name search, category filtering, unknown product, and empty category results |
| Categories API | List categories and validate returned identifiers and names |
| API client | Positive timeout configuration and propagation of request timeout errors |
| Store UI | Login success/rejection, logout, add a product to cart, and update cart quantity |

The UI suite uses Page Objects and explicit waits. API calls share a Requests-based
client with configurable timeouts and logging. Pytest failure hooks capture
screenshots and attach diagnostic artifacts to Allure results.

### Out of scope

Registration, checkout, payment, product/category mutations, and category detail
are not covered. The public service returned HTTP 405 for the category-detail
GET route when it was checked; unsupported behavior is not presented as tested.

## Architecture

```mermaid
flowchart LR
    Tests[pytest suites] --> API[Products API client]
    Tests --> Pages[UI Page Objects]
    API --> REST[Public REST API]
    Pages --> Driver[Selenium WebDriver]
    Driver --> Store[Demo storefront]
    Tests --> Hooks[pytest hooks]
    Hooks --> Artifacts[Logs, screenshots, Allure]
```

## Quick start

### Requirements

- Python 3.11 or newer
- Google Chrome for browser tests
- A demo account you are authorized to use for authenticated UI scenarios
- Allure CLI and Java 17+ only if you want to render reports locally

### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` with your own demo account credentials before running authenticated
tests. Keep `.env` private; it is excluded from version control. The checked-in
`.env.example` contains placeholders, not usable credentials.

## Configuration

Settings are read from environment variables or the local `.env` file.

| Variable | Default | Purpose |
|---|---|---|
| `BASE_URL` | `https://practicesoftwaretesting.com` | Storefront base URL |
| `API_BASE_URL` | `https://api.practicesoftwaretesting.com` | REST API base URL |
| `API_TIMEOUT` | `15` | Positive request timeout in seconds |
| `TEST_USER_EMAIL` | Unset | Demo account email for authenticated tests |
| `TEST_USER_PASSWORD` | Unset | Demo account password for authenticated tests |
| `BROWSER` | `chrome` | Supported browser (Chrome) |
| `HEADLESS` | `false` | Hide Chrome when `true`; show it when `false` |
| `LOG_LEVEL` | `INFO` | Python logging level |
| `LOG_DIR` | `logs` | Runtime log directory |
| `SCREENSHOT_DIR` | `screenshots` | Failure screenshot directory |

Boolean settings accept `true`/`false`, `yes`/`no`, `on`/`off`, or `1`/`0`.

## Run the tests

```powershell
# Full suite
python -m pytest

# Select by test area or purpose
python -m pytest -m api -v
python -m pytest -m ui -v
python -m pytest -m smoke
python -m pytest -m regression

# Run API checks in parallel (pytest-xdist)
python -m pytest -m api -n auto

# Run one module
python -m pytest tests\api\test_products.py -v
```

The API tests call a live public service. UI tests launch Chrome and also depend
on the demo site's availability. Login and logout require valid credentials;
without them, authenticated tests stop with a setup message. Avoid running
authenticated UI tests in parallel against a shared account. A site challenge,
account lock, or outage is reported as a test failure; the suite does not bypass
access controls.

## Reports and diagnostics

Pytest writes logs to the console and `logs/automation.log`. When a UI test
fails, the framework saves a uniquely named screenshot under `screenshots/` and
attaches it and the execution log to the corresponding Allure result.

To generate an Allure report locally, install the Allure CLI and Java, then run:

```powershell
python -m pytest --alluredir=allure-results
allure generate allure-results --clean -o allure-report
allure open allure-report
```

## Continuous integration

GitHub Actions runs on pushes and pull requests targeting `main`, and can also
be started manually. It installs Python dependencies and Chrome, runs the API
and UI suites, generates an Allure report, and uploads reports, logs, and
failure screenshots as workflow artifacts. Test failures remain visible and
fail the workflow. Add `TEST_USER_EMAIL` and `TEST_USER_PASSWORD` as repository
secrets to enable authenticated UI tests in CI.

## Project layout

```text
config/                 Environment-backed settings
src/api/                Shared API client and product endpoints
src/ui/pages/           Selenium Page Objects and browser interactions
src/utils/              Logging utilities
tests/api/              Public API and API-client tests
tests/ui/               Login, logout, and cart tests
docs/                   Scope, test cases, and project reports
.github/workflows/      GitHub Actions pipeline
conftest.py             Shared fixtures and failure-artifact hooks
pytest.ini              Test paths, markers, and pytest defaults
requirements.txt        Pinned Python dependencies
```

