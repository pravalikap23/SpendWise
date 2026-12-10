# SpendWise - Financial Calculation Engine
from datetime import datetime

# Calculate the remaining balance
def calculate_balance(income, expenses):
    return income - expenses

# Get valid financial amounts
def get_valid_amount(prompt):

    while True:
        try:
            amount = float(input(prompt))

            if amount >= 0:
                return amount
            else:
                print("Amount cannot be negative.")

        except ValueError:
            print("Invalid input. Please enter a number.")

# Get a valid transaction date
def get_valid_date():

    while True:
        date_input = input("Enter transaction date (DD/MM/YYYY): ")

        try:
            transaction_date = datetime.strptime(
                date_input, "%d/%m/%Y"
            )
            return transaction_date

        except ValueError:
            print("Invalid date. Please use DD/MM/YYYY.")

# Get a valid month and year
def get_valid_month():

    while True:
        month_input = input(
            "\nWhich month would you like to view? (MM/YYYY): "
        )

        try:
            selected_month = datetime.strptime(
                month_input, "%m/%Y"
            )
            return selected_month.month, selected_month.year

        except ValueError:
            print("Invalid month. Please use MM/YYYY.")


# Get the user's name
name = input("What is your name? ")

# Store income sources
income_sources = []

print("\n===== ADD YOUR INCOME =====")
print("Enter your own income source names and amounts.")
print("Type 'done' when you have finished.")
print("You can skip this step if you don't want to add income yet.")

# Allow the user to add income sources
while True:

    income_name = input("\nEnter income source (or 'done'): ")

    if income_name.lower() == "done":
        break

    if income_name.strip() == "":
        print("Income source cannot be empty.")
        continue

    income_amount = get_valid_amount("Enter income amount: £")

    income = {
        "name": income_name,
        "amount": income_amount
    }

    income_sources.append(income)

    print("Income added successfully!")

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

    expense_amount = get_valid_amount(
        "Enter expense amount: £"
    )

    transaction_date = get_valid_date()

    expense = {
        "name": expense_name,
        "amount": expense_amount,
        "date": transaction_date
    }

    expenses.append(expense)

    print("Expense added successfully!")

# Calculate total income
total_income = sum(
    income["amount"] for income in income_sources
)

# Calculate total expenses
total_expenses = sum(
    expense["amount"] for expense in expenses
)

# Display income sources
print("\n===== YOUR INCOME =====")

if income_sources:

    for income in income_sources:
        print(
            f"{income['name']}: £{income['amount']:.2f}"
        )

    print(f"\nTotal income: £{total_income:.2f}")

else:
    print("No income sources added yet.")


# Display expenses
print("\n===== YOUR EXPENSES =====")

if expenses:

    for expense in expenses:
        print(
            f"{expense['date'].strftime('%d/%m/%Y')} | "
            f"{expense['name']} | "
            f"£{expense['amount']:.2f}"
        )

    print(f"\nTotal expenses: £{total_expenses:.2f}")

else:
    print("No expenses added yet.")


# Calculate and display remaining balance
print("\n===== SPENDWISE FINANCIAL SUMMARY =====")

if income_sources:

    remaining_balance = calculate_balance(
        total_income, total_expenses
    )

    print(f"Total income: £{total_income:.2f}")
    print(f"Total expenses: £{total_expenses:.2f}")
    print(f"Remaining balance: £{remaining_balance:.2f}")

else:
    print("Your balance is unavailable until you add income.")
    print("You can add your income later.")


# Display all transactions
print("\n===== ALL SPENDWISE TRANSACTIONS =====")

if expenses:

    for expense in expenses:
        print(
            f"{expense['date'].strftime('%d/%m/%Y')} | "
            f"{expense['name']} | "
            f"£{expense['amount']:.2f}"
        )

else:
    print("No transactions recorded.")

# Ask which month the user wants to review
selected_month, selected_year = get_valid_month()


# Find transactions belonging to the selected month
monthly_transactions = []

for expense in expenses:

    if (
        expense["date"].month == selected_month
        and expense["date"].year == selected_year
    ):
        monthly_transactions.append(expense)


# Calculate monthly spending
monthly_total = sum(
    expense["amount"] for expense in monthly_transactions
)

# Display monthly summary
print("\n===== MONTHLY EXPENSE SUMMARY =====")

print(f"Month: {selected_month:02d}/{selected_year}")

if monthly_transactions:

    for expense in monthly_transactions:
        print(
            f"{expense['date'].strftime('%d/%m/%Y')} | "
            f"{expense['name']} | "
            f"£{expense['amount']:.2f}"
        )

else:
    print("No expenses recorded for this month.")

print(f"\nTotal spending for this month: £{monthly_total:.2f}")