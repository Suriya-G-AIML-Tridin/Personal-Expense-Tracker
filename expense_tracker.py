from income import add_income, display_income
from expense import (add_expense,display_expenses,filter_transactions,filter_by_date,get_expenses)
from transaction import (display_all_transactions,search_transaction,update_transaction,delete_transaction)
from budget import set_monthly_budget, show_budget_status
from reports import monthly_report
from user import view_profile
from calculations import apply_discount, apply_tax
from tax import show_gst_details
class ExpenseTracker:
    def __init__(self, user):
        self.user = user
        self.mobile = user[1]

    def run(self):
        while True:
            print("\n Personal Expense Tracker")
            print("1.mainmenu")
            print("2.Add income")
            print("3.Add expense")
            choice = input("Enter your choice: ").strip()
            if choice == "1":
                break
            elif choice == "2":
                add_income(self.mobile)
            elif choice == "3":
                add_expense(self.mobile)
            else:
                print("Invalid choice. Please select 1, 2, or 3.")
        while True:
            print("\n Personal Expense Tracker")
            print("1. View User Profile")
            print("2. Add Income")
            print("3. Add Expense")
            print("4. View All Income Records")
            print("5. View All Expense Records")
            print("6. View All Transactions")
            print("7. Search Transaction")
            print("8. Filter by Category and Type")
            print("9. Filter by Date")
            print("10. Update Transaction")
            print("11. Delete Transaction")
            print("12. Set and Update Monthly Budget")
            print("13. View Budget Status")
            print("14. Generate Monthly Report")
            print("15. Apply 10% Discount")
            print("16. Calculate 5% Tax")
            print("17. GST Calculation")
            print("18. Logout")
            print("19. Exit")
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                view_profile(self.user)
            elif choice == "2":
                add_income(self.mobile)
            elif choice == "3":
                add_expense(self.mobile)
            elif choice == "4":
                display_income(self.mobile)
            elif choice == "5":
                display_expenses(self.mobile)
            elif choice == "6":
                display_all_transactions(self.mobile)
            elif choice == "7":
                search_transaction(self.mobile)
            elif choice == "8":
                filter_transactions(self.mobile)
            elif choice == "9":
                filter_by_date(self.mobile)
            elif choice == "10":
                update_transaction(self.mobile)
            elif choice == "11":
                delete_transaction(self.mobile)
            elif choice == "12":
                set_monthly_budget(self.mobile)
            elif choice == "13":
                show_budget_status(self.mobile)
            elif choice == "14":
                monthly_report(self.user)
            elif choice == "15":
                records = get_expenses(self.mobile)
                amounts = [float(record[4])for record in records]
                discounted = apply_discount(amounts)
                print("\nExpenses After10% Discount:")
                if discounted:
                    for amount in discounted:
                        print("Rs.", round(amount, 2))
                else:
                    print("No expense records found.")

            elif choice == "16":
                records = get_expenses(self.mobile)
                amounts = [float(record[4])for record in records]
                taxed = apply_tax(amounts)
                print("\nExpenses After5% Tax:")

                if taxed:
                    for amount in taxed:
                        print("Rs.", round(amount, 2))
                else:
                    print("No expense records found.")

            elif choice == "17":
                show_gst_details(self.mobile)
            elif choice == "18":
                print("Logged out.")
                return "logout"
            elif choice == "19":
                print("Thank you for using Personal Expense Tracker.")
                return "exit"
            else:
                print("Invalid choice. Please select 1 to 19.")
