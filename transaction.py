import math
from file_handler import read_file, update_file
from exceptions import InvalidTransactionError
INCOME_FILE = "income.csv"
EXPENSE_FILE = "expenses.csv"

def generate_transaction_id():
    all_records = read_file(INCOME_FILE) + read_file(EXPENSE_FILE)
    highest = 0

    for record in all_records:
        if len(record) >= 1 and record[0].startswith("T"):
            try:
                number = int(record[0][1:])
                if number > highest:
                    highest = number
            except ValueError:
                pass
    return "T" + str(highest + 1).zfill(4)


class Transaction:
    def __init__(self, transaction_id, mobile, date, amount):
        amount = float(amount)
        if not math.isfinite(amount) or amount <= 0:
            raise InvalidTransactionError("Amount must be a valid number greater than zero.")
        self.transaction_id = transaction_id
        self.mobile = mobile
        self.date = date
        self.amount = amount

    def common_details(self):
        return [self.transaction_id, self.mobile, self.date, str(self.amount)]

class Income(Transaction):
    def __init__(self, transaction_id, mobile, date, amount, source):
        super().__init__(transaction_id, mobile, date, amount)
        self.source = source

    def to_record(self):
        return self.common_details() + [self.source]


class Expense(Transaction):
    def __init__(self, transaction_id, mobile, date, amount, category, description):
        super().__init__(transaction_id, mobile, date, amount)
        self.category = category
        self.description = description

    def to_record(self):
        return [self.transaction_id,self.mobile,self.date,self.category,str(self.amount),self.description]

def find_transaction(transaction_id):
    for filename, transaction_type in [(INCOME_FILE, "Income"),(EXPENSE_FILE, "Expense")]:
        for record in read_file(filename):

            if record and record[0] == transaction_id:
                return transaction_type, record
    return None, None

def check_expense_limit(mobile, transaction_id, date, amount):
    """Return an error message if this expense would break the 80% rule
    for the month of `date`, otherwise return None."""
    from income import get_monthly_income
    from expense import get_expenses
    from date_functions import get_month

    month = get_month(date)
    income = get_monthly_income(mobile, month)

    if income <= 0:
        return "Please add income for this month first."

    limit = income * 0.80
    others = 0

    for record in get_expenses(mobile):
        if record[0] == transaction_id:
            continue

        try:
            if get_month(record[2]) == month:
                others += float(record[4])
        except (ValueError, IndexError):
            continue

    if others + amount > limit:
        remaining = max(limit - others, 0)
        return (
            "Expense exceeds the 80% limit of monthly income. "
            "Remaining allowed amount: " + str(round(remaining, 2))
        )
    return None


def search_transaction(mobile):
    transaction_id = input("Enter Transaction ID: ").strip()
    transaction_type, record = find_transaction(transaction_id)

    if record is None or len(record) < 2 or record[1] != mobile:
        print("Transaction not found.")
        return

    print("\nTransaction Type:", transaction_type)
    print("Transaction ID:", record[0])
    print("Date:", record[2])

    if transaction_type == "Income":
        print("Amount:", record[3])
        print("Source:", record[4] if len(record) > 4 else "")

    else:
        print("Category:", record[3])
        print("Amount:", record[4])
        print("Description:", record[5] if len(record) > 5 else "")


def display_all_transactions(mobile):
    found = False
    print("\n All Transactions")

    for filename, transaction_type in [
        (INCOME_FILE, "Income"),
        (EXPENSE_FILE, "Expense")
    ]:

        for record in read_file(filename):
            if len(record) >= 4 and record[1] == mobile:
                found = True
                print("\nType:", transaction_type)
                print("Transaction ID:", record[0])
                print("Date:", record[2])

                if transaction_type == "Income":
                    print("Amount:", record[3])
                    print("Source:", record[4] if len(record) > 4 else "")

                elif len(record) >= 6:
                    print("Category:", record[3])
                    print("Amount:", record[4])
                    print("Description:", record[5])

    if not found:
        print("No transactions found.")


def update_transaction(mobile):

    transaction_id = input("Enter Transaction ID to update: ").strip()
    transaction_type, record = find_transaction(transaction_id)
    if record is None or len(record) < 2 or record[1] != mobile:
        print("Transaction not found.")
        return

    print("1.Update Date")
    print("2.Update Amount")

    if transaction_type == "Income":
        print("3. Update Source")
    else:
        print("3. Update Category")
        print("4. Update Description")

    choice = input("Enter choice: ").strip()

    from date_functions import get_date

    if choice == "1":
        new_date = get_date()

        if transaction_type == "Expense":
            error = check_expense_limit(
                mobile, transaction_id, new_date, float(record[4])
            )

            if error:
                print(error)
                return

        record[2] = new_date

    elif choice == "2":
        try:
            amount = float(input("Enter new amount: "))
            if not math.isfinite(amount) or amount <= 0:
                raise InvalidTransactionError(
                    "Amount must be a valid number greater than zero."
                )

            if transaction_type == "Income":
                record[3] = str(amount)
            else:
                error = check_expense_limit(mobile, transaction_id, record[2], amount)
                if error:
                    print(error)
                    return
                record[4] = str(amount)
        except (ValueError, InvalidTransactionError) as error:
            print(error)
            return

    elif choice == "3":
        if transaction_type == "Income":
            record[4] = input("Enter new source: ").strip().replace("|", "/")
        else:
            from expense import select_category
            category = select_category()

            if category is None:
                return

            record[3] = category

    elif choice == "4" and transaction_type == "Expense":
        record[5] = input("Enter new description: ").strip().replace("|", "/")

    else:
        print("Invalid choice.")
        return

    filename = INCOME_FILE if transaction_type == "Income" else EXPENSE_FILE
    records = read_file(filename)

    for index in range(len(records)):
        if records[index][0] == transaction_id and records[index][1] == mobile:
            records[index] = record
            update_file(filename, records)
            print("Transaction updated successfully.")
            return

def delete_transaction(mobile):
    transaction_id = input("Enter Transaction ID to delete: ").strip()
    transaction_type, record = find_transaction(transaction_id)

    if record is None or len(record) < 2 or record[1] != mobile:
        print("Transaction not found.")
        return

    confirm = input("Are you sure you want to delete? (yes/no): ").strip()
    if confirm.lower() != "yes":
        print("Delete cancelled.")
        return

    filename = INCOME_FILE if transaction_type == "Income" else EXPENSE_FILE
    records = read_file(filename)
    new_records = [
        item for item in records
        if not (item[0] == transaction_id and item[1] == mobile)
    ]
    update_file(filename, new_records)
    print("Transaction deleted successfully.")
