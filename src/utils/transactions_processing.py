"""modul with functions for processing transactions data"""

import pandas as pd
from typing import Optional
from datetime import datetime, timedelta
from src.utils.logger import get_logger

module_logger = get_logger(__name__)


def filter_transactions_by_date(transactions_data: pd.DataFrame, date_end: datetime,
                        data_span: Optional[str] = "M") -> pd.DataFrame:
    """
    function to get transactions data filtered by given date range
    :param transactions_data: DataFrame with transactions data
    :param date_end: datetime object that indicates top border of date period
    :param data_span: str with symbol key that indicates bottom of date range,
    expected values:
    "W" - beginning of the week,
    "M" - beginning of the month,
    "Y" - beginning of the year,
    "ALL" - all available data prior to date_end.
    if data_span without expected values "M" key applied
    :return: DataFrame with transactions data filtered by given date range
    """
    module_logger.debug(f"Function filter_transactions_by_date called "
                        f"with date_end: '{date_end}' and data_span: '{data_span}'.")
    transactions_data["datetime"] = pd.to_datetime(transactions_data["Дата операции"], format="%d.%m.%Y %H:%M:%S")

    date_spans = ["W", "M", "Y", "ALL"]
    if data_span not in date_spans:
        module_logger.info(f"'{data_span}' without expected date_spans values, default value applied.")
        data_span = "M"

    match data_span:
        case "W":
            period_start = date_end - timedelta(days=date_end.weekday())
        case "M":
            period_start = date_end.replace(day=1)
        case "Y":
            period_start = datetime(date_end.year, 1, 1)
        case "ALL":
            period_start = datetime.min

    filtered_transactions = transactions_data[(transactions_data["datetime"].between(period_start, date_end))
                                              & (transactions_data["Статус"] == "OK")].reset_index(drop=True)
    module_logger.info("Function filter_transactions_by_date completed successfully.")
    return filtered_transactions


def get_cards_stats(transactions_data: pd.DataFrame) -> list[dict]:
    """
    function to get total spending and cashback for each cards number in given transactions dataset
    :param transactions_data: DataFrame with transactions data
    :return: list of dicts with stats for each card number in given transactions dataset
    """
    module_logger.debug("Function get_cards_stats called.")
    result = list()
    cards_stats = transactions_data.groupby("Номер карты").agg(spending=("Сумма операции", lambda x: x[transactions_data["Сумма операции"]<0].sum()),
                                                               cashback=("Кэшбэк", "sum"))
    for index, row in cards_stats.iterrows():
        card_stats = {
            "last_digits": index[1:],
            "total_spent": abs(round(float(row["spending"]), 2)),
            "cashback": round(float(row["cashback"]), 2)
        }
        result.append(card_stats)
    module_logger.debug("Function get_cards_stats completed successfully.")
    return result


def get_top_expenses(transactions_data: pd.DataFrame, number_of_transactions: int = 5) -> list[dict]:
    """
    function to get top N of expenses in given transactions dataset
    :param transactions_data: DataFrame with transactions data
    :param number_of_transactions: int indicates number of top expenses to retrieve
    :return: list of dicts with date, amount, category and description of top N expenses in given transactions dataset
    """
    module_logger.debug(f"Function get_top_expenses called with number_of_transactions: {number_of_transactions}.")
    result = list()
    expenses = transactions_data[transactions_data["Сумма операции"] < 0]
    top_expenses = expenses.nsmallest(n=number_of_transactions, columns="Сумма операции")
    # sort by date or amount ???
    for index, row in top_expenses.iterrows():
        transaction = {
            "date": row["datetime"].strftime("%d.%m.%Y"),
            "amount": abs(row["Сумма операции"]),
            "category": row["Категория"],
            "description": row["Описание"]
        }
        result.append(transaction)
    module_logger.info("Function get_top_expenses completed successfully.")
    return result
