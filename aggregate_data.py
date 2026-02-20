
def get_data(file = 'expense_tracker.csv'):
    import csv
    infile = open(file,'r')
    expense_dict = list(csv.DictReader(infile))
    infile.close()
    return expense_dict

def aggregate_data(expense_dict):
    expense_total = 0.0
    category_totals = {}

    for e in expense_dict:
        category = e['category'].strip()
        exp_amt = float(e['amount'])
        expense_total += exp_amt
        category_totals[category] = expense_dict.get(category,0.0) + exp_amt
    return expense_total, category_totals