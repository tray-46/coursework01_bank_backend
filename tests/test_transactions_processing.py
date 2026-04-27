"""test_file_management.py with tests for file_management.py module functions"""

from datetime import datetime

import numpy as np
import pandas as pd

from src.utils.transactions_processing import (
    filter_transactions_by_date,
    get_cards_stats,
    get_expenses_overview,
    get_income_overview,
    get_top_expenses,
    prepare_transactions_data,
)


def test_filter_transactions_by_date_base(sample_dataframe: pd.DataFrame) -> None:
    dt = datetime(2026, 3, 25)
    expected = pd.DataFrame(
        {
            "Дата операции": [
                "01.01.2026 0:0:0",
                "01.03.2026 0:0:0",
            ],
            "Дата платежа": [
                "01.01.2026",
                "01.03.2026",
            ],
            "Номер карты": [
                "*1111",
                "*1112",
            ],
            "Статус": [
                "OK",
                "OK",
            ],
            "Сумма операции": [
                -100,
                100,
            ],
            "Валюта операции": [
                "RUB",
                "RUB",
            ],
            "Сумма платежа": [
                -100,
                100,
            ],
            "Валюта платежа": [
                "RUB",
                "RUB",
            ],
            "Кэшбэк": [
                1,
                0,
            ],
            "Категория": [
                "Супермаркеты",
                "Переводы",
            ],
            "MCC": [
                5411,
                np.nan,
            ],
            "Описание": [
                "Магнит",
                "Пополнение через Газпромбанк",
            ],
            "Бонусы (включая кэшбэк)": [
                1.00,
                0.00,
            ],
            "Округление на «Инвесткопилку»": [
                0.00,
                0.00,
            ],
            "Сумма операции с округлением": [
                100,
                100,
            ],
            "datetime": [datetime(2026, 1, 1), datetime(2026, 3, 1)],
        }
    )
    result = filter_transactions_by_date(sample_dataframe, dt, "Y")
    assert isinstance(result, pd.DataFrame)
    pd.testing.assert_frame_equal(result, expected)


def test_filter_transactions_by_date_w(sample_dataframe: pd.DataFrame) -> None:
    dt = datetime(2026, 3, 25)
    expected = pd.DataFrame(
        {
            "Дата операции": [],
            "Дата платежа": [],
            "Номер карты": [],
            "Статус": [],
            "Сумма операции": [],
            "Валюта операции": [],
            "Сумма платежа": [],
            "Валюта платежа": [],
            "Кэшбэк": [],
            "Категория": [],
            "MCC": [],
            "Описание": [],
            "Бонусы (включая кэшбэк)": [],
            "Округление на «Инвесткопилку»": [],
            "Сумма операции с округлением": [],
            "datetime": [],
        }
    )
    result = filter_transactions_by_date(sample_dataframe, dt, "W")
    assert isinstance(result, pd.DataFrame)
    pd.testing.assert_frame_equal(result, expected, check_dtype=False)


def test_filter_transactions_by_date_m(sample_dataframe: pd.DataFrame) -> None:
    dt = datetime(2026, 3, 25)
    expected = pd.DataFrame(
        {
            "Дата операции": [
                "01.03.2026 0:0:0",
            ],
            "Дата платежа": [
                "01.03.2026",
            ],
            "Номер карты": [
                "*1112",
            ],
            "Статус": [
                "OK",
            ],
            "Сумма операции": [
                100,
            ],
            "Валюта операции": [
                "RUB",
            ],
            "Сумма платежа": [
                100,
            ],
            "Валюта платежа": [
                "RUB",
            ],
            "Кэшбэк": [
                0,
            ],
            "Категория": [
                "Переводы",
            ],
            "MCC": [
                np.nan,
            ],
            "Описание": [
                "Пополнение через Газпромбанк",
            ],
            "Бонусы (включая кэшбэк)": [
                0.00,
            ],
            "Округление на «Инвесткопилку»": [
                0.00,
            ],
            "Сумма операции с округлением": [
                100,
            ],
            "datetime": [datetime(2026, 3, 1)],
        }
    )
    result = filter_transactions_by_date(sample_dataframe, dt, "M")
    assert isinstance(result, pd.DataFrame)
    pd.testing.assert_frame_equal(result, expected)


