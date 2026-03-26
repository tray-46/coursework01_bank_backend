"""test_external_api.py with tests for external_api.py module functions"""

from unittest.mock import Mock, patch

import pytest
import requests

from src.utils.external_api import get_currency_rates, get_stock_prices


def test_get_currency_rates_base() -> None:
    mocked_response = Mock()
    mocked_response.status_code = 200
    mocked_response.json.return_value = {
        "Valute": {
            "USD": {
                "Value": 80.50
            }
        }
    }
    with patch("requests.get", return_value=mocked_response):
        assert get_currency_rates(["USD"]) == {"USD": 80.50}


@patch("src.utils.external_api.requests.get")
def test_get_currency_rates_request_error(mocked_get: Mock) -> None:
    mocked_get.side_effect = requests.exceptions.ConnectionError("Mocked connection error")
    with pytest.raises(requests.exceptions.RequestException):
        get_currency_rates(["USD"])


def test_get_currency_rates_request_http_error() -> None:
    mocked_response = Mock()
    mocked_response.status_code = 404
    mocked_response.raise_for_status.side_effect = requests.exceptions.HTTPError("Mocked HTTP error")
    with patch("requests.get", return_value=mocked_response):
        with pytest.raises(requests.exceptions.HTTPError):
            get_currency_rates(["USD"])


def test_get_stock_prices_base() -> None:
    mocked_response = Mock()
    mocked_response.status_code = 200
    mocked_response.json.return_value = {
        "c": 175.5
    }
    with patch("requests.get", return_value=mocked_response):
        assert get_stock_prices(["NVDA"]) == {"NVDA": "175.5 USD"}


def test_get_stock_prices_no_ticker() -> None:
    mocked_response = Mock()
    mocked_response.status_code = 200
    mocked_response.json.return_value = {
        "c": 0
    }
    with patch("requests.get", return_value=mocked_response):
        assert get_stock_prices(["NOTEXISTING"]) == {}


@patch("src.utils.external_api.requests.get")
def test_get_stock_prices_request_error(mocked_get: Mock) -> None:
    mocked_get.side_effect = requests.exceptions.ConnectionError("Mocked connection error")
    with pytest.raises(requests.exceptions.RequestException):
        get_stock_prices(["NVDA"])


def test_get_stock_prices_request_http_error() -> None:
    mocked_response = Mock()
    mocked_response.status_code = 404
    mocked_response.raise_for_status.side_effect = requests.exceptions.HTTPError("Mocked HTTP error")
    with patch("requests.get", return_value=mocked_response):
        with pytest.raises(requests.exceptions.HTTPError):
            get_stock_prices(["NVDA"])
