"""test_general.py with tests for general.py module functions"""

import datetime
from unittest.mock import MagicMock, Mock, patch

import pytest
import requests
import pandas as pd

import src.utils.general


def test_parse_datetime_base() -> None:
    assert src.utils.general.parse_datetime("2026-04-01 12:30:15") == datetime.datetime(2026, 4, 1, 12, 30, 15)
    assert src.utils.general.parse_datetime("01.04.2026", datetime_format="%d.%m.%Y") == datetime.datetime(2026, 4, 1)


def test_parse_datetime_format_error(monkeypatch: pytest.MonkeyPatch) -> None:
    frozen_time = datetime.datetime(2007, 7, 15)
    datetime_mock = MagicMock(wraps=datetime.datetime)
    datetime_mock.now.return_value = frozen_time
    monkeypatch.setattr(src.utils.general.datetime, "datetime", datetime_mock)
    assert src.utils.general.parse_datetime(1) == frozen_time  # type: ignore
    assert src.utils.general.parse_datetime("1") == frozen_time


@pytest.mark.parametrize(
    "dt, expected",
    [
        (datetime.datetime(2026, 4, 1, 0, 30), "Доброй ночи"),
        (datetime.datetime(2026, 4, 1, 5, 30), "Доброй ночи"),
        (datetime.datetime(2026, 4, 1, 6, 30), "Доброе утро"),
        (datetime.datetime(2026, 4, 1, 11, 30), "Доброе утро"),
        (datetime.datetime(2026, 4, 1, 12, 30), "Добрый день"),
        (datetime.datetime(2026, 4, 1, 17, 30), "Добрый день"),
        (datetime.datetime(2026, 4, 1, 18, 30), "Добрый вечер"),
        (datetime.datetime(2026, 4, 1, 23, 30), "Добрый вечер"),
    ],
)
def test_get_greeting_by_time(dt: datetime.datetime, expected: str) -> None:
    assert src.utils.general.get_greeting_by_time(dt) == expected


@patch("src.utils.general.get_currency_rates")
def test_get_currency_overview_base(mocked_get_currency_rates: Mock) -> None:
    mocked_get_currency_rates.return_value = {"USD": 80.50, "EUR": 91}
    assert src.utils.general.get_currency_overview(["USD", "EUR"]) == [
        {"currency": "USD", "rate": 80.50},
        {"currency": "EUR", "rate": 91},
    ]


@patch("src.utils.general.get_currency_rates")
def test_get_currency_overview_error(mocked_get_currency_rates: Mock) -> None:
    mocked_get_currency_rates.side_effect = requests.exceptions.HTTPError
    assert src.utils.general.get_currency_overview(["USD", "EUR"]) == []


@patch("src.utils.general.get_stock_prices")
def test_get_stock_overview_base(mocked_get_stock_prices: Mock) -> None:
    mocked_get_stock_prices.return_value = {"NVDA": "175.5 USD"}
    assert src.utils.general.get_stock_overview(["NVDA"]) == [{"stock": "NVDA", "price": "175.5 USD"}]


@patch("src.utils.general.get_stock_prices")
def test_get_stock_overview_error(mocked_get_stock_prices: Mock) -> None:
    mocked_get_stock_prices.side_effect = requests.exceptions.HTTPError
    assert src.utils.general.get_stock_overview(["NVDA"]) == []


def test_check_transactions_dataframe_true(sample_dataframe: pd.DataFrame) -> None:
    assert src.utils.general.check_transactions_dataframe(sample_dataframe)


def test_check_transactions_dataframe_false() -> None:
    df = pd.DataFrame()
    assert not src.utils.general.check_transactions_dataframe(df)
