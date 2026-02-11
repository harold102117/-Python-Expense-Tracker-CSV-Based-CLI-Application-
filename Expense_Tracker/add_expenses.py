import csv
from storage import FILE_NAME
from datetime import datetime

def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter expenses category: ")
    desc = input("Enter expenses description: ")

    try:
        amount = float(input("Enter expenses amount: "))
    except ValueError:
        print("Invalid input. Please enter a number!")
        return
    
    #save to csv
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date,category,desc,amount])
        print("expenses added successfully!")