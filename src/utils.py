"""module with utility functions"""

import logging
import os
import pandas as pd
import pathlib
import requests

from dotenv import load_dotenv

from config import ROOT_DIR, CURRENCY_RATES_URL, STOCK_PRICES_URL


load_dotenv()
FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY")


def get_logger(logger_name: str) -> logging.Logger:
    """
    function for creating and setting up logger
    :param logger_name: str with name of logger
    :return: logging.Logger object
    """
    logger = logging.getLogger(logger_name)
    logger.setLevel(logging.DEBUG)
    log_file_path = ROOT_DIR / "logs" / f"{logger_name}.log"
    file_handler = logging.FileHandler(log_file_path, mode="w", encoding="utf-8")
    file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)
    return logger


module_logger = get_logger(__name__)


def load_transactions_xlsx(file_path_str: str) -> pd.DataFrame:
    """
    function for loading transactions data from Excel file
    :param file_path_str: str with path to Excel file with transactions data
    :return: DataFrame with transactions data, if file not found, empty or some errors occurred returning empty DataFrame
    """
    module_logger.debug(f"Function load_transactions_xlsx called with file_path_str: '{file_path_str}'.")
    file_path = pathlib.Path(file_path_str)
    if not file_path.is_file() or file_path.stat().st_size == 0:
        module_logger.info("Specified file was not found or is empty. Returning empty DataFrame.")
        return pd.DataFrame()
    try:
        module_logger.debug(f"Reading file: {file_path_str}")
        transactions_df = pd.read_excel(file_path)
        module_logger.info(f"Data read from {file_path_str} is successful. Returning DataFrame with transactions data.")
        return transactions_df
    except Exception as e:
        module_logger.error(f"Function load_transactions_xlsx failed due to exception: {e}. Returning empty DataFrame")
        return pd.DataFrame()


def get_currency_rates(currency_codes: list[str]) -> dict[str, float]:
    """
    function for getting currency rates
    :param currency_codes: list of currency codes
    :return: dict with currency rates
    """
    module_logger.debug(f"Function get_currency_rates called  with currency_codes: '{currency_codes}'")
    currency_rates = {}
    url = CURRENCY_RATES_URL
    try:
        module_logger.info(f"Making request to {url} for currency rates.")
        response = requests.get(url)
        response.raise_for_status()
        module_logger.info(f"Request succeeded.")
        data = response.json()
        for currency_code in currency_codes:
            currency_rates[currency_code] = data["Valute"][currency_code]["Value"]
        module_logger.info(f"Returning required currency rates.")
        return currency_rates
    except requests.exceptions.HTTPError as e:
        module_logger.error(f"HTTP error occurred: {e}")
        raise e
    except Exception as e:
        module_logger.error(f"Function get_currency_rates failed due to exception: {e}")
        raise e


def get_stock_prices(ticker_list: list[str]) -> dict[str, float]:
    """
    function for getting stock prices
    :param ticker_list: list of ticker symbols
    :return: dict with stock prices
    """
    module_logger.debug(f"Function get_stock_prices called  with ticker_list: '{ticker_list}'")
    url = STOCK_PRICES_URL
    header = {
        "X-Finnhub-Token": FINNHUB_API_KEY
    }
    stock_prices = {}
    for ticker in ticker_list:
        params = {
            "symbol": ticker
        }
        try:
            module_logger.info(f"Making request to {STOCK_PRICES_URL} for {ticker}.")
            response = requests.get(url, headers=header, params=params)
            response.raise_for_status()
            module_logger.info(f"Request succeeded.")
            data = response.json()
            current_price = data["c"]
            if current_price == 0:
                module_logger.error(f"No data available for {ticker}.")
            else:
                stock_prices[ticker] = f"{current_price} USD"
        except requests.exceptions.HTTPError as e:
            module_logger.error(f"HTTP error occurred: {e}")
            raise e
        except Exception as e:
            module_logger.error(f"Function get_stock_prices failed due to exception: {e}")
            raise e
    return stock_prices
