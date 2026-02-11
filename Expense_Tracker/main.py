from add_expenses import add_expense
from view_expenses import view_expense, search_expense
from delete_expenses import delete_expense

def main():
    while True:
        print("\n ==== WELCOME TO EXPENSES TRACKER ====")
        print("Choose a method you want to perform from (1-5)!")
        print("1. Add Expenses!")
        print("2. View Expenses!")
        print("3. Search Expenses!")
        print("4. Delete Expenses!")
        print("5. Exit!")

        try:
            choice = int(input("Enter option you want to perform (1-5): "))
        except ValueError:
            print("Invalid input. Please enter a number!")
            continue
        
        if choice == 1:
            print("You want to add expenses!")
            add_expense()

        elif choice == 2:
            print("You want to view expenses!")
            view_expense()

        elif choice == 3:
            print("You want to search expenses!")
            search_expense()
        
        elif choice == 4:
            print("You want to delete expenses!")
            delete_expense()
        
        elif choice == 5:
            print("Exiting Goodbye!")
            break

        else:
            print("Invalid input. Enter correct choice")
            

if __name__ == "__main__":
    main()
