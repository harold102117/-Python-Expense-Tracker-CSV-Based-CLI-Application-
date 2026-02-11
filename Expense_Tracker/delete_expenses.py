import csv
from storage import FILE_NAME


def delete_expense():
    try:
        with open(FILE_NAME, mode= "r") as file:
            reader = list(csv.reader(file))
        
        if not reader:
            print("No expenses recodred!")
            return
        
        print("=== ALL EXPENSES ===")
        for i, row in enumerate(reader, start=1):
            if len(row) == 4:
                print(f"{i}. DATE: {row[0]}, CATEGORY: {row[1]}, DESCRIPTION: {row[2]}, AMOUNT: {row[3]} ")
            else:
                print(f"{i}. Corrupted row")
        

        try:
            choice = int(input("Enter a row number: "))
            
            if choice < 1 or choice > len(reader):
                print("Invalid Choice!")
                return
        except ValueError:
            print("Enter a number!")
            return

        
        deleted = reader.pop(choice -1)

        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(reader)
        
        print(f"Deleted Exxpensses {deleted}")
    except FileNotFoundError:
        print("No expenses recorded yet!")

