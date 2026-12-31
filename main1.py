
import json
import os

FILE_NAME = "expenses.json"


# Load expenses from file
def load_expenses():

    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        print("Error reading expense file.")
        return []


# Save expenses to file
def save_expenses(expenses):

    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense():

    expenses = load_expenses()

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("Expense added successfully!")


# View all expenses
def view_expenses():

    expenses = load_expenses()

    if len(expenses) == 0:
        print("No expenses found.")
        return

    for expense in expenses:

        print("\n----------------------")
        print("Amount:", expense["amount"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])


# Calculate total expenses
def total_expenses():

    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    print("Total Expenses:", total)


# Search expenses by category
def search_expense():

    expenses = load_expenses()

    category = input("Enter category to search: ").strip()

    found = [
        expense for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    if not found:
        print("No matching expenses found.")
        return

    for expense in found:
        print("\nAmount:", expense["amount"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])


# Main menu
def main():

    while True:

        print("\n===== PERSONAL EXPENSE TRACKER =====")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Search Expense")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            total_expenses()

        elif choice == "4":

            search_expense()

        elif choice == "5":

            print("Thank you for using Expense Tracker!")
            break

        else:

            print("Invalid choice. Please try again.")


# Start the application
if __name__ == "__main__":
    main()
    search_expense()
