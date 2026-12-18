# EXPENSE TRACKER - INSTALLMENT 6
# Author : Harvey Sanico
# A simple personal expense tracker program.
 
def print_banner():
    """Display the program banner."""
    print("...  (banner)  ...")


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Display the goodbye message and footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Harvey Sanico | Installment 6")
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
    """Add a new expense record to the list."""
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
    """Display all expenses in the list."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.1f}")
            number += 1


def show_total(expenses, tax_percent, budget):
    """Calculate and display the expense summary."""
    subtotal = 0
    count = len(expenses)

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax
    remaining = budget - grand_total

    print(f"  Expenses:     {count}")
    print(f"  Subtotal:     ${subtotal:.1f}")
    print(f"  Tax ({tax_percent:.1f}%): ${tax:.1f}")
    print(f"  Grand total:  ${grand_total:.1f}")

    if remaining < 0:
        print(f"Over budget by ${abs(remaining):.1f}!")
    elif budget > 0 and grand_total > budget * 0.90:
        print(f"Careful: only ${remaining:.1f} left.")
    else:
        print(f"Within budget. ${remaining:.1f} left.")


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
            print("Please choose 1, 2, 3 or 4.")


main()





