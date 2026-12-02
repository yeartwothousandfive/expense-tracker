
# Project: Expense Tracker - Installment 7
# Author: Kier Justine Baldomero
# Description: A menu-driven expense tracker that saves and loads expenses.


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
    print("Made by: Kier Justine Baldomero  |  Installment 7")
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


def ask_number(prompt):
    """Ask until the user enters a valid number."""
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from the CSV file."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                parts = line.split(",")

                expense = {
                    "item": parts[0],
                    "amount": float(parts[1]),
                    "category": parts[2]
                }

                expenses.append(expense)

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expenses into the CSV file."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(
                f"{expense['item']},"
                f"{expense['amount']},"
                f"{expense['category']}\n"
            )


def add_expense(expenses):
    """Ask for expense details, save the record and display its message."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    save_expenses(expenses)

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
                f"${expense['amount']:.2f}"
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

    print(f"  Expenses:     {count}")
    print(f"  Subtotal:     ${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%): ${tax:.2f}")
    print(f"  Grand total:  ${total:.2f}")

    if total > budget:
        excess = total - budget
        print(f"  Over budget by ${excess:.2f}!")
    elif total > (budget * 0.90):
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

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
