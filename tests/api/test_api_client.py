from unittest.mock import Mock

import pytest
import requests

from src.api.base_api_client import BaseApiClient

pytestmark = [pytest.mark.api, pytest.mark.regression]


@pytest.mark.parametrize("timeout", [1.0, 2.5])
def test_get_passes_configured_timeout_and_query_parameters(timeout):
    session = Mock()
    client = BaseApiClient(
        "https://api.example.test",
        timeout=timeout,
        session=session,
    )

    client.get("/products/search", params={"q": "pliers"})

    session.get.assert_called_once_with(
        "https://api.example.test/products/search",
        params={"q": "pliers"},
        timeout=timeout,
    )


def test_get_reraises_request_timeout():
    session = Mock()
    session.get.side_effect = requests.Timeout("request timed out")
    client = BaseApiClient(
        "https://api.example.test",
        timeout=0.1,
        session=session,
    )

    with pytest.raises(requests.Timeout, match="request timed out"):
        client.get("/products")


def test_client_rejects_nonpositive_timeout():
    with pytest.raises(ValueError, match="greater than zero"):
        BaseApiClient("https://api.example.test", timeout=0)
