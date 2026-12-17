from file_handler import read_file, save_file
from date_functions import get_date, get_month
from transaction import generate_transaction_id, Income
from exceptions import InvalidTransactionError
INCOME_FILE = "income.csv"
def get_income_records(mobile):
    return [
        record for record in read_file(INCOME_FILE)
        if len(record) >= 4 and record[1] == mobile
    ]
def get_monthly_income(mobile, month):
    total = 0
    for record in get_income_records(mobile):
        try:
            if get_month(record[2]) == month:
                total += float(record[3])
        except (ValueError, IndexError):
            continue

    return total

def add_income(mobile):
    print("\nAdd Income")

    date = get_date()

    source = input("Enter income source: ").strip()

    if not source:
        print("Source cannot be empty.")
        return

    try:
        amount = float(input("Enter income amount: "))

        if amount <= 0:
            raise InvalidTransactionError(
                "Amount must be greater than zero."
            )

        transaction = Income(
            generate_transaction_id(),
            mobile,
            date,
            amount,
            source
        )

        save_file(INCOME_FILE, transaction.to_record())

        print("Income added successfully.")
        print("Transaction ID:", transaction.transaction_id)

    except (ValueError, InvalidTransactionError) as error:
        print("Invalid income:", error)


def display_income(mobile):
    records = get_income_records(mobile)

    print("\nIncome Records")

    if not records:
        print("No income records found.")
        return

    for record in records:
        print("\nTransaction ID:", record[0])
        print("Date:", record[2])
        print("Amount:", record[3])
        print("Source:", record[4] if len(record) > 4 else "Not available")
