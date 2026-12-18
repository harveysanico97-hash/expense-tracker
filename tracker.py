# EXPENSE TRACKER - INSTALLMENT 7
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
    print("Made by: Harvey Sanico | Installment 7")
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
    """Display all expenses in the list."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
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
    print(f"  Subtotal:     ${subtotal:.2f}")
    print(f"  Tax ({tax_percent:.1f}%): ${tax:.2f}")
    print(f"  Grand total:  ${grand_total:.2f}")


    if remaining < 0:
        print(f"Over budget by ${abs(remaining):.2f}!")
    elif budget > 0 and grand_total > budget * 0.90:
        print(f"Careful: only ${remaining:.2f} left.")
    else:
        print(f"Within budget. ${remaining:.2f} left.")


def load_expenses():
    """Load saved expenses from expenses.csv."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                item, amount, category = line.split(",")

                expense = {
                    "item": item,
                    "amount": float(amount),
                    "category": category
                }

                expenses.append(expense)

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expense records to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(
                f"{expense['item']},{expense['amount']},{expense['category']}\n"
            )



def ask_number(prompt):
    """Ask until the user types a number.
    Return it as a float."""
    while True:
        try:
            number = float(input(prompt).strip())
            return number
        except ValueError:
            print("Please enter a number, e.g. 4.50")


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
            print("Please choose 1, 2, 3 or 4.")


main()





