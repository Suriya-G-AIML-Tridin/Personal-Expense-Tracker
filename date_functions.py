from datetime import datetime;
def get_date():
    while True:
        date = input("Enter date (DD-MM-YYYY): ").strip()

        try:
            datetime.strptime(date, "%d-%m-%Y")
            return date

        except ValueError:
            print("Invalid date,enter the date using -")


def get_month(date):
    date_object = datetime.strptime(date, "%d-%m-%Y")
    return date_object.strftime("%m-%Y")


def get_report_month():
    while True:
        month = input("Enter month (MM-YYYY): ").strip()

        try:
            datetime.strptime(month, "%m-%Y")
            return month

        except ValueError:
            print("Invalid month.")
