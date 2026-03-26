"""test_views.py with tests for views.py module functions"""

import json
from unittest.mock import Mock, patch

import pandas as pd

from src.views import response_to_events_page, response_to_main_page


@patch("src.views.get_stock_overview")
@patch("src.views.get_currency_overview")
@patch("src.views.get_top_expenses")
@patch("src.views.get_cards_stats")
@patch("src.views.get_greeting_by_time")
@patch("src.views.filter_transactions_by_date")
def test_response_to_main_page(mocked_filter_transactions: Mock, mocked_greeting: Mock, mocked_cards_stats: Mock,
                               mocked_top_expenses: Mock,
                               mocked_currency_overview: Mock, mocked_stock_overview: Mock,
                               sample_dataframe: pd.DataFrame) -> None:
    mocked_filter_transactions.return_value = sample_dataframe
    mocked_greeting.return_value = "Доброе утро"
    mocked_cards_stats.return_value = [{"last_digits": "1111", "total_spent": 100.0, "cashback": 1.0},
                                       {"last_digits": "1112", "total_spent": 100.0, "cashback": 1.0}]
    mocked_top_expenses.return_value = [
        {"date": "01.01.2026", "amount": 100, "category": "Супермаркеты", "description": "Магнит"},
        {"date": "01.03.2026", "amount": 100, "category": "Фастфуд", "description": "ЛюдиЛюбят"}]
    mocked_currency_overview.return_value = [{"currency": "USD", "rate": 80.50}, {"currency": "EUR", "rate": 91}]
    mocked_stock_overview.return_value = [{"stock": "NVDA", "price": "175.5 USD"}]
    expected = {"greeting": "Доброе утро", "cards": [{"last_digits": "1111", "total_spent": 100.0, "cashback": 1.0},
                                                     {"last_digits": "1112", "total_spent": 100.0, "cashback": 1.0}],
                "top_transactions": [
                    {"date": "01.01.2026", "amount": 100, "category": "Супермаркеты", "description": "Магнит"},
                    {"date": "01.03.2026", "amount": 100, "category": "Фастфуд", "description": "ЛюдиЛюбят"}],
                "currency_rates": [{"currency": "USD", "rate": 80.50}, {"currency": "EUR", "rate": 91}],
                "stock_prices": [{"stock": "NVDA", "price": "175.5 USD"}]}
    assert response_to_main_page(sample_dataframe, "2026-03-30 15:15:15") == json.dumps(expected, ensure_ascii=False)


@patch("src.views.filter_transactions_by_date")
def test_response_to_main_page_error(mocked_filter_transactions: Mock, sample_dataframe: pd.DataFrame) -> None:
    mocked_filter_transactions.side_effect = KeyError()
    assert response_to_main_page(sample_dataframe, "2026-03-30 15:15:15") == json.dumps(
        {"error": "KeyError", "message": "failed to retrieve data"}, ensure_ascii=False)


@patch("src.views.get_stock_overview")
@patch("src.views.get_currency_overview")
@patch("src.views.get_income_overview")
@patch("src.views.get_expenses_overview")
@patch("src.views.filter_transactions_by_date")
def test_response_to_events_page(mocked_filter_transactions: Mock, mocked_expenses_overview: Mock,
                                 mocked_income_overview: Mock,
                                 mocked_currency_overview: Mock, mocked_stock_overview: Mock,
                                 sample_dataframe: pd.DataFrame) -> None:
    mocked_filter_transactions.return_value = sample_dataframe
    mocked_expenses_overview.return_value = {'total_amount': 200,
                                             'main': [{'category': 'Супермаркеты', 'amount': 100},
                                                      {'category': 'Остальное', 'amount': 100}],
                                             'transfers_and_cash': []}
    mocked_income_overview.return_value = {'total_amount': 100, 'main': [{'amount': 100, 'category': 'Переводы'}]}
    mocked_currency_overview.return_value = [{"currency": "USD", "rate": 80.50}, {"currency": "EUR", "rate": 91}]
    mocked_stock_overview.return_value = [{"stock": "NVDA", "price": "175.5 USD"}]
    expected = {"expenses": {'total_amount': 200,
                             'main': [{'category': 'Супермаркеты', 'amount': 100},
                                      {'category': 'Остальное', 'amount': 100}],
                             'transfers_and_cash': []},
                "income": {'total_amount': 100, 'main': [{'amount': 100, 'category': 'Переводы'}]},
                "currency_rates": [{"currency": "USD", "rate": 80.50}, {"currency": "EUR", "rate": 91}],
                "stock_prices": [{"stock": "NVDA", "price": "175.5 USD"}]}
    assert response_to_events_page(sample_dataframe, "2026-03-30 15:15:15") == json.dumps(expected, ensure_ascii=False)


@patch("src.views.filter_transactions_by_date")
def test_response_to_events_page_error(mocked_filter_transactions: Mock, sample_dataframe: pd.DataFrame) -> None:
    mocked_filter_transactions.side_effect = KeyError()
    assert response_to_events_page(sample_dataframe, "2026-03-30 15:15:15") == json.dumps(
        {"error": "KeyError", "message": "failed to retrieve data"}, ensure_ascii=False)
