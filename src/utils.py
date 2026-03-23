"""module with utility functions"""

import logging
import pandas as pd
import pathlib
import requests


def get_logger(logger_name):
    logger = logging.getLogger(logger_name)
    logger.setLevel(logging.DEBUG)
    log_file_path = pathlib.Path(__file__).parent.parent / "logs" / f"{logger_name}.log"
    file_handler = logging.FileHandler(log_file_path, mode="w", encoding="utf-8")
    file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)
    return logger


module_logger = get_logger(__name__)


def load_transactions_xlsx(file_path_str: str) -> tuple[bool, pd.DataFrame]:
    module_logger.debug(f"Function load_transactions_xlsx called with file_path_str: '{file_path_str}'.")
    file_path = pathlib.Path(file_path_str)
    if not file_path.is_file() or file_path.stat().st_size == 0:
        module_logger.info("Specified file was not found or is empty. Returning empty DataFrame.")
        return False, pd.DataFrame()
    try:
        module_logger.debug(f"Reading file: {file_path_str}")
        transactions_df = pd.read_excel(file_path)
        module_logger.info(f"Data read from {file_path_str} is successful. Returning DataFrame with transactions data.")
        return True, transactions_df
    except Exception as e:
        module_logger.error(f"Function load_transactions_xlsx failed due to exception: {e}. Returning empty DataFrame")
        return False, pd.DataFrame()


def get_currency_rates(currency_codes: list[str]) -> dict[str, float]:
    module_logger.debug(f"Function get_currency_rates called  with currency_codes: '{currency_codes}'")
    BASE_URL = "https://www.cbr-xml-daily.ru/daily_json.js"
    currency_rates = {}
    try:
        module_logger.info(f"Making request to {BASE_URL} for currency rates.")
        response = requests.get(BASE_URL)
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
