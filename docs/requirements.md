# Automation Scope and Requirements

## Target

The suite exercises the public Practice Software Testing Toolshop website
(`https://practicesoftwaretesting.com`) and REST API
(`https://api.practicesoftwaretesting.com`). These external services can be
unavailable or change independently of this repository.

The API paths below were checked against the public service while preparing the
framework. A GET request to `/categories/{id}` returned HTTP 405; category
detail is therefore not included as a supported test scenario.

## Implemented API scope

- **API-01:** GET `/products` returns HTTP 200 with a JSON object containing a
  list in `data`.
- **API-02:** GET `/products/{id}` returns the selected product's ID, name, and
  price.
- **API-03:** GET `/products/{unknown-id}` returns HTTP 404 with an error
  message.
- **API-04:** GET `/products?by_category={category-id}` returns products
  belonging to the requested category.
- **API-05:** Filtering by a nonexistent category returns HTTP 200 and an empty
  `data` list.
- **API-06:** GET `/products/search?q={term}` returns a JSON product list with
  a result matching the term.
- **API-07:** GET `/categories` returns a non-empty list with category IDs and
  names.
- **API-08:** The shared API client applies a positive request timeout and
  propagates request timeout errors.

No product or category mutation endpoint is part of the current test scope.

## Implemented UI scope

- **UI-01:** A configured demo customer can sign in and reach the account page.
- **UI-02:** Unknown credentials are rejected with the expected error message.
- **UI-03:** A signed-in customer can log out and return to the login page.
- **UI-04:** Adding a displayed product updates the cart counter.
- **UI-05:** Updating a cart quantity updates the displayed quantity and
  changes the displayed total.

Authenticated UI checks require account credentials supplied through
environment variables. The invalid-credentials scenario uses a deliberately
nonexistent account so it does not risk locking the configured demo account.
The tests do not attempt to circumvent site bot-detection or access controls.

## Not currently covered

Registration, checkout, payment, quantity arithmetic, product-category detail,
API write operations, and any behavior not listed above are outside the
implemented test scope. Add such tests only after confirming the target
application behavior, required test data, and service contract.

## Test characteristics

- API and UI tests are grouped with pytest markers.
- Request-timeout behavior is parameterized across supported positive timeout
  values.
- API request timeout behavior is tested with a mocked session in addition to
  the public API tests.
- No fixed response-time threshold is asserted; the client enforces a
  configurable request timeout instead.
