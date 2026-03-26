"""module with file management functions"""

import pathlib

import pandas as pd

from src.utils.logger import get_logger

module_logger = get_logger(__name__)


def load_transactions_xlsx(file_path_str: str) -> pd.DataFrame:
    """
    function for loading transactions data from Excel file
    :param file_path_str: str with path to Excel file with transactions data
    :return: DataFrame with transactions data,
    if file not found, empty or some errors occurred returning empty DataFrame
    """
    module_logger.debug(f"Function load_transactions_xlsx called with file_path_str: '{file_path_str}'.")
    file_path = pathlib.Path(file_path_str)
    if not file_path.is_file() or file_path.stat().st_size == 0:
        module_logger.info("Specified file was not found or is empty. Returning empty DataFrame.")
        return pd.DataFrame()
    try:
        module_logger.debug(f"Reading file: {file_path_str}")
        transactions_df = pd.read_excel(file_path)
        module_logger.info(f"Data read from {file_path_str} is successful. "
                           f"Returning DataFrame with transactions data.")
        return transactions_df
    except Exception as e:
        module_logger.error(f"Function load_transactions_xlsx failed due to exception: {e}. "
                            f"Returning empty DataFrame")
        return pd.DataFrame()
