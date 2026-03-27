"""test_services.py with tests for services.py module functions"""

import pandas as pd

from src.services import (
    get_cashback_analytics,
    investment_bank,
    search_category_description,
    search_phone_numbers,
    search_transfers_individuals,
)
from src.utils.transactions_processing import prepare_transactions_data


def test_get_cashback_analytics(sample_dataframe: pd.DataFrame) -> None:
    assert get_cashback_analytics(sample_dataframe, 2026, 1) == '{"Супермаркеты": 5}'


def test_investment_bank(sample_dataframe: pd.DataFrame) -> None:
    prepared_data = prepare_transactions_data(sample_dataframe)
    assert investment_bank("2026-01", prepared_data, 50) == 0


def test_search_category_description(sample_dataframe: pd.DataFrame) -> None:
    assert search_category_description(sample_dataframe, "газ") == (
        '[{"Дата операции": "01.03.2026 0:0:0", '
        '"Дата платежа": "01.03.2026", '
        '"Номер карты": "*1112", '
        '"Статус": "OK", "Сумма операции": 100, '
        '"Валюта операции": "RUB", '
        '"Сумма платежа": 100, "Валюта платежа": "RUB", '
        '"Кэшбэк": 0, "Категория": "Переводы", '
        '"MCC": NaN, '
        '"Описание": "Пополнение через Газпромбанк", '
        '"Бонусы (включая кэшбэк)": 0.0, '
        '"Округление на «Инвесткопилку»": 0.0, '
        '"Сумма операции с округлением": 100}]'
    )


def test_search_phone_numbers(sample_dataframe: pd.DataFrame) -> None:
    new_row = pd.DataFrame(
        [
            {
                "Дата операции": "01.03.2026 0:0:0",
                "Статус": "OK",
                "Сумма операции": -100,
                "Категория": "Мобильная связь",
                "Описание": "Yota +7 987 654-32-10",
            }
        ]
    )
    df = pd.concat([sample_dataframe, new_row], ignore_index=True)
    assert search_phone_numbers((df)) == (
        '[{"Дата операции": "01.03.2026 0:0:0", "Дата платежа": NaN, "Номер карты": NaN, "Статус": "OK", '
        '"Сумма операции": -100, "Валюта операции": NaN, "Сумма платежа": NaN, "Валюта платежа": NaN, '
        '"Кэшбэк": NaN, "Категория": "Мобильная связь", "MCC": NaN, "Описание": "Yota +7 987 654-32-10", '
        '"Бонусы (включая кэшбэк)": NaN, "Округление на «Инвесткопилку»": NaN, '
        '"Сумма операции с округлением": NaN}]'
    )


def test_search_transfers_individuals(sample_dataframe: pd.DataFrame) -> None:
    new_row = pd.DataFrame(
        [
            {
                "Дата операции": "01.03.2026 0:0:0",
                "Статус": "OK",
                "Сумма операции": -100,
                "Категория": "Переводы",
                "Описание": "Иванов И.",
            }
        ]
    )
    df = pd.concat([sample_dataframe, new_row], ignore_index=True)
    assert search_transfers_individuals(df) == (
        '[{"Дата операции": "01.03.2026 0:0:0", "Дата платежа": NaN, "Номер карты": NaN, "Статус": "OK", '
        '"Сумма операции": -100, "Валюта операции": NaN, "Сумма платежа": NaN, "Валюта платежа": NaN, '
        '"Кэшбэк": NaN, "Категория": "Переводы", "MCC": NaN, "Описание": "Иванов И.", '
        '"Бонусы (включая кэшбэк)": NaN, "Округление на «Инвесткопилку»": NaN, '
        '"Сумма операции с округлением": NaN}]'
    )
