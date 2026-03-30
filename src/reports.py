"""module with functions for generating reports"""

import datetime
from typing import Optional

import numpy as np
import pandas as pd

from src.utils.decorators import save_dataframe_to_file
from src.utils.logger import get_logger
from src.utils.transactions_processing import filter_transactions_by_date

module_logger = get_logger(__name__)


@save_dataframe_to_file()
def spending_by_category(transactions: pd.DataFrame, category: str, date: Optional[str] = None) -> pd.DataFrame:
    """
    function for getting spending by targeted category for last three month from specified date
    :param transactions: DataFrame with transactions
    :param category: str with name of targeted category
    :param date: str with date in format "YYYY-MM-DD", if date is not specified apply current date
    :return: DataFrame with targeted transactions
    """
    module_logger.debug(f"Function spending_by_category called with category: {category} and date: {date}.")
    if date is None:
        date_dt = datetime.datetime.now()
    else:
        date_dt = datetime.datetime.strptime(date, "%Y-%m-%d")
        date_dt = date_dt.replace(hour=23, minute=59, second=59)
    filtered_transactions = filter_transactions_by_date(transactions, date_dt, "M3")
    expenses = filtered_transactions[(filtered_transactions["Сумма операции"] < 0)]
    category_expenses = expenses[expenses["Категория"] == category].reset_index(drop=True)
    module_logger.debug("Function spending_by_category completed successfully.")
    return category_expenses


@save_dataframe_to_file()
def spending_by_weekday(transactions: pd.DataFrame, date: Optional[str] = None) -> pd.DataFrame:
    """
    function for getting mean spending by weekday
    :param transactions: DataFrame with transactions
    :param date: str with date in format "YYYY-MM-DD", if date is not specified apply current date
    :return: DataFrame
    """
    module_logger.debug(f"Function spending_by_weekday and date: {date}.")
    if date is None:
        date_dt = datetime.datetime.now()
    else:
        date_dt = datetime.datetime.strptime(date, "%Y-%m-%d")
        date_dt = date_dt.replace(hour=23, minute=59, second=59)
    filtered_transactions = filter_transactions_by_date(transactions, date_dt, "M3")
    expenses = filtered_transactions[(filtered_transactions["Сумма операции"] < 0)]
    expenses["day_of_week"] = expenses["datetime"].dt.day_name()
    days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    result = (
        expenses.groupby("day_of_week")["Сумма операции"].mean().apply(abs).round(2).to_frame().reindex(days_of_week)
    )
    module_logger.debug("Function spending_by_weekday completed successfully.")
    return result


@save_dataframe_to_file("result.json")
def spending_by_workday(transactions: pd.DataFrame, date: Optional[str] = None) -> pd.DataFrame:
    """
    function for getting mean spending by workdays and weekends
    :param transactions: DataFrame with transactions
    :param date:  str with date in format "YYYY-MM-DD", if date is not specified apply current date
    :return: DataFrame
    """
    module_logger.debug(f"Function spending_by_workday called with date: {date}.")
    if date is None:
        date_dt = datetime.datetime.now()
    else:
        date_dt = datetime.datetime.strptime(date, "%Y-%m-%d")
        date_dt = date_dt.replace(hour=23, minute=59, second=59)
    filtered_transactions = filter_transactions_by_date(transactions, date_dt, "M3")
    expenses = filtered_transactions[(filtered_transactions["Сумма операции"] < 0)]
    expenses["day_type"] = np.where(expenses["datetime"].dt.day_of_week < 5, "Workday", "Weekend")
    result = expenses.groupby("day_type")["Сумма операции"].mean().apply(abs).round(2).to_frame()
    module_logger.debug("Function spending_by_workday completed successfully.")
    return result
