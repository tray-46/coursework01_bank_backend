"""test_decorators.py with tests for decorators.py module functions"""

import json
import pathlib
from datetime import datetime

import pandas as pd
import pytest

from src.utils.decorators import save_dataframe_to_file


def test_save_dataframe_to_specified_file(monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path) -> None:
    monkeypatch.setattr("src.utils.decorators.ROOT_DIR", tmp_path)

    def empty_df() -> pd.DataFrame:
        return pd.DataFrame()

    decorated_empty_df = save_dataframe_to_file("result.json")(empty_df)
    result = decorated_empty_df()

    assert result.equals(pd.DataFrame())

    file_path = tmp_path / "data" / "result.json"
    assert file_path.is_file()

    with open(file_path, "r") as file:
        content = json.load(file)
    assert content == []


def test_save_dataframe_to_default_file(monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path) -> None:
    monkeypatch.setattr("src.utils.decorators.ROOT_DIR", tmp_path)

    def empty_df() -> pd.DataFrame:
        return pd.DataFrame()

    decorated_empty_df = save_dataframe_to_file()(empty_df)
    result = decorated_empty_df()

    assert result.equals(pd.DataFrame())

    file_path = tmp_path / "data" / f"{datetime.today().strftime("%Y-%m-%d")}_{empty_df.__name__}.json"
    assert file_path.is_file()

    with open(file_path, "r") as file:
        content = json.load(file)
    assert content == []
