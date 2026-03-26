"""test_file_management.py with tests for transactions_loading.py module functions"""

from unittest.mock import Mock, patch

import pandas as pd
import pandas.testing as pd_testing

from config import ROOT_DIR
from src.utils.file_management import load_transactions_xlsx


@patch('pathlib.Path.is_file')
def test_load_transactions_xlsx_no_file(mocked_path_is_file: Mock) -> None:
    mocked_path_is_file.return_value = False
    result = load_transactions_xlsx("non_existing_file.xlsx")
    assert isinstance(result, pd.DataFrame)
    assert result.empty


def test_load_transactions_xlsx_empty_file() -> None:
    mock_stat_result = Mock(st_size=0)
    with patch("pathlib.Path.stat", return_value=mock_stat_result):
        result = load_transactions_xlsx("non_existing_file.xlsx")
        assert isinstance(result, pd.DataFrame)
        assert result.empty


@patch("src.utils.file_management.pd.read_excel")
def test_load_transactions_xlsx_read_excel_error(mocked_read_excel: Mock) -> None:
    mocked_read_excel.side_effect = Exception
    file_path_str = str(ROOT_DIR / "data" / "operations.xlsx")
    result = load_transactions_xlsx(file_path_str)
    assert isinstance(result, pd.DataFrame)
    assert result.empty


@patch("src.utils.file_management.pd.read_excel")
def test_load_transactions_xlsx_base(mocked_read_excel: Mock, sample_dataframe: pd.DataFrame) -> None:
    mocked_read_excel.return_value = sample_dataframe
    file_path_str = str(ROOT_DIR / "data" / "operations.xlsx")
    result = load_transactions_xlsx(file_path_str)
    pd_testing.assert_frame_equal(result, sample_dataframe)
