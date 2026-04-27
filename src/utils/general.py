"""module with utility functions"""

import datetime

import pandas as pd

from src.utils.external_api import get_currency_rates, get_stock_prices
from src.utils.logger import get_logger

module_logger = get_logger(__name__)


def parse_datetime(datetime_str: str, *, datetime_format: str = "%Y-%m-%d %H:%M:%S") -> datetime.datetime:
    """
    function for parsing datetime string with given format
    :param datetime_str: str with datetime
    :param datetime_format: str with format of datetime
    :return: datetime object, if parsing failed returning current datetime
    """
    module_logger.debug(
        f"Function parse_datetime called with datetime_str: '{datetime_str}' and datetime_format: '{datetime_format}'."
    )
    try:
        datetime_dt = datetime.datetime.strptime(datetime_str, datetime_format)
    except TypeError:
        module_logger.error("Invalid 'datetime_str' argument type, 'str' expected.")
        datetime_dt = datetime.datetime.now()
    except ValueError:
        module_logger.error(f"Invalid format in datetime_str: '{datetime_str}'. Expected format: '{datetime_format}'.")
        datetime_dt = datetime.datetime.now()
    module_logger.info("Function parse_datetime completed successfully.")
    return datetime_dt


def get_greeting_by_time(datetime_dt: datetime.datetime) -> str:
    """
    function for choosing greeting according to given day time
    :param datetime_dt: datetime object
    :return: str with greeting
    """
    module_logger.debug(f"Function get_greeting_by_time called with datetime_dt: '{datetime_dt}'.")
    greeting_str = "Здравствуйте"
    greetings_by_time = [
        ("Доброй ночи", 0, 5),
        ("Доброе утро", 6, 11),
        ("Добрый день", 12, 17),
        ("Добрый вечер", 18, 23),
    ]
    hour = datetime_dt.hour
    for greeting, start, end in greetings_by_time:
        if start <= hour <= end:
            greeting_str = greeting
            break
    module_logger.info(f"get_greeting_by_time returning '{greeting_str}'.")
    return greeting_str


def get_currency_overview(currency_codes: list[str]) -> list[dict]:
    """
    function to form currency overview
    :param currency_codes: list of currency codes
    :return: list of dicts with currency code and rate
    """
    module_logger.debug(f"Function get_currency_overview with currency_codes: {currency_codes}.")
    result = list()
    try:
        currency_rates = get_currency_rates(currency_codes)
        for key, value in currency_rates.items():
            result.append({"currency": key, "rate": value})
        module_logger.info("Function get_currency_overview completed successfully.")
        return result
    except Exception as e:
        module_logger.error(f"Error occurred: {e}.")
        return result


def get_stock_overview(ticker_list: list[str]) -> list[dict]:
    """
    function to form stocks overview
    :param ticker_list: list of stocks ticker on S&P500
    :return: list of dicts with stock ticker and price
    """
    module_logger.debug(f"Function get_stock_overview with ticker_list: {ticker_list}.")
    result = list()
    try:
        stock_prices = get_stock_prices(ticker_list)
        for key, value in stock_prices.items():
            result.append({"stock": key, "price": value})
        module_logger.info("Function get_stock_overview completed successfully.")
        return result
    except Exception as e:
        module_logger.error(f"Error occurred: {e}.")
        return result


def check_transactions_dataframe(transactions_data: pd.DataFrame) -> bool:
    """
    function for checking transactions dataframe for required columns
    :param transactions_data: DataFrame with transactions data
    :return: bool
    """
    required_columns = {
        "Дата операции",
        "Номер карты",
        "Статус",
        "Сумма операции",
        "Кэшбэк",
        "Категория",
        "Описание",
    }
    if required_columns.issubset(transactions_data.columns):
        return True
    else:
        return False
