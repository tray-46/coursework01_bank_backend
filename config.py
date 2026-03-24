import pathlib
import json


ROOT_DIR = pathlib.Path(__file__).parent.absolute()

CURRENCY_RATES_URL = "https://www.cbr-xml-daily.ru/daily_json.js"
STOCK_PRICES_URL = "https://www.finnhub.io/api/v1//quote"

USER_SETTINGS = json.load(open(ROOT_DIR / "user_settings.json", "r", encoding="utf-8"))

