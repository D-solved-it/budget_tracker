#Dimitri Davis
#tracker.py
import data

def add_expense():
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    data.categories.append(category)
    data.amounts.append(amount)
    data.descriptions.append(description)
    print("Expense added!\n")


def view_all_expenses():
    print("\nAll Expenses:")
    for i in range(len(data.categories)):
        print(f"{i+1}. {data.categories[i]} - ${data.amounts[i]:.2f} - {data.descriptions[i]}")
    print()


def view_summary():
    total = sum(data.amounts)
    count = len(data.amounts)
    average = total / count if count > 0 else 0

    # Find most frequent category
    most_frequent = max(set(data.categories), key=data.categories.count)

    print("\n--- Summary Report ---")
    print(f"Total Spent: ${total:.2f}")
    print(f"Number of Expenses: {count}")
    print(f"Average Amount: ${average:.2f}")
    print(f"Most Frequent Category: {most_frequent}")
    print()

   # I fixed the "Import data" problem I was having at office hours code runs smooth now.-Dimitri D.