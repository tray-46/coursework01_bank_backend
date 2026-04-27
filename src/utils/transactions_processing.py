"""modul with functions for processing transactions data"""

from datetime import datetime, timedelta
from typing import Optional

import pandas as pd

from src.utils.logger import get_logger

module_logger = get_logger(__name__)


def filter_transactions_by_date(
    transactions_data: pd.DataFrame, date_end: datetime, data_span: Optional[str] = "M"
) -> pd.DataFrame:
    """
    function to get transactions data filtered by given date range
    :param transactions_data: DataFrame with transactions data
    :param date_end: datetime object that indicates top border of date period
    :param data_span: str with symbol key that indicates bottom of date range,
    expected values:
    "W" - beginning of the week,
    "M" - beginning of the month,
    "M3" - three months from date_end,
    "Y" - beginning of the year,
    "ALL" - all available data prior to date_end.
    if data_span without expected values "M" key applied
    :return: DataFrame with transactions data filtered by given date range
    """
    module_logger.debug(
        f"Function filter_transactions_by_date called with date_end: '{date_end}' and data_span: '{data_span}'."
    )
    transactions_data["datetime"] = pd.to_datetime(transactions_data["Дата операции"], format="%d.%m.%Y %H:%M:%S")

    date_spans = ["W", "M", "M3", "Y", "ALL"]
    if data_span not in date_spans:
        module_logger.info(f"'{data_span}' without expected date_spans values, default value applied.")
        data_span = "M"

    match data_span:
        case "W":
            period_start = date_end.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(
                days=date_end.weekday()
            )
        case "M":
            period_start = datetime(date_end.year, date_end.month, 1)
        case "M3":
            period_start = datetime(date_end.year + (date_end.month - 3) // 12, (date_end.month - 3) % 12 + 1, 1)
        case "Y":
            period_start = datetime(date_end.year, 1, 1)
        case "ALL":
            period_start = datetime.min

    filtered_transactions = transactions_data[
        (transactions_data["datetime"].between(period_start, date_end)) & (transactions_data["Статус"] == "OK")
    ].reset_index(drop=True)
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
    cards_stats = transactions_data.groupby("Номер карты").agg(
        spending=("Сумма операции", "sum"), cashback=("Кэшбэк", "sum")
    )
    for index, row in cards_stats.iterrows():
        card_stats = {
            "last_digits": str(index)[1:],
            "total_spent": abs(round(float(row["spending"]), 2)),
            "cashback": round(float(row["cashback"]), 2),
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
    top_expenses = transactions_data.nsmallest(n=number_of_transactions, columns="Сумма операции")
    # sort by date or amount ???
    for index, row in top_expenses.iterrows():
        transaction = {
            "date": row["datetime"].strftime("%d.%m.%Y"),
            "amount": abs(row["Сумма операции"]),
            "category": row["Категория"],
            "description": row["Описание"],
        }
        result.append(transaction)
    module_logger.info("Function get_top_expenses completed successfully.")
    return result


def get_expenses_overview(transactions_data: pd.DataFrame, top_categories_number: int = 7) -> dict:
    """
    function to form income overview
    :param top_categories_number: int with number of top expenses categories to display,
    default 7, if number not positive display 1
    :param transactions_data: transactions_data: dataFrame with transactions data
    :return: dict with total expense amount, list of dicts with category name and amount for it
    and list of dicts for transfers and cash
    """
    if top_categories_number <= 0:
        top_categories_number = 1
    module_logger.debug("Function get_expenses_overview called.")
    expenses = transactions_data.loc[(transactions_data["Сумма операции"] < 0)]
    expenses_by_category = expenses.groupby("Категория")["Сумма операции"].sum().reset_index(name="Summed_Expenses")

    top_categories = (
        expenses_by_category.sort_values(by="Summed_Expenses", ascending=True)["Категория"]
        .head(top_categories_number)
        .tolist()
    )
    top_expenses_category = expenses_by_category[expenses_by_category["Категория"].isin(top_categories)].sort_values(
        by=["Summed_Expenses", "Категория"], ascending=[True, True]
    )
    rest_expenses = expenses_by_category[~expenses_by_category["Категория"].isin(top_categories)]
    sum_rest = rest_expenses["Summed_Expenses"].sum()
    if sum_rest:
        other_expenses = pd.DataFrame({"Категория": ["Остальное"], "Summed_Expenses": [sum_rest]})
        result_expenses = pd.concat([top_expenses_category, other_expenses], ignore_index=True)
    else:
        result_expenses = top_expenses_category

    transfers_and_cash = expenses_by_category[
        (expenses_by_category["Категория"].isin(["Переводы", "Наличные"]))
    ].sort_values(by="Summed_Expenses", ascending=True)
    result: dict[str, int | list] = dict()
    result["total_amount"] = abs(round(float(expenses["Сумма операции"].sum())))
    expenses_main = list()
    for index, row in result_expenses.iterrows():
        category_expenses = {"category": row["Категория"], "amount": abs(round(float(row["Summed_Expenses"])))}
        expenses_main.append(category_expenses)
    result["main"] = expenses_main

    transfers_cash = list()
    for index, row in transfers_and_cash.iterrows():
        transfer_or_cash = {"category": row["Категория"], "amount": abs(round(float(row["Summed_Expenses"])))}
        transfers_cash.append(transfer_or_cash)
    result["transfers_and_cash"] = transfers_cash

    module_logger.info("Function get_expenses_overview completed successfully.")
    return result


def get_income_overview(transactions_data: pd.DataFrame) -> dict:
    """
    function to form income overview
    :param transactions_data: dataFrame with transactions data
    :return: dict with total income amount and list of dicts with category name and amount for it
    """
    module_logger.debug("Function get_income_overview called.")
    income = transactions_data.loc[(transactions_data["Сумма операции"] > 0)]

    income_by_category = (
        income.groupby("Категория")["Сумма операции"]
        .sum()
        .reset_index(name="Summed_Income")
        .sort_values(by="Summed_Income", ascending=False)
    )

    result: dict[str, int | list] = dict()
    result["total_amount"] = abs(round(float(income["Сумма операции"].sum())))
    income_main = list()
    for index, row in income_by_category.iterrows():
        income_category = {"category": row["Категория"], "amount": abs(round(float(row["Summed_Income"])))}
        income_main.append(income_category)
    result["main"] = income_main

    module_logger.info("Function get_income_overview completed successfully.")
    return result


def prepare_transactions_data(transactions_data: pd.DataFrame) -> list[dict]:
    """
    function for preparing transactions data for further analysis
    :param transactions_data: DataFrame with transactions data
    :return: list of dicts with transactions data:
    srt with date of transaction in required format and sum of transaction
    """
    module_logger.debug("Function prepare_transactions_data called.")
    filtered_transactions_data = transactions_data[
        (transactions_data["Статус"] == "OK")
        & (transactions_data["Сумма операции"] < 0)
        & (~transactions_data["Категория"].isin(["Переводы", "Наличные"]))
    ]

    selected_columns = filtered_transactions_data[["Дата операции", "Сумма операции"]]
    selected_columns["Дата операции"] = pd.to_datetime(
        selected_columns["Дата операции"], format="%d.%m.%Y %H:%M:%S"
    ).dt.strftime("%Y-%m-%d")
    selected_columns["Сумма операции"] = selected_columns["Сумма операции"].apply(abs)
    prepared_data = selected_columns.to_dict("records")
    module_logger.info("Function prepare_transactions_data completed successfully.")
    return prepared_data
