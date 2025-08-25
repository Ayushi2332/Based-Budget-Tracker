import os

#Simple structure: Each transaction is stored as a dictionary in a list#

transactions = []
filename = "transactions.txt"


def load_transactions():
    """Load existing transactions from file."""
    if not os.path.exists(filename):
        return
    with open(filename, "r") as file:
        for line in file:
            parts = line.strip().split("|")
            if len(parts) >= 3:
                t_type, amount, category = parts[:3]
                notes = parts[3] if len(parts) > 3 else ""
                transactions.append({
                    "type": t_type,
                    "amount": float(amount),
                    "category": category,
                    "notes": notes
                })


def save_transactions():
    """Save all transactions to file."""
    with open(filename, "w") as file:
        for t in transactions:
            file.write(f"{t['type']}|{t['amount']}|{t['category']}|{t['notes']}\n")


def add_transaction():
    """Add income or expense transaction."""
    t_type = input("Enter type (income/expense): ").lower()
    amount = input("Enter amount: ")
    category = input("Enter category: ")
    notes = input("Enter notes (optional): ")

    try:
        amount = float(amount)
    except ValueError:
        print("Invalid amount! Must be a number.")
        return

    transactions.append({"type": t_type, "amount": amount, "category": category, "notes": notes})
    print("Transaction added!")


def list_transactions():
    """List all transactions."""
    if not transactions:
        print("No transactions yet.")
        return
    for i, t in enumerate(transactions, 1):
        print(f"{i}. {t['type']} | {t['amount']} | {t['category']} | {t['notes']}")


def filter_transactions():
    """Filter by type or category."""
    f_type = input("Filter by type (income/expense or leave blank): ").lower()
    f_cat = input("Filter by category (or leave blank): ").lower()

    filtered = [
        t for t in transactions
        if (not f_type or t["type"] == f_type) and (not f_cat or t["category"].lower() == f_cat)
    ]

    if not filtered:
        print("No matching transactions.")
    else:
        for i, t in enumerate(filtered, 1):
            print(f"{i}. {t['type']} | {t['amount']} | {t['category']} | {t['notes']}")


def view_summary():
    """Show income, expense, and balance."""
    income = sum(t["amount"] for t in transactions if t["type"] == "income")
    expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance = income - expense
    print(f"\nSummary:\nIncome: {income}\nExpense: {expense}\nBalance: {balance}")


def main():
    load_transactions()

    while True:
        print("\n--- Budget Tracker ---")
        print("1. Add Transaction")
        print("2. List Transactions")
        print("3. Filter Transactions")
        print("4. View Summary")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_transaction()
        elif choice == "2":
            list_transactions()
        elif choice == "3":
            filter_transactions()
        elif choice == "4":
            view_summary()
        elif choice == "5":
            save_transactions()
            print("Saved and exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
