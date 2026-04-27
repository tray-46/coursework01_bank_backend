"""module with main application function"""

import pandas as pd

from src.utils.logger import get_logger
from config import ROOT_DIR
from src.utils.file_management import load_transactions_xlsx
from src.utils.general import check_transactions_dataframe
from src.utils.transactions_processing import prepare_transactions_data
from src.views import response_to_main_page, response_to_events_page
from src.services import get_cashback_analytics, investment_bank, search_category_description, search_phone_numbers, search_transfers_individuals
from src.reports import spending_by_category, spending_by_weekday, spending_by_workday

module_logger = get_logger(__name__)


def main() -> None:
    """main function of application"""
    module_logger.debug("Function main called")
    user_input = None
    print("\nA program for demonstration of implemented functions.\n"
          "Select source of transactions data set:\n"
          "1 Use demo data set\n"
          "2 Use own data set from .XLSX file")
    while user_input not in ["1", "2"]:
        user_input = input("Choose one of the options:\n")

    transactions = pd.DataFrame()
    if user_input == "1":
        file_path = str(ROOT_DIR / "data" / "operations.xlsx")
        transactions = load_transactions_xlsx(file_path)
    elif user_input == "2":
        user_input = input("Input file path:\n")
        try:
            transactions = load_transactions_xlsx(user_input)
        except Exception as e:
            module_logger.error(f"Error {e}")
    if not check_transactions_dataframe(transactions):
        print("Bad data set - some columns missing")
        module_logger.error(f"Bad data set - some columns missing")
    else:
        user_input = None
        print("\n1 Web-pages\n2 Services\n3 Reports\n")
        while user_input not in ["1", "2", "3"]:
          user_input = input("select one of the options:\n")

        match user_input:
            case "1":
                user_input = None
                print("\n1 Main page\n2 Events page\n")
                while user_input not in ["1", "2"]:
                    user_input = input("\nselect one of the options:\n")

                    if user_input == "1":
                        user_input_date = input("Enter datetime in format 'YYYY-MM-DD hh:mm:ss':\n")
                        print(response_to_main_page(transactions, user_input_date))
                    elif user_input == "2":
                        user_input_date = input("Enter datetime in format 'YYYY-MM-DD hh:mm:ss':\n")
                        user_input_span = input("Enter time span (W, M, Y, ALL):\n")
                        print(response_to_events_page(transactions, user_input_date, user_input_span))
            case "2":
                user_input = None
                print("\n1 Cashback\n2 Investment\n3 Simple search\n4 Phone search\n5 Individual transfers search\n")
                while user_input not in ["1", "2", "3", "4", "5"]:
                    user_input = input("\nselect one of the options:\n")

                    if user_input == "1":
                        user_input_year = int(input("Enter Year:\n"))
                        user_input_month = int(input("Enter Month:\n"))
                        print(get_cashback_analytics(transactions, user_input_year, user_input_month))
                    elif user_input == "2":
                        user_input_month = input("Enter month in format 'YYYY-MM':\n")
                        user_input_limit = int(input("Enter rounding limit:\n"))
                        transactions_list = prepare_transactions_data(transactions)
                        print(investment_bank(user_input_month, transactions_list, user_input_limit))
                    elif user_input == "3":
                        user_input_search = input("Enter phrase to search:\n")
                        print(search_category_description(transactions, user_input_search))
                    elif user_input == "4":
                        print(search_phone_numbers(transactions))
                    elif user_input == "5":
                        print(search_transfers_individuals(transactions))
            case "3":
                user_input = None
                print("\n1 By category\n2 By weekday\n3 by workday/weekend\n")
                while user_input not in ["1", "2", "3"]:
                    user_input = input("\nselect one of the options:\n")

                    if user_input == "1":
                        user_input_category = input("Enter category name:\n")
                        user_input_date = input("Enter date, format 'YYYY-MM-DD':\n")
                        print(spending_by_category(transactions, user_input_category, user_input_date))
                    elif user_input == "2":
                        user_input_date = input("Enter date, format 'YYYY-MM-DD':\n")
                        print(spending_by_weekday(transactions, user_input_date))
                    elif user_input == "3":
                        user_input_date = input("Enter date, format 'YYYY-MM-DD':\n")
                        print(spending_by_workday(transactions, user_input_date))
    pass


if __name__ == "__main__":
    module_logger.info("Starting application")
    main()
    module_logger.info("Application finished")
