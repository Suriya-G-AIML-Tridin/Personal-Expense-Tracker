def calculate_total(*amounts):
    return sum(amounts)
def calculate_remaining_budget(budget, total_expense):
    return budget - total_expense
def calculate_average(amounts):
    if not amounts:
        return 0
    return sum(amounts) / len(amounts)

discount = lambda amount: amount * 0.90
tax = lambda amount: amount * 1.05
def apply_discount(amounts):
    return list(map(discount, amounts))
def apply_tax(amounts):
    return list(map(tax, amounts))
