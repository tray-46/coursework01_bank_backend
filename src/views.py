"""module with functions for generating data in JSON format for web pages"""

import json

import pandas as pd

from config import USER_SETTINGS
from src.utils.general import get_currency_overview, get_greeting_by_time, get_stock_overview, parse_datetime
from src.utils.logger import get_logger
from src.utils.transactions_processing import (filter_transactions_by_date, get_cards_stats, get_expenses_overview,
                                               get_income_overview, get_top_expenses)

module_logger = get_logger(__name__)


def response_to_main_page(transactions_data: pd.DataFrame, datetime_str: str) -> str:
    """
    function generating data for main page
    :param transactions_data: dataFrame with transactions data
    :param datetime_str: str with date and time of request, expected format: '%Y-%m-%d %H:%M:%S'
    """
    module_logger.debug(f"Function response_to_main_page called with datetime_str: '{datetime_str}'.")
    datetime_dt = parse_datetime(datetime_str)
    try:
        filtered_transactions = filter_transactions_by_date(transactions_data, datetime_dt)
        expenses = filtered_transactions.loc[(transactions_data["Сумма операции"] < 0)]

        result: dict[str, str | list] = dict()
        result["greeting"] = get_greeting_by_time(datetime_dt)
        result["cards"] = get_cards_stats(expenses)
        result["top_transactions"] = get_top_expenses(expenses)
        result["currency_rates"] = get_currency_overview(USER_SETTINGS.get("user_currencies", {}))
        result["stock_prices"] = get_stock_overview(USER_SETTINGS.get("user_stocks", {}))
    except Exception as e:
        module_logger.error(f"Function response_to_main_page failed due to error: {e}")
        return json.dumps({"error": type(e).__name__, "message": "failed to retrieve data"})
    module_logger.info("Function response_to_main_page completed successfully.")
    return json.dumps(result, ensure_ascii=False)


def response_to_events_page(transactions_data: pd.DataFrame, datetime_str: str, data_span: str = "M") -> str:
    """
    function generating data for events page
    :param transactions_data:
    :param datetime_str: str with date and time of request
    :param data_span: str with a key defining data span to display
    date_span possible values: "W" - week, "M" - month, "Y" - year, "ALL" - all
    """
    module_logger.debug(f"Function response_to_events_page called "
                        f"with datetime_str: '{datetime_str}' and data_span: '{data_span}'.")
    datetime_dt = parse_datetime(datetime_str)
    try:
        filtered_transactions = filter_transactions_by_date(transactions_data, datetime_dt, data_span)

        result: dict[str, dict | list] = dict()
        result["expenses"] = get_expenses_overview(filtered_transactions)
        result["income"] = get_income_overview(filtered_transactions)
        result["currency_rates"] = get_currency_overview(USER_SETTINGS.get("user_currencies", {}))
        result["stock_prices"] = get_stock_overview(USER_SETTINGS.get("user_stocks", {}))
    except Exception as e:
        module_logger.error(f"Function response_to_events_page failed due to error: {e}")
        return json.dumps({"error": type(e).__name__, "message": "failed to retrieve data"})
    module_logger.info("Function response_to_events_page completed successfully.")
    return json.dumps(result, ensure_ascii=False)
