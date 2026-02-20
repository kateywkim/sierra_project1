import csv
from datetime import datetime


with open ('expenses_messy.csv', 'r') as file:
    reader = csv.reader(file)
    heder = next(reader)

    for expense in reader:
        # errors in file -> missing info
        # alphabet letters instead of float values
        # change date column to date dataype instead of integer
        date_string = expense[0]
        if not date_string.strip():
            print ("No date available")
        else:
            date = None
            try:
                date = datetime.strptime(date_string, '%m,/%d,%Y')
            except ValueError:
                pass 

# total spending amount
def aggregate(expenses):
    totals = {'total':0,'by category':{}}

    for expense in dictionary:
        exp_amount = float(expense['amount'])
        total_amt += exp_amount
    print(f'The total spending expense is {total_amt}')

#amount by category



   
# date_formats = ['%Y-%m-%d', '%m/%d%Y','%d/%m/%Y','%Y/%m%d','%m-%d-%Y','%d-%m-%Y']
# for date_format in date_formats: 
#     try:  
#         date = datetime.strptime(date_string.strip(), date_format)
#     except ValueError:
#         continue
# print (date)


    # amt = expense [1]
    # category = expense[2]
    # description = expense[3]

    # amount = expense[1]
    # if expense[1] == 

# date = 
# amount = float()
# if amount != float:
#     print (this error )
