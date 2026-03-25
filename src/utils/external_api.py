"""module with function requesting data from APis"""

import os
import requests

from dotenv import load_dotenv

from config import CURRENCY_RATES_URL, STOCK_PRICES_URL

from src.utils.logger import get_logger

load_dotenv()
FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY")

module_logger = get_logger(__name__)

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


def get_stock_prices(ticker_list: list[str]) -> dict[str, str]:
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
