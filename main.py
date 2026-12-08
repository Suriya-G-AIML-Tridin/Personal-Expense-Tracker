from user import start_application;
from expense_tracker import ExpenseTracker;
def main():
    print("PERSONALEXPENSETRACKER");
    while True:
        user = start_application()

        if user is None:
            print("Thank you for using the application.")
            break

        tracker = ExpenseTracker(user)
        result = tracker.run()

        if result == "exit":
            break


if __name__ == "__main__":
    main()
