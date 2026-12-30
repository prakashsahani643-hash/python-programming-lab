"""Personal Expense Tracker. Run with Python 3.9+ using python expense_tracker.py."""

import re
import sqlite3
from datetime import date
from pathlib import Path

# Keep personal records outside the public project directory.
DATABASE = Path.home() / "bca_expenses.sqlite3"


def parse_amount(text):
    """Convert rupees to integer paise without floating-point rounding."""
    if not re.fullmatch(r"[0-9]{1,9}(?:\.[0-9]{1,2})?", text):
        raise ValueError("Use up to 9 digits and 2 decimal places, e.g. 125.50.")
    whole, _, fraction = text.partition(".")
    paise = int(whole) * 100 + int(fraction.ljust(2, "0"))
    if paise == 0:
        raise ValueError("Amount must be positive.")
    return paise


def money(paise):
    return f"Rs. {paise // 100:,}.{paise % 100:02d}"


def add_expense(db):
    day = input("Date (YYYY-MM-DD, Enter for today): ").strip()
    day = date.fromisoformat(day) if day else date.today()
    category = input("Category: ").strip().title()
    if not category:
        raise ValueError("Category is required.")
    amount = parse_amount(input("Amount in rupees: ").strip())
    note = input("Note (optional): ").strip()
    with db:
        db.execute("INSERT INTO expenses VALUES (?, ?, ?, ?)",
                   (day.isoformat(), category, amount, note))
    print("Saved", money(amount))


def monthly_report(db):
    month = input("Month (YYYY-MM, Enter for current month): ").strip()
    month = month or date.today().isoformat()[:7]
    if not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", month):
        raise ValueError("Use YYYY-MM, e.g. 2026-12.")
    rows = db.execute(
        "SELECT day, category, paise, note FROM expenses "
        "WHERE day LIKE ? ORDER BY day, rowid", (month + "-%",)
    )
    totals = {}
    print(f"\nExpenses for {month}")
    for day, category, amount, note in rows:
        print(f"{day}  {category:<16} {money(amount):>18}  {note}")
        totals[category] = totals.get(category, 0) + amount
    if not totals:
        print("No expenses recorded.")
        return
    print("\nBy category")
    for category, amount in sorted(totals.items()):
        print(f"{category:<16} {money(amount):>18}")
    print("Monthly total:", money(sum(totals.values())))


def main():
    db = sqlite3.connect(DATABASE)
    try:
        db.execute("CREATE TABLE IF NOT EXISTS expenses "
                   "(day TEXT, category TEXT, paise INTEGER, note TEXT)")
        while True:
            choice = input("\n1. Add expense   2. Monthly report   3. Exit\nChoose: ").strip()
            try:
                if choice == "1":
                    add_expense(db)
                elif choice == "2":
                    monthly_report(db)
                elif choice == "3":
                    return
                else:
                    print("Choose 1, 2 or 3.")
            except ValueError as error:
                print("Invalid entry:", error)
    finally:
        db.close()


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nExiting.")
    except sqlite3.Error as error:
        raise SystemExit(f"Database error: {error}")
