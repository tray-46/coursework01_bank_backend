"""test_reports.py with tests for reports.py module functions"""

import datetime
from unittest.mock import MagicMock

import numpy as np
import pandas as pd
import pytest

import src.reports
from src.reports import spending_by_category, spending_by_weekday, spending_by_workday

DT_STR = "2026-03-25"


def test_spending_by_category_with_date(sample_dataframe: pd.DataFrame) -> None:
    data = {
        "Дата операции": ["01.01.2026 0:0:0"],
        "Дата платежа": ["01.01.2026"],
        "Номер карты": ["*1111"],
        "Статус": ["OK"],
        "Сумма операции": [-100],
        "Валюта операции": ["RUB"],
        "Сумма платежа": [-100],
        "Валюта платежа": ["RUB"],
        "Кэшбэк": [1],
        "Категория": ["Супермаркеты"],
        "MCC": [5411.0],
        "Описание": ["Магнит"],
        "Бонусы (включая кэшбэк)": [1.0],
        "Округление на «Инвесткопилку»": [0.0],
        "Сумма операции с округлением": [100],
        "datetime": [datetime.datetime(2026, 1, 1)],
    }
    expected = pd.DataFrame(data)
    result = spending_by_category(sample_dataframe, "Супермаркеты", DT_STR)
    pd.testing.assert_frame_equal(result, expected)


def test_spending_by_category_without_date(sample_dataframe: pd.DataFrame, monkeypatch: pytest.MonkeyPatch) -> None:
    frozen_time = datetime.datetime(2026, 3, 25)
    datetime_mock = MagicMock(wraps=datetime.datetime)
    datetime_mock.now.return_value = frozen_time
    monkeypatch.setattr(src.reports.datetime, "datetime", datetime_mock)

    data = {
        "Дата операции": ["01.01.2026 0:0:0"],
        "Дата платежа": ["01.01.2026"],
        "Номер карты": ["*1111"],
        "Статус": ["OK"],
        "Сумма операции": [-100],
        "Валюта операции": ["RUB"],
        "Сумма платежа": [-100],
        "Валюта платежа": ["RUB"],
        "Кэшбэк": [1],
        "Категория": ["Супермаркеты"],
        "MCC": [5411.0],
        "Описание": ["Магнит"],
        "Бонусы (включая кэшбэк)": [1.0],
        "Округление на «Инвесткопилку»": [0.0],
        "Сумма операции с округлением": [100],
        "datetime": [datetime.datetime(2026, 1, 1)],
    }
    expected = pd.DataFrame(data)
    result = spending_by_category(sample_dataframe, "Супермаркеты")
    pd.testing.assert_frame_equal(result, expected)


def test_spending_by_weekday_with_date(sample_dataframe: pd.DataFrame) -> None:
    days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    index = pd.Index(days_of_week, name="day_of_week")
    expected = pd.DataFrame({"Сумма операции": [np.nan, np.nan, np.nan, 100.0, np.nan, np.nan, np.nan]}, index=index)
    result = spending_by_weekday(sample_dataframe, DT_STR)
    pd.testing.assert_frame_equal(result, expected)


def test_spending_by_weekday_without_date(sample_dataframe: pd.DataFrame, monkeypatch: pytest.MonkeyPatch) -> None:
    frozen_time = datetime.datetime(2026, 3, 25)
    datetime_mock = MagicMock(wraps=datetime.datetime)
    datetime_mock.now.return_value = frozen_time
    monkeypatch.setattr(src.reports.datetime, "datetime", datetime_mock)

    days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    index = pd.Index(days_of_week, name="day_of_week")
    expected = pd.DataFrame({"Сумма операции": [np.nan, np.nan, np.nan, 100.0, np.nan, np.nan, np.nan]}, index=index)
    result = spending_by_weekday(sample_dataframe)
    pd.testing.assert_frame_equal(result, expected)


def test_spending_by_workday_with_date(sample_dataframe: pd.DataFrame) -> None:
    index = pd.Index(["Workday"], name="day_type")
    expected = pd.DataFrame({"Сумма операции": [100.0]}, index=index)
    result = spending_by_workday(sample_dataframe, DT_STR)
    pd.testing.assert_frame_equal(result, expected)


def test_spending_by_workday_without_date(sample_dataframe: pd.DataFrame, monkeypatch: pytest.MonkeyPatch) -> None:
    frozen_time = datetime.datetime(2026, 3, 25)
    datetime_mock = MagicMock(wraps=datetime.datetime)
    datetime_mock.now.return_value = frozen_time
    monkeypatch.setattr(src.reports.datetime, "datetime", datetime_mock)

    index = pd.Index(["Workday"], name="day_type")
    expected = pd.DataFrame({"Сумма операции": [100.0]}, index=index)
    result = spending_by_workday(sample_dataframe)
    pd.testing.assert_frame_equal(result, expected)
