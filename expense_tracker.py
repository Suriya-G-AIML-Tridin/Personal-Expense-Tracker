from income import add_income, display_income
from expense import (add_expense,display_expenses,filter_transactions,filter_by_date)
from transaction import (display_all_transactions,search_transaction,update_transaction,delete_transaction)
from budget import set_monthly_budget, show_budget_status
from reports import monthly_report
from user import view_profile
class ExpenseTracker:

    def __init__(self, user):
        self.user = user
        self.mobile = user[1]

    def run(self):
        while True:
            print("\nPersonal Expense Tracker")
            print("1 Main Menu")
            print("2 Add income")
            print("3 Add expense")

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
            print("\nPERSONAL EXPENSE TRACKER")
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
            print("15. Logout")
            print("16. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                view_profile(self.user);
            elif choice == "2":
                add_income(self.mobile);
            elif choice == "3":
                add_expense(self.mobile);
            elif choice == "4":
                display_income(self.mobile);
            elif choice == "5":
                display_expenses(self.mobile);
            elif choice == "6":
                display_all_transactions(self.mobile);
            elif choice == "7":
                search_transaction(self.mobile);
            elif choice == "8":
                filter_transactions(self.mobile);
            elif choice == "9":
                filter_by_date(self.mobile);
            elif choice == "10":
                update_transaction(self.mobile);
            elif choice == "11":
                delete_transaction(self.mobile);
            elif choice == "12":
                set_monthly_budget(self.mobile);
            elif choice == "13":
                show_budget_status(self.mobile);
            elif choice == "14":
                monthly_report(self.user);
            elif choice == "15":
                print("Logged out.")
                return "logout"
            
            elif choice == "16":
                print("Thank you for using Personal Expense Tracker.")
                return "exit"
            
            else:
                print("Invalid choice. Please select 1 to 16.")
