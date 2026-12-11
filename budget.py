import math
from file_handler import read_file, save_file, update_file
from date_functions import get_report_month
from exceptions import InvalidBudgetError
BUDGET_FILE = "budget.csv"
class Budget:
    def __init__(self, mobile, month, amount):
        amount = float(amount)
        if not math.isfinite(amount) or amount <= 0:
            raise InvalidBudgetError("Budget must be a valid number greater than zero.")
        self.mobile = mobile
        self.month = month
        self.amount = amount

    def to_record(self):
        return [self.mobile, self.month, str(self.amount)]
def get_budget(mobile, month):
    for record in read_file(BUDGET_FILE):
        if len(record) >= 3 and record[0] == mobile and record[1] == month:
            return float(record[2])
    return 0

def set_monthly_budget(mobile):
    month = get_report_month()
    try:
        amount = float(input("Enter monthly budget: "))
        budget = Budget(mobile, month, amount)
        records = read_file(BUDGET_FILE)
        updated = False

        for index in range(len(records)):
            if records[index][0] == mobile and records[index][1] == month:
                records[index] = budget.to_record()
                updated = True
                break
        if updated:
            update_file(BUDGET_FILE, records)
            print("Monthly budget updated.")
        else:
            save_file(BUDGET_FILE, budget.to_record())
            print("Monthly budget saved.")
    except (ValueError, InvalidBudgetError) as error:
        print("Invalid budget:", error)

def show_budget_status(mobile):
    from expense import get_monthly_expenses
    month = get_report_month()
    amount = get_budget(mobile, month)
    expenses = get_monthly_expenses(mobile, month)
    if amount == 0:
        print("No budget set for this month.")
        return

    remaining = amount - expenses
    percentage = (expenses / amount) * 100
    print("\n Budget Status")
    print("Month:", month)
    print("Monthly Budget:", round(amount, 2))
    print("Total Expenses:", round(expenses, 2))
    print("Remaining Budget:", round(remaining, 2))
    print("Budget Used:", round(percentage, 2), "%")
    if expenses > amount:
        print("ALERT: Monthly budget exceeded.")
    elif percentage >= 80:
        print("WARNING: You have used 80% or more of your budget.")
    else:
        print("You are within your budget.")
