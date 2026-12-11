from datetime import datetime
from date_functions import get_report_month, get_month
from file_handler import read_file, save_file
from income import INCOME_FILE
from expense import EXPENSE_FILE, categories
from budget import get_budget
REPORT_FILE = "reports.csv"
class ReportGenerator:
    def __init__(self, user, month):
        self.user = user
        self.month = month

    def generate(self):
        mobile = self.user[1]
        total_income = 0
        total_expenses = 0
        expense_count = 0
        category_totals = {}

        for category in categories:
            category_totals[category] = 0

        for record in read_file(INCOME_FILE):
            if len(record) >= 4 and record[1] == mobile:
                if get_month(record[2]) == self.month:
                    total_income += float(record[3])

        for record in read_file(EXPENSE_FILE):
         if len(record) >= 6 and record[1] == mobile:
            if get_month(record[2]) == self.month:
                    amount = float(record[4])
                    total_expenses += amount
                    expense_count += 1
                    category_totals[record[3]] = (category_totals.get(record[3], 0) + amount)

        average_expense = (total_expenses /expense_count if expense_count > 0 else 0)
        budget = get_budget(mobile, self.month)
        balance = total_income - total_expenses
        remaining_budget = budget - total_expenses
        percentage = (total_expenses / budget * 100 if budget > 0 else 0)
        report_date = datetime.now().strftime("%d-%m-%Y")

        print("\n Monthly Financial Report")
        print("Report Date:", report_date)
        print("Name:", self.user[0])
        print("Mobile:", mobile)
        print("Email:", self.user[2] if len(self.user) > 2 else "")
        print("Month:", self.month)
        print("Total Income:", round(total_income, 2))
        print("Total Expenses:", round(total_expenses, 2))
        print("Average Expense:", round(average_expense, 2))
        print("Available Balance:", round(balance, 2))
        print("Monthly Budget:", round(budget, 2))
        print("Remaining Budget:", round(remaining_budget, 2))
        print("Budget Utilization:", round(percentage, 2), "%")

        print("\n CATEGORY-WISE EXPENSES")
        for category, amount in category_totals.items():
            print(category, ":", round(amount, 2))

        expense_records = [record for record in read_file(EXPENSE_FILE)if len(record) >= 6 and record[1] == mobile and get_month(record[2]) == self.month]
        if expense_records:
            highest = max(expense_records,key=lambda item: float(item[4]))
            lowest = min(expense_records,key=lambda item: float(item[4]))
            highest_category = max(category_totals,key=category_totals.get)
            print("\n Highest Expense:", highest[4], "-", highest[3])
            print("Lowest Expense:", lowest[4], "-", lowest[3])
            print("Highest Spending Category:", highest_category)

        else:
            print("\nNo expense records for this month.")
        if budget > 0 and percentage >= 80:
            print("WARNING: You have used 80% or more of your budget.")
        elif budget > 0:
            print("You are within your budget.")
        else:
            print("Set a monthly budget to view budget status.")

        report_record = [mobile,self.month,str(round(total_income, 2)),str(round(total_expenses, 2)),str(round(balance, 2))]
        save_file(REPORT_FILE, report_record)

def monthly_report(user):
    month = get_report_month()
    report = ReportGenerator(user, month)
    report.generate()
