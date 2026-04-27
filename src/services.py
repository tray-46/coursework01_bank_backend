"""module with functions for search and analytic services"""

import calendar
import json
from datetime import datetime
from math import ceil
from typing import Any

import pandas as pd

from src.utils.logger import get_logger
from src.utils.transactions_processing import filter_transactions_by_date

module_logger = get_logger(__name__)


def get_cashback_analytics(transactions_data: pd.DataFrame, year: int, month: int) -> str:
    """
    function for getting cashback analytics: calculate possible cashback from expenses in each category
    :param transactions_data: DataFrame with transactions data
    :param year: int with year to analyze
    :param month: int with month to analyze
    :return: str with JSON formatted data with cashback analytics
    """
    module_logger.debug(f"Function get_cashback_analytics called with year: {year} and month: {month}.")
    _, days_in_month = calendar.monthrange(year, month)
    end_date = datetime(year=year, month=month, day=days_in_month, hour=23, minute=59, second=59)
    cashback_percentage = 0.05
    filtered_transactions_data = filter_transactions_by_date(transactions_data, end_date)
    expenses = filtered_transactions_data[
        (filtered_transactions_data["Сумма операции"] < 0)
        & (~filtered_transactions_data["Категория"].isin(["Переводы", "Наличные"]))
    ]
    expenses["possible_cashback"] = (abs(expenses["Сумма операции"] * cashback_percentage)).astype(int)
    cashback_by_category = (
        expenses.groupby("Категория")["possible_cashback"]
        .sum()
        .reset_index(name="total_cashback")
        .sort_values(by="total_cashback", ascending=False)
    )
    result = dict()
    for _, row in cashback_by_category.iterrows():
        result[row["Категория"]] = row["total_cashback"]
    result_json = json.dumps(result, ensure_ascii=False)
    module_logger.debug("Function get_cashback_analytics completed successfully.")
    return result_json


def investment_bank(month: str, transactions: list[dict[str, Any]], limit: int) -> float:
    """
    function for calculation possible amount of savings when rounding card expenses to targeted value
    :param month: str with year and month for analyzing, format: "YYYY-MM"
    :param transactions: list of dicts with transactions data,
    dict should contain items:
    "Дата операции" - str with date in format "YYYY-MM-DD" and
    "Сумма операции" float with operation amount
    :param limit: int that indicate operation amount rounding
    :return: float with possible savings amount
    """
    module_logger.debug(f"Function investment_bank called with month: {month} and limit: {limit}.")
    filtered_data = [
        transaction.get("Сумма операции", 0)
        for transaction in transactions
        if month in transaction.get("Дата операции", "")
    ]
    result: float = sum([round(ceil(x / limit) * limit - x, 2) for x in filtered_data])
    module_logger.debug("Function investment_bank completed successfully.")
    return result


def search_category_description(transactions_data: pd.DataFrame, search_string: str) -> str:
    """
    function for searching transactions that contains search_string in category or description
    :param transactions_data: DataFrame with transactions data
    :param search_string: str with text for search (search is case-insensitive)
    :return: str JSON with search results
    """
    module_logger.debug(f"Function search_category_description called with search_string: {search_string}.")
    mask = (transactions_data["Категория"].str.contains(search_string, case=False, na=False)) | (
        transactions_data["Описание"].str.contains(search_string, case=False, na=False)
    )
    filtered_transactions = transactions_data[mask]
    result = json.dumps(filtered_transactions.to_dict("records"), ensure_ascii=False)
    module_logger.debug("Function search_category_description completed successfully.")
    return result


def search_phone_numbers(transactions_data: pd.DataFrame) -> str:
    """
    function for searching transactions that contains phone numbers in description
    :param transactions_data: DataFrame with transactions data
    :return: str JSON with search results
    """
    module_logger.debug("Function search_phone_numbers called.")
    phone_number_pattern = r"(?:8|\+7)(?:\s|\(|-)?(?:\d{3})(?:\s|\)|-)?(?:\d{3})(?:\s|-)?(?:\d{2})(?:\s|-)?(?:\d{2})"
    mask = transactions_data["Описание"].str.contains(phone_number_pattern, regex=True, na=False)
    filtered_transactions = transactions_data[mask]
    result = json.dumps(filtered_transactions.to_dict("records"), ensure_ascii=False)
    module_logger.debug("Function search_phone_numbers completed successfully.")
    return result


def search_transfers_individuals(transactions_data: pd.DataFrame) -> str:
    """
    function for searching transactions with transfers to individuals
    :param transactions_data: DataFrame with transactions data
    :return: str JSON with search results
    """
    module_logger.debug("Function search_transfers_individuals called.")
    name_pattern = r"^[А-Я][а-я]+\s[А-Я]\.$"
    mask = (transactions_data["Категория"] == "Переводы") & (
        transactions_data["Описание"].str.contains(name_pattern, na=False)
    )
    filtered_transactions = transactions_data[mask]
    result = json.dumps(filtered_transactions.to_dict("records"), ensure_ascii=False)
    module_logger.debug("Function search_transfers_individuals completed successfully.")
    return result