def test_filter_transactions_by_date_3m(sample_dataframe: pd.DataFrame) -> None:
    dt = datetime(2026, 3, 25)
    expected = pd.DataFrame(
        {
            "Дата операции": [
                "01.01.2026 0:0:0",
                "01.03.2026 0:0:0",
            ],
            "Дата платежа": [
                "01.01.2026",
                "01.03.2026",
            ],
            "Номер карты": [
                "*1111",
                "*1112",
            ],
            "Статус": [
                "OK",
                "OK",
            ],
            "Сумма операции": [
                -100,
                100,
            ],
            "Валюта операции": [
                "RUB",
                "RUB",
            ],
            "Сумма платежа": [
                -100,
                100,
            ],
            "Валюта платежа": [
                "RUB",
                "RUB",
            ],
            "Кэшбэк": [
                1,
                0,
            ],
            "Категория": [
                "Супермаркеты",
                "Переводы",
            ],
            "MCC": [
                5411,
                np.nan,
            ],
            "Описание": [
                "Магнит",
                "Пополнение через Газпромбанк",
            ],
            "Бонусы (включая кэшбэк)": [
                1.00,
                0.00,
            ],
            "Округление на «Инвесткопилку»": [
                0.00,
                0.00,
            ],
            "Сумма операции с округлением": [
                100,
                100,
            ],
            "datetime": [datetime(2026, 1, 1), datetime(2026, 3, 1)],
        }
    )
    result = filter_transactions_by_date(sample_dataframe, dt, "M3")
    assert isinstance(result, pd.DataFrame)
    pd.testing.assert_frame_equal(result, expected)


def test_filter_transactions_by_date_all(sample_dataframe: pd.DataFrame) -> None:
    dt = datetime(2026, 3, 25)
    expected = pd.DataFrame(
        {
            "Дата операции": [
                "01.01.2026 0:0:0",
                "01.03.2026 0:0:0",
            ],
            "Дата платежа": [
                "01.01.2026",
                "01.03.2026",
            ],
            "Номер карты": [
                "*1111",
                "*1112",
            ],
            "Статус": [
                "OK",
                "OK",
            ],
            "Сумма операции": [
                -100,
                100,
            ],
            "Валюта операции": [
                "RUB",
                "RUB",
            ],
            "Сумма платежа": [
                -100,
                100,
            ],
            "Валюта платежа": [
                "RUB",
                "RUB",
            ],
            "Кэшбэк": [
                1,
                0,
            ],
            "Категория": [
                "Супермаркеты",
                "Переводы",
            ],
            "MCC": [
                5411,
                np.nan,
            ],
            "Описание": [
                "Магнит",
                "Пополнение через Газпромбанк",
            ],
            "Бонусы (включая кэшбэк)": [
                1.00,
                0.00,
            ],
            "Округление на «Инвесткопилку»": [
                0.00,
                0.00,
            ],
            "Сумма операции с округлением": [
                100,
                100,
            ],
            "datetime": [datetime(2026, 1, 1), datetime(2026, 3, 1)],
        }
    )
    result = filter_transactions_by_date(sample_dataframe, dt, "ALL")
    assert isinstance(result, pd.DataFrame)
    pd.testing.assert_frame_equal(result, expected)


def test_filter_transactions_by_date_wrong_key(sample_dataframe: pd.DataFrame) -> None:
    dt = datetime(2026, 3, 25)
    expected = pd.DataFrame(
        {
            "Дата операции": [
                "01.03.2026 0:0:0",
            ],
            "Дата платежа": [
                "01.03.2026",
            ],
            "Номер карты": [
                "*1112",
            ],
            "Статус": [
                "OK",
            ],
            "Сумма операции": [
                100,
            ],
            "Валюта операции": [
                "RUB",
            ],
            "Сумма платежа": [
                100,
            ],
            "Валюта платежа": [
                "RUB",
            ],
            "Кэшбэк": [
                0,
            ],
            "Категория": [
                "Переводы",
            ],
            "MCC": [
                np.nan,
            ],
            "Описание": [
                "Пополнение через Газпромбанк",
            ],
            "Бонусы (включая кэшбэк)": [
                0.00,
            ],
            "Округление на «Инвесткопилку»": [
                0.00,
            ],
            "Сумма операции с округлением": [
                100,
            ],
            "datetime": [datetime(2026, 3, 1)],
        }
    )
    result = filter_transactions_by_date(sample_dataframe, dt, "F")
    assert isinstance(result, pd.DataFrame)
    pd.testing.assert_frame_equal(result, expected)


