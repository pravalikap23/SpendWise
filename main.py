# SpendWise - Financial Calculation Engine
from datetime import datetime

# Calculate the remaining balance
def calculate_balance(income, expenses):
    balance = income - expenses
    return balance

# Get valid financial amounts
def get_valid_amount(prompt):

    while True:
        try:
            amount = float(input(prompt))

            if amount >= 0:
                return amount
            else:
                print("Amount cannot be negative. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a number.")

# Get a valid transaction date
def get_valid_date():

    while True:
        date_input = input("Enter transaction date (DD/MM/YYYY): ")

        try:
            transaction_date = datetime.strptime(date_input, "%d/%m/%Y")
            return transaction_date.strftime("%d/%m/%Y")

        except ValueError:
            print("Invalid date. Please use DD/MM/YYYY.")


# Get the user's name
name = input("What is your name? ")

# Get monthly income
monthly_income = get_valid_amount("Enter your monthly income: £")

# Store expenses
expenses = []

print("\n===== ADD YOUR EXPENSES =====")
print("Enter your own expense names, amounts and dates.")
print("Type 'done' when you have finished.")

# Allow the user to add expenses
while True:

    expense_name = input("\nEnter expense name (or 'done'): ")

    if expense_name.lower() == "done":
        break

    if expense_name.strip() == "":
        print("Expense name cannot be empty.")
        continue

    expense_amount = get_valid_amount("Enter expense amount: £")

    transaction_date = get_valid_date()

    expense = {
        "name": expense_name,
        "amount": expense_amount,
        "date": transaction_date
    }

    expenses.append(expense)

    print("Expense added successfully!")

# Calculate total expenses
total_expenses = 0

for expense in expenses:
    total_expenses += expense["amount"]

# Calculate remaining balance
remaining_balance = calculate_balance(monthly_income, total_expenses)

# Display financial information
print("\n===== SPENDWISE =====")

print(f"Hello, {name}!")
print(f"\nMonthly income: £{monthly_income:.2f}")

print("\nYour expenses:")

if expenses:

    for expense in expenses:
        print(
            f"{expense['date']} | "
            f"{expense['name']} | "
            f"£{expense['amount']:.2f}"
        )

else:
    print("No expenses added.")

print(f"\nTotal expenses: £{total_expenses:.2f}")
print(f"Remaining balance: £{remaining_balance:.2f}")