from datetime import datetime
from income import get_income_records
GST_THRESHOLD = 2000000    
GST_RATE = 18              
def get_year():
    while True:
        text = input("Enter year (YYYY): ").strip()
        if text.isascii() and text.isdigit() and len(text) == 4:
            return int(text)
        print("Invalid year.")

def get_yearly_income(mobile, year):
    total = 0
    for record in get_income_records(mobile):
        try:
            date = datetime.strptime(record[2], "%d-%m-%Y")
            if date.year == year:
                total += float(record[3])
        except (ValueError, IndexError):
            continue
    return total

def calculate_gst(income, threshold = GST_THRESHOLD, rate= GST_RATE):
    taxable_amount = max(income - threshold,0)
    gst_amount = taxable_amount * rate / 100
    return taxable_amount, gst_amount

def show_gst_details(mobile):
    year = get_year()
    income = get_yearly_income(mobile, year)
    if income <= 0:
        print("No income records found for", year)
        return
    taxable_amount, gst_amount = calculate_gst(income)

    print("\n GSTDetails -", year)
    print("Total Yearly Income:", round(income, 2))
    print("GST Limit (Threshold):", GST_THRESHOLD)
    print("GST Rate:", GST_RATE, "%")

    if income > GST_THRESHOLD:
        print("Income Above Limit:", round(taxable_amount, 2))
        print("GST To Pay:", round(gst_amount, 2))
        print("Income After GST:", round(income - gst_amount, 2))
        print("GST APPLIES: Your income is above the GST limit.")
    elif income == GST_THRESHOLD:
        print("GST To Pay: 0.0")
        print("WARNING: You are exactly at the GST limit.")
        print("Any more income will be charged GST.")
    elif income >= GST_THRESHOLD * 0.80:
        remaining = GST_THRESHOLD - income
        print("GST To Pay: 0.0")
        print("WARNING: You are close to the GST limit.")
        print("Amount left before GST applies:", round(remaining, 2))
    else:
        print("GST To Pay: 0.0")
        print("No GST. Your income is below the GST limit.")