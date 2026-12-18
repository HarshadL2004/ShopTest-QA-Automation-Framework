# Automated Test Cases

The cases below describe implemented tests, not claims that all external tests
have passed. Refer to the latest test run for execution results.

| ID | Area | Scenario | Expected result |
|---|---|---|---|
| API-01 | API | GET product collection | HTTP 200; JSON `data` is a list |
| API-02 | API | Inspect product collection content type | JSON content type is returned |
| API-03 | API | GET a product using an ID from the collection | HTTP 200; ID, name, and price are present |
| API-04 | API | GET an unknown product ID | HTTP 404 with an error message |
| API-05 | API | Filter products by an existing category | Every returned product has that category ID |
| API-06 | API | Filter products by a nonexistent category | HTTP 200 with an empty list |
| API-07 | API | Search using a term from a product name | A result contains the search term |
| API-08 | API | GET categories | Non-empty list with IDs and names |
| API-09 | API client | Send a GET with query values and timeout | Session receives the expected URL, parameters, and timeout |
| API-10 | API client | API request times out | `requests.Timeout` is re-raised |
| API-11 | API client | Configure a nonpositive timeout | Client rejects the invalid timeout |
| UI-01 | UI | Sign in with configured valid credentials | Redirects to the account page |
| UI-02 | UI | Sign in with unknown credentials | Displays the authentication error and remains on login |
| UI-03 | UI | Sign out from an authenticated session | Redirects to the login page |
| UI-04 | UI | Add the first displayed product to cart | Cart counter displays one item |
| UI-05 | UI | Update the cart quantity | Quantity updates and the displayed total changes |

UI-02 uses a deliberately nonexistent account so it cannot lock the configured
demo account. API client timeout behavior is parameterized across two positive
timeout values. Authenticated scenarios require `TEST_USER_EMAIL` and
`TEST_USER_PASSWORD`.
