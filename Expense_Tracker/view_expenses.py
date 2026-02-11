import csv
from storage import FILE_NAME

def view_expense():
    try:
        with open(FILE_NAME, mode= "r") as file:
            reader = list(csv.reader(file))

            has_data = False
            print("\n=== ALL EXPENSES ===")
            for i, row in enumerate(reader, start= 1):
                if len(row) < 4:
                    continue

                has_data = True
                print(f"{i}. Date: {row[0]}, Category: {row[1]}, Description: {row[2]}, Amount: {row[3]}")
            
            if not has_data:
                print("No data expenses!")
    except FileNotFoundError:
        print("No file of expenses.")


def search_expense():
    keyword = input("Enter a keyword (date,category, amount, and description): ")
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)

            found = False
            for row in reader:
                if keyword in row[0] or keyword in row[1] or keyword in row[2] or keyword in row[3]:
                    print(f"Date: {row[0]}, category: {row[1]}, Desceiption: {row[2]}, Amount: {row[3]}")
                    found = True
            if not found:
                print("No matching expenses!")
    except FileNotFoundError:
        print("No data of expenses yet!")
        