def test_get_cards_stats() -> None:
    df = pd.DataFrame(
        {
            "Дата операции": [
                "01.01.2026 0:0:0",
                "01.03.2026 0:0:0",
            ],
            "Дата платежа": [
                "01.01.2026",
                "01.03.2026",
            ],
            "Номер карты": [
                "*1111",
                "*1112",
            ],
            "Статус": [
                "OK",
                "OK",
            ],
            "Сумма операции": [
                -100,
                -100,
            ],
            "Валюта операции": [
                "RUB",
                "RUB",
            ],
            "Сумма платежа": [
                -100,
                -100,
            ],
            "Валюта платежа": [
                "RUB",
                "RUB",
            ],
            "Кэшбэк": [
                1,
                1,
            ],
            "Категория": [
                "Супермаркеты",
                "Фастфуд",
            ],
            "MCC": [
                5411,
                np.nan,
            ],
            "Описание": [
                "Магнит",
                "ЛюдиЛюбят",
            ],
            "Бонусы (включая кэшбэк)": [
                1.00,
                1.00,
            ],
            "Округление на «Инвесткопилку»": [
                0.00,
                0.00,
            ],
            "Сумма операции с округлением": [
                100,
                100,
            ],
            "datetime": [datetime(2026, 1, 1), datetime(2026, 3, 1)],
        }
    )
    assert get_cards_stats(df) == [
        {"last_digits": "1111", "total_spent": 100.0, "cashback": 1.0},
        {"last_digits": "1112", "total_spent": 100.0, "cashback": 1.0},
    ]


def test_get_top_expenses() -> None:
    df = pd.DataFrame(
        {
            "Дата операции": [
                "01.01.2026 0:0:0",
                "01.03.2026 0:0:0",
            ],
            "Дата платежа": [
                "01.01.2026",
                "01.03.2026",
            ],
            "Номер карты": [
                "*1111",
                "*1112",
            ],
            "Статус": [
                "OK",
                "OK",
            ],
            "Сумма операции": [
                -100,
                -100,
            ],
            "Валюта операции": [
                "RUB",
                "RUB",
            ],
            "Сумма платежа": [
                -100,
                -100,
            ],
            "Валюта платежа": [
                "RUB",
                "RUB",
            ],
            "Кэшбэк": [
                1,
                1,
            ],
            "Категория": [
                "Супермаркеты",
                "Фастфуд",
            ],
            "MCC": [
                5411,
                np.nan,
            ],
            "Описание": [
                "Магнит",
                "ЛюдиЛюбят",
            ],
            "Бонусы (включая кэшбэк)": [
                1.00,
                1.00,
            ],
            "Округление на «Инвесткопилку»": [
                0.00,
                0.00,
            ],
            "Сумма операции с округлением": [
                100,
                100,
            ],
            "datetime": [datetime(2026, 1, 1), datetime(2026, 3, 1)],
        }
    )
    assert get_top_expenses(df) == [
        {"date": "01.01.2026", "amount": 100, "category": "Супермаркеты", "description": "Магнит"},
        {"date": "01.03.2026", "amount": 100, "category": "Фастфуд", "description": "ЛюдиЛюбят"},
    ]


def test_get_expenses_overview_base(sample_dataframe: pd.DataFrame) -> None:
    expected = {
        "total_amount": 200,
        "main": [{"category": "Супермаркеты", "amount": 100}, {"category": "Фастфуд", "amount": 100}],
        "transfers_and_cash": [],
    }
    assert get_expenses_overview(sample_dataframe) == expected
    expected = {
        "total_amount": 200,
        "main": [{"category": "Супермаркеты", "amount": 100}, {"category": "Остальное", "amount": 100}],
        "transfers_and_cash": [],
    }
    assert get_expenses_overview(sample_dataframe, -1) == expected
    expected = {
        "total_amount": 300,
        "main": [
            {"category": "Переводы", "amount": 100},
            {"category": "Супермаркеты", "amount": 100},
            {"category": "Фастфуд", "amount": 100},
        ],
        "transfers_and_cash": [{"amount": 100, "category": "Переводы"}],
    }
    new_row = pd.DataFrame(
        [{"Дата операции": "01.03.2026 0:0:0", "Статус": "OK", "Сумма операции": -100, "Категория": "Переводы"}]
    )
    df = pd.concat([sample_dataframe, new_row], ignore_index=True)
    assert get_expenses_overview(df) == expected


def test_get_income_overview(sample_dataframe: pd.DataFrame) -> None:
    expected = {"total_amount": 100, "main": [{"amount": 100, "category": "Переводы"}]}
    assert get_income_overview(sample_dataframe) == expected


def test_prepare_transactions_data(sample_dataframe: pd.DataFrame) -> None:
    assert prepare_transactions_data(sample_dataframe) == [{"Дата операции": "2026-01-01", "Сумма операции": 100}]
