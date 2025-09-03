import argparse
import databases
import sys

from datetime import date
from tabulate import tabulate

# connect to database

cursor, connection = databases.connect("expenses.db")

# categories checker


def check_category(value):
    categories = [
        "food",
        "education",
        "entertainment",
        "rent",
        "taxes",
        "transport"]
    if value.lower() not in categories:
        raise argparse.ArgumentTypeError(f"{value} is not a valid category")
    return value.lower()


def main():

    # command line arguments part
    parser = argparse.ArgumentParser(
        prog="personal_tracker.py",
        description="This program lets you track your expenses and works through command line interface.")

    # mutually exclusive group for -a and m
    mutually_exclusive_group = parser.add_mutually_exclusive_group()

    # definitions of arguments
    mutually_exclusive_group.add_argument(
        "-a", "--add", type=str, help="Lets you add an expense.")
    parser.add_argument(
        "-c",
        "--category",
        type=check_category,
        required="-a" in sys.argv,
        help="Choose from the following categories: Food, Education, Entertainment, Rent, Taxes, Transport.")
    parser.add_argument(
        "-i",
        "--cost",
        type=float,
        required="-a" in sys.argv,
        help="Specify the price paid.")
    parser.add_argument(
        "-n",
        "--notes",
        type=str,
        help="Lets you add notes to your expense (for example the reason of the expense).")
    mutually_exclusive_group.add_argument(
        "-m",
        "--monthly_expenses",
        type=str,
        help="Prints the expenses of the selected month to the screen. Months are written with 2-digit-numbers: 01, 02 ... 10, 11, 12."
    )
    mutually_exclusive_group.add_argument(
        "-t",
        "--total_expenses",
        action="store_true",
        help="Prints the total expenses to the screen."
    )

    args = parser.parse_args()

    databases.create_table(cursor)
    if args.add:
        transaction = create_transaction(args.add, args.category,
                                         args.cost, date.today(), args.notes)
        databases.add_expense(cursor, connection, transaction)
        print(f"added: \n {transaction}")
    elif args.monthly_expenses:
        total = get_monthly_expenses(args.monthly_expenses)[1]
        print(
            tabulate(
                get_monthly_expenses
                (args.monthly_expenses)[0], headers="firstrow",
                tablefmt="grid"))
        print(f"Total monthly expenses: ${total:.2f}")
    elif args.total_expenses:
        total = get_total_expenses()[1]
        print(
            tabulate(
                get_total_expenses()[0],
                headers="firstrow",
                tablefmt="grid"))
        print(f"Total expenses: ${total:.2f}")


def create_transaction(
        name: str,
        category: str,
        cost: float,
        date: date,
        notes: str) -> tuple:
    transaction = (name, category, cost, str(date), notes)
    return transaction


def get_monthly_expenses(month: str) -> tuple:
    monthly_expenses = databases.monthly_expenses(cursor, month)
    total = 0
    for item in monthly_expenses:
        total += item[3]
    return monthly_expenses, round(total, 2)


def get_total_expenses() -> tuple:
    total_expenses = databases.total_expenses(cursor)
    total = 0
    for item in total_expenses:
        total += item[3]
    return total_expenses, round(total, 2)


if __name__ == "__main__":
    main()
