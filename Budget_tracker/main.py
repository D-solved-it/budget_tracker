#Dimitri Davis
# main.py
import tracker

def main():
    while True:
        print("Welcome to Budget Tracker!")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. View All Expenses")
        print("4. Exit")
        
        choice = input("Enter choice: ")

        if choice == "1":
            tracker.add_expense()
        elif choice == "2":
            tracker.view_summary()
        elif choice == "3":
            tracker.view_all_expenses()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
