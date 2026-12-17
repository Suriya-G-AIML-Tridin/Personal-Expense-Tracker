from file_handler import read_file, save_file
from date_functions import get_date, get_month
from income import get_monthly_income
from transaction import generate_transaction_id, Expense
from exceptions import InvalidTransactionError

EXPENSE_FILE = "expenses.csv"

categories = ("Food", "Groceries", "Travel", "Bills", "Other")


def select_category():
    print("\nExpense Categories:")

    for number in range(len(categories)):
        print(number + 1, categories[number])

    choice = input("Select category number: ").strip()

    if choice.isdigit():
        number = int(choice)

        if 1 <= number <= len(categories):
            return categories[number - 1]

    print("Invalid category.")
    return None


def get_expenses(mobile):
    return [
        record for record in read_file(EXPENSE_FILE)
        if len(record) >= 6 and record[1] == mobile
    ]


def get_monthly_expenses(mobile, month):
    total = 0

    for record in get_expenses(mobile):
        try:
            if get_month(record[2]) == month:
                total += float(record[4])
        except (ValueError, IndexError):
            continue

    return total


def add_expense(mobile):
    print("\nAdd EXPENSE")

    date = get_date()
    month = get_month(date)
    
    income = get_monthly_income(mobile, month)

    if income <= 0:
        print("Please add income for this month first.")
        return

    expense_limit = income * 0.80

    total_expenses = get_monthly_expenses(mobile, month)
    remaining = expense_limit - total_expenses

    if remaining <= 0:
        print("Your 80% expense limit has been reached.")
        return

    category = select_category()

    if category is None:
        return

    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            raise InvalidTransactionError(
                "Amount must be greater than zero."
            )

        if amount > remaining:
            print("Expense exceeds the remaining 80% of monthly income.")
            print("Remaining allowed amount:", round(remaining, 2))
            return

        description = input("Enter expense description: ").strip()

        if not description:
            print("Description is required.")
            return

        transaction = Expense(
            generate_transaction_id(),
            mobile,
            date,
            amount,
            category,
            description
        )

        save_file(EXPENSE_FILE, transaction.to_record())

        print("\nExpense added successfully.")
        print("Transaction ID:", transaction.transaction_id)
        print("Category:", category)
        print("Description:", description)

        new_total = total_expenses + amount
        used_percentage = (new_total / expense_limit) * 100

        print("Total expenses:", round(new_total, 2))
        print("80% limit:", round(expense_limit, 2))

        if used_percentage >= 80:
            print("WARNING: You have used 80% of your allowed budget.")

    except (ValueError, InvalidTransactionError) as error:
        print("Invalid expense:", error)


def display_expenses(mobile):
    records = get_expenses(mobile)

    print("\nEXPENSE RECORDS")

    if not records:
        print("No expense records found.")
        return

    for record in records:
        print("\nTransaction ID:", record[0])
        print("Date:", record[2])
        print("Category:", record[3])
        print("Amount:", record[4])
        print("Description:", record[5])


def filter_transactions(mobile):
    print("\n1. Income")
    print("2. Expenses")

    choice = input("Choose transaction type: ").strip()

    if choice == "1":
        from income import display_income
        display_income(mobile)

    elif choice == "2":
        category = select_category()

        if category is None:
            return

        found = False

        for record in get_expenses(mobile):
            if record[3] == category:
                print(record)
                found = True

        if not found:
            print("No expenses found in this category.")

    else:
        print("Invalid choice.")


def filter_by_date(mobile):
    date = get_date()
    found = False

    print("\nTRANSACTIONS ON", date)

    for record in read_file("income.txt"):
        if len(record) >= 4 and record[1] == mobile and record[2] == date:
            print("Income:", record)
            found = True

    for record in get_expenses(mobile):
        if record[2] == date:
            print("Expense:", record)
            found = True

    if not found:
        print("No matching transaction records found.")
