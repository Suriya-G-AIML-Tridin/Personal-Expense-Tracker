from datetime import datetime
def get_date():
    while True:
        date = input("Enter date (DD-MM-YYYY): ").strip()
        try:
            parsed = datetime.strptime(date, "%d-%m-%Y")
            return parsed.strftime("%d-%m-%Y")
        except ValueError:
            print("Invalid date, enter the date as DD-MM-YYYY using -")

def get_month(date):
    date_object = datetime.strptime(date, "%d-%m-%Y")
    return date_object.strftime("%m-%Y")

def get_report_month():
    while True:
        month = input("Enter month (MM-YYYY): ").strip()
        try:
            parsed = datetime.strptime(month, "%m-%Y")
            return parsed.strftime("%m-%Y")
        except ValueError:
            print("Invalid month.")
