# Initial Project Analysis

## Scope and evidence

This report records the project state before implementation changes. The
framework source, tests, configuration, CI workflow, README, test documentation,
and license were inspected. The local `.env` was intentionally not read; it is
private configuration and is excluded from version control.

Baseline checks performed:

- `python -m pytest --collect-only -q`: 9 tests collected successfully.
- `python -m compileall -q src tests conftest.py`: passed.
- API requests and browser-driven UI tests have not yet been executed.

## Existing architecture

The project is a small Python test framework organized around:

- `conftest.py`: dotenv loading, shared API/UI URL fixtures, test credentials,
  Chrome WebDriver setup/teardown, failure screenshots, and API-client fixture.
- `src/api/products_client.py`: a thin Requests-based client for listing
  products, filtering products by category, and listing categories.
- `src/ui/pages/`: Page Object Model classes for the home page, login page,
  account page, product page, and cart page. `BasePage` currently only provides
  a WebDriver wait and a Cloudflare title wait.
- `tests/api/`: four product-list and category-filter tests.
- `tests/ui/`: login success/failure, logout, adding a product to the cart, and
  changing cart quantity tests.
- `pytest.ini`, `requirements.txt`, and `.github/workflows/ci.yml`: test and
  dependency configuration plus a GitHub Actions workflow.
- `docs/requirements.md` and `docs/test_cases.md`: functional scope and test
  case documentation.

There are 19 Python source/test files in the project. Four existing PNG files
are present under `screenshots/`; their presence alone does not establish which
test run produced them.

## Technologies currently used

- Python (the README describes Python 3.11 and a Python 3.9+ prerequisite)
- pytest
- Selenium WebDriver with Chrome and webdriver-manager
- Requests
- python-dotenv
- Allure pytest integration
- GitHub Actions; the workflow also installs Java and the Allure CLI

The dependency file pins both direct and transitive packages.

## Implemented behavior

### API

- GET the products collection.
- Filter the products collection by category.
- GET the categories collection.
- Assert HTTP 200 for the existing cases and validate the products `data` list
  and category membership.
- Check that a nonexistent category returns an empty list.

The current tests do not exercise product-by-ID, category-by-ID, search, write
operations, response schemas, or explicit request timeouts.

### UI

- Log in with configured credentials and check the account URL.
- Reject a wrong password and check an error message.
- Log out and check the login URL.
- Add the first displayed product to the cart and check the cart badge.
- Change a cart item's quantity and check that the displayed total changes.

The current cart assertion checks only that the total changes, not that it is
the expected amount. UI tests depend on an external demo site and credentials.

## Findings and weaknesses

### Selenium and pytest

- `BasePage` does not yet centralize element lookup, visibility/clickability
  waits, click, or typing operations; individual pages repeat Selenium logic.
- The browser is always Chrome. Headless behavior is inferred from whether the
  `CI` variable is set, rather than a documented browser setting.
- The login page waits for the email field but immediately looks up the
  password and submit elements without explicit waits.
- The browser setup includes Chrome-driver downloads and Chrome DevTools
  settings; these increase environmental assumptions and should be made
  configurable only where needed.
- The screenshot hook captures only call-phase failures, uses a fixed filename
  per test, and does not attach screenshots or logs to Allure.
- There is no centralized logging, marker configuration, or documented
  smoke/regression selection.
- Several imports are unused, including exception and regex utilities.

### API client and tests

- The API client uses module-level `requests.get` calls without an explicit
  timeout or reusable session.
- Base URL and request behavior are not configurable through a dedicated
  settings layer.
- Existing tests assume response fields are present and do not consistently
  validate JSON content types or response structure.
- Client methods currently reflect only endpoints already in use; additional
  endpoints should not be assumed without confirming the public API contract.

### Configuration and secrets

- `.env.example` contains credential-looking demo values instead of placeholders.
- Runtime configuration is split between hard-coded API URL and ad hoc
  environment-variable reads.
- The local `.env` is ignored by `.gitignore`; it was not inspected or changed.

### CI and documentation

- The GitHub Actions UI-test step has `continue-on-error: true`, so UI failures
  do not fail the workflow.
- The workflow combines API and UI result generation, publishes Pages on every
  run when the job reaches that step, and does not offer a distinct smoke or
  regression command.
- The README still identifies the previous author and links to the previous
  author's repository and report. It also describes tests as locally reliable
  and cites a CI limitation; those are not independent test results from this
  analysis.
- The functional requirements document lists search, detailed product
  information, checkout, and other behavior not currently covered by tests.
  The test-case document lists fewer cases than the implementation actually
  contains and makes stronger expected-result claims than some assertions
  verify.
- The MIT license contains the original copyright notice. Preserve it when
  updating personal branding, as required by the license.

## Recommended improvements

1. Centralize URL, timeout, browser, headless, logging, and artifact-path
   settings while preserving current defaults.
2. Expand `BasePage` with explicit-wait-backed element interactions and update
   existing page objects to use those helpers.
3. Make WebDriver teardown reliable and capture unique failure screenshots,
   with Allure attachments when Allure is installed.
4. Give the API client a reusable session, explicit timeouts, supported
   collection/detail/search methods only after confirming the live API contract,
   and focused response validation tests.
5. Add pytest markers and reliable suite-selection commands without asserting
   unsupported demo-site functionality.
6. Correct the example environment file, ignore generated artifacts, and
   update CI so failed tests are visible and blocking, with Allure and screenshot
   artifacts uploaded even on failure.
7. Rewrite README and test documentation with Harshad's supplied profile links,
   truthful feature coverage, reproducible commands, and no fabricated results.
8. Run local syntax/configuration tests, API tests where network access permits,
   and UI tests only where Chrome, the external site, and credentials permit;
   report any external blocker explicitly.
