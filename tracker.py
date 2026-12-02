
# Project: Expense Tracker - Installment 6
# Author: Kier Justine Baldomero
# Description: A menu-driven expense tracker using functions and expense records.


def print_banner():
    """Display the program banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("   Know where your money goes.")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Display the program footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Kier Justine Baldomero  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message based on the expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for expense details and add a record to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print("  " + size_message(amount))


def show_expenses(expenses):
    """Display all recorded expenses."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        for i, expense in enumerate(expenses, start=1):
            print(
                f"  {i}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']}"
            )


def show_total(expenses, tax_percent, budget):
    """Calculate and display the expense summary and budget verdict."""
    subtotal = 0
    count = 0

    for expense in expenses:
        subtotal = subtotal + expense["amount"]
        count = count + 1

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f"  Expenses:    {count}")
    print(f"  Subtotal:    ${subtotal}")
    print(f"  Tax ({tax_percent}%): ${tax}")
    print(f"  Grand total: ${total}")

    if total > budget:
        excess = total - budget
        print(f"  Over budget by ${excess}!")
    elif total > (budget * 0.90):
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print_footer(name)
            break

        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
