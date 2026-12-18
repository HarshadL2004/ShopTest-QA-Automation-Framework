import pytest

pytestmark = [pytest.mark.api, pytest.mark.regression]


@pytest.fixture
def first_category_id(products_client):
    response = products_client.get_all()
    assert response.status_code == 200
    products = response.json()["data"]
    assert products, "The products API returned no products to identify a category."
    return products[0]["category"]["id"]


@pytest.mark.smoke
@pytest.mark.smoke
def test_get_products_returns_200(products_client):
    response = products_client.get_all()
    assert response.status_code == 200


def test_get_products_returns_json_with_data_key(products_client):
    response = products_client.get_all()
    assert response.headers["Content-Type"].startswith("application/json")
    body = response.json()
    assert "data" in body
    assert isinstance(body["data"], list)


def test_get_product_by_id_returns_product_details(products_client):
    products = products_client.get_all().json()["data"]
    product = products[0]

    response = products_client.get_by_id(product["id"])

    assert response.status_code == 200
    details = response.json()
    assert details["id"] == product["id"]
    assert details["name"]
    assert details["price"] >= 0


def test_get_product_with_unknown_id_returns_not_found(products_client):
    response = products_client.get_by_id("00000000000000000000000000")

    assert response.status_code == 404
    assert response.json()["message"]


def test_get_products_filtered_by_category_returns_only_matching_products(
    products_client, first_category_id
):
    response = products_client.get_by_category(first_category_id)

    assert response.status_code == 200
    products = response.json()["data"]
    assert len(products) > 0
    assert all(product["category"]["id"] == first_category_id for product in products)


def test_get_products_filtered_by_nonexistent_category_returns_empty_list(products_client):
    response = products_client.get_by_category("00000000000000000000000000")

    assert response.status_code == 200
    products = response.json()["data"]
    assert products == []


def test_search_products_matches_query(products_client):
    products = products_client.get_all().json()["data"]
    search_term = products[0]["name"].split()[0]

    response = products_client.search(search_term)

    assert response.status_code == 200
    body = response.json()
    assert isinstance(body["data"], list)
    assert any(
        search_term.casefold() in product["name"].casefold()
        for product in body["data"]
    )


def test_get_categories_returns_category_list(products_client):
    response = products_client.get_categories()

    assert response.status_code == 200
    categories = response.json()
    assert isinstance(categories, list)
    assert categories
    assert all(category["id"] and category["name"] for category in categories)