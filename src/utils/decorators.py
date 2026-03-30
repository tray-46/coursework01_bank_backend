"""module with decorators functions"""

import json
from datetime import datetime
from functools import wraps
from typing import Callable, Optional, ParamSpec

import pandas as pd

from config import ROOT_DIR

P = ParamSpec("P")


def save_dataframe_to_file(file_name: Optional[str] = None) -> Callable:
    """decorator function for saving data to file"""

    def decorator(function: Callable[P, pd.DataFrame]) -> Callable[P, pd.DataFrame]:
        @wraps(function)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> pd.DataFrame:
            if file_name is None:
                file_path = ROOT_DIR / "data" / f"{datetime.today().strftime("%Y-%m-%d")}_{function.__name__}.json"
            else:
                file_path = ROOT_DIR / "data" / file_name
            result = function(*args, **kwargs)
            file_path.parent.mkdir(parents=True, exist_ok=True)
            with open(file_path, "w", encoding="utf-8") as out_file:
                json.dump(
                    result.reset_index().select_dtypes(exclude=["datetime64"]).to_dict("records"),
                    out_file,
                    indent=4,
                    ensure_ascii=False,
                )
            return result

        return wrapper

    return decorator
