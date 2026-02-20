

def main():
    expense_req = "Y"
    while expense_req == "Y":
        date = get_date()
        amount = get_amount()
        category = get_category()
        description = get_description()
        print_to_csv(date, amount, category, description)
        print("Your expenses have now been recorded in the expense tracker")
        expense_req = input("Would you like to enter another expense? Y/N")
    
print("The program has now closed, thank you for adding your expenses.")




def get_date():                                 #getting and cleaning date data 
    from datetime import datetime
    while True:
        date_input = input("Please enter the date of the expense in MM/DD/YYYY format:")

        if not date_input.strip():
            print("Please input a date.")

        else:
            try:
                date = datetime.strptime(date_input,"%m/%d/%Y")
                break
            except ValueError:
                print("Invalid date format. Please input in the format MM/DD/YYY.")

    return date




def get_amount():                                #getting and cleaning amount data
    while True:
        amount = input("Please enter the amount of the expense with no commas or dollar signs:")
        if not amount.strip():
            print("Please input an amount.")

        else:
            try: 
                amount = round(float(amount),2)
                if amount < 0:
                    print("Please enter a positive expense.")
                    continue

                break
            
            except ValueError:
                print("This is not an acceptable expense format. Please ensure the expense is not negative and the input does not contain a dollar sign")
    
    return amount



    

def get_category():                             #getting and cleaning category data
    while True:
        category = input("Please enter the category of the expense:")

        if not category.strip():
            print("Please input a valid category.")
        
        else:
            break

    return category



    

def get_description():                      #getting and cleaning description data
    while True:
        description = input("Please enter the description of the expense:")
        
        if not description.strip():
            print("Please input a valid description.")

        else:
            break

    return description



def print_to_csv(date,amount,category,description):     #adding new expense to expense report
    with open("expense_tracker.csv","a") as infile:
        infile.write(f"{date.strftime("%m/%d/%Y")},{amount:.2f},{category},{description} \n")



    
main()