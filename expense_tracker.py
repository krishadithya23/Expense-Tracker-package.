"""
Project 2: The Expense Tracker
DecodeLabs Industrial Training Kit — Python Programming (Batch 2026)

Goal
----
Create a script where users enter an expense amount (e.g. 100, 50, 20).
The program adds them up and displays the Total Spent.

Key Skill
---------
Math operations & the Accumulator Pattern:
    total = total + new_expense   (or, more Pythonic:  total += new_expense)

This program follows the IPO model taught in the training kit:
    Input   -> user enters an expense amount
    Process -> the amount is validated and added to a running total
    Output  -> the final total is displayed to the user

Quality Standard checklist (from the training deck):
    [x] Stability   : handles 5+ transactions in a single run
    [x] State       : `total` is initialized OUTSIDE the loop (see "The
                       Anatomy of State" — resetting it inside the loop
                       would discard the value on every iteration)
    [x] Defense     : invalid (non-numeric) input is caught with a
                       try/except ValueError instead of crashing
    [x] Control     : a sentinel value ('done'/'quit') gracefully breaks
                       the loop and prints the final total

Data is optionally persisted to a JSON file (expenses.json) so your
spending log survives between runs, since RAM is volatile (see
"The Volatile Trap" in the training deck).
"""

import json
import os
from datetime import datetime

# Path to the file used for persistence (Storage / Disk, not RAM)
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")

# Sentinel values that gracefully stop the input loop (see "The Kill Switch")
EXIT_COMMANDS = {"done", "quit", "exit", "q"}


def load_expenses():
    """Load the expense log from disk if it exists, otherwise start fresh.

    Each expense is stored as a dictionary, e.g.:
        {"amount": 100.0, "note": "Groceries", "timestamp": "2026-07-13 10:15:00"}
    """
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            print("Warning: could not read expenses.json, starting with an empty log.")
    return []


def save_expenses(expenses):
    """Persist the current expense log to disk (JSON serialization)."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=4)


def get_expense_input():
    """Prompt the user for a single expense amount.

    Returns:
        float  -> a valid expense amount
        None   -> the user chose to stop entering expenses
    Loops until valid input is given (Defensive Coding / Poka-Yoke).
    """
    while True:
        raw = input("Enter an expense amount (or type 'done' to finish): ").strip()

        if raw.lower() in EXIT_COMMANDS:
            return None

        try:
            amount = float(raw)  # int('100') + int('50') style transformation
        except ValueError:
            print("Invalid input. Please enter a number (e.g. 100, 50.50) or 'done'.\n")
            continue

        if amount < 0:
            print("Expense amount cannot be negative. Try again.\n")
            continue

        return amount


def track_expenses(expenses):
    """Run the core accumulator loop: Input -> Process -> Output."""
    # STATE: total is initialized OUTSIDE the loop so it accumulates
    # across iterations instead of being reset ("Iteration Amnesia").
    total = sum(item["amount"] for item in expenses)
    session_count = 0

    print("\n--- Expense Tracker ---")
    print("Enter each expense one at a time. Type 'done' when finished.\n")

    while True:  # The Logic Skeleton: continuous audit loop
        amount = get_expense_input()

        if amount is None:  # Sentinel value received -> kill switch
            break

        note = input("  Optional note (press Enter to skip): ").strip()

        # THE ACCUMULATOR PATTERN: State(new) = State(old) + Input
        total += amount
        session_count += 1

        expenses.append({
            "amount": round(amount, 2),
            "note": note or "N/A",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })

        print(f"  Added ${amount:,.2f}. Running total: ${total:,.2f}\n")

    # OUTPUT: decoupled display of the final, processed result
    print("\n----- SUMMARY -----")
    print(f"Transactions this session : {session_count}")
    print(f"FINAL TOTAL SPENT         : ${total:,.2f}")
    print("--------------------\n")

    return expenses


def view_expenses(expenses):
    """Print every recorded expense with a running total."""
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    print("\n----- EXPENSE LOG -----")
    running_total = 0
    for index, item in enumerate(expenses, start=1):
        running_total += item["amount"]
        print(f"{index}. ${item['amount']:,.2f}  |  {item['note']}  |  {item['timestamp']}")
    print("------------------------")
    print(f"TOTAL SPENT: ${running_total:,.2f}\n")


def clear_expenses(expenses):
    """Reset the expense log after user confirmation."""
    confirm = input("Are you sure you want to clear all expenses? (yes/no): ").strip().lower()
    if confirm == "yes":
        expenses.clear()
        print("Expense log cleared.\n")
    else:
        print("Cancelled. No changes made.\n")


def print_menu():
    print("=" * 34)
    print("   DECODELABS EXPENSE TRACKER")
    print("=" * 34)
    print("1. Track new expenses")
    print("2. View expense log")
    print("3. Clear expense log")
    print("4. Exit")


def main():
    expenses = load_expenses()

    while True:
        print_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            expenses = track_expenses(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            clear_expenses(expenses)
        elif choice == "4":
            save_expenses(expenses)
            print("Expenses saved. Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 4.\n")

        # Save after every change so data isn't lost if the program closes unexpectedly
        save_expenses(expenses)


if __name__ == "__main__":
    main()
