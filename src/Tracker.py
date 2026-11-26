
import json
import math
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "expenses.json"

CATEGORIES = (
    "Meals",
    "Transport",
    "Study",
    "Online Shopping",
    "Personal",
    "Other"
)

CATEGORY_SET = set(CATEGORIES)


def money(prompt):
    while True:
        raw = input(prompt).strip()

        try:
            value = float(raw)

            if not math.isfinite(value):
                raise ValueError

            if value < 0:
                print("Amount cannot be negative.")
            else:
                return round(value, 2)

        except ValueError:
            print("Invalid amount. Enter a finite number (e.g. 125.50).")


def load_records():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list) and all(isinstance(r, dict) for r in data):
            return data

        print("Data file format was unexpected; starting with an empty list.")

    except FileNotFoundError:
        pass

    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not read saved data ({error}); starting with an empty list.")

    return []


def save_records(records):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=2, ensure_ascii=False)


def valid_month(month):
    try:
        datetime.strptime(month, "%Y-%m")
        return len(month) == 7

    except ValueError:
        return False


def add_month_record(records):
    month = input("Month (YYYY-MM, e.g. 2026-11): ").strip()

    if not valid_month(month):
        print("Invalid month. Use YYYY-MM (e.g. 2026-11).")
        return False

    if any(item.get("month") == month for item in records):
        print("A record for this month already exists. Choose Edit/Delete from the menu.")
        return False

    allowance = money("Monthly allowance (₹): ")
    entries = []

    while True:
        print("\nCategories:", ", ".join(CATEGORIES))

        category = input("Category (or 'done' to finish): ").strip().title()

        if category.lower() == "done":
            break

        if category not in CATEGORY_SET:
            print("Choose one of the listed categories.")
            continue

        description = input("Description: ").strip() or category
        amount = money("Amount (₹): ")

        entries.append({
            "category": category,
            "description": description,
            "amount": amount
        })

    records.append({
        "month": month,
        "allowance": allowance,
        "expenses": entries
    })

    save_records(records)
    print("Monthly record saved.")
    return True


def analyze(record):
    expenses = record.get("expenses", [])

    total = round(
        sum(float(exp.get("amount", 0)) for exp in expenses),
        2
    )

    allowance = float(record.get("allowance", 0))
    balance = round(allowance - total, 2)

    balance_pct = round(
        (balance / allowance * 100) if allowance else 0,
        2
    )

    category_totals = {}

    for exp in expenses:
        category = exp.get("category", "Other")

        category_totals[category] = round(
            category_totals.get(category, 0)
            + float(exp.get("amount", 0)),
            2
        )

    overspend = round(max(0, total - allowance), 2)

    if overspend > 0:
        suggestion = allowance + overspend + overspend * 0.10
    else:
        suggestion = (
            math.ceil((total * 1.05) / 100) * 100
            if total else 0
        )

    return {
        "total": total,
        "balance": balance,
        "savings_pct": balance_pct,
        "category_totals": category_totals,
        "extra": overspend,
        "suggestion": round(suggestion, 2)
    }




def show_record(record):
    result = analyze(record)
    print("\n" + "=" * 48)
    print(f"EXPENSE SUMMARY — {record['month']}")
    print("=" * 48)
    print(f"Allowance:       ₹{record['allowance']:.2f}")
    print(f"Total expenses:  ₹{result['total']:.2f}")
    print(f"Remaining:       ₹{result['balance']:.2f}")
    print(f"Balance %:       {result['savings_pct']:.2f}%")
    print(f"Overspend:       ₹{result['extra']:.2f}")
    print("Category breakdown:")
    if result["category_totals"]:
        for category, amount in sorted(result["category_totals"].items()):
            print(f"  {category:<18} ₹{amount:.2f}")
    else:
        print("  (No expenses entered)")
    print(f"Suggested next allowance: ₹{result['suggestion']:.2f}")
    print("=" * 48)


def view_records(records):
    if not records:
        print("No records yet. Add a month first.")
        return
    for record in sorted(records, key=lambda item: item.get("month", "")):
        show_record(record)

def edit_or_delete(records):
    if not records:
        print("No saved records to edit or delete.")
        return
    print("Available months:", ", ".join(r.get("month", "Unknown") for r in records))
    month = input("Enter month to edit/delete: ").strip()
    index = next((i for i, r in enumerate(records) if r.get("month") == month), None)
    if index is None:
        print("Record not found.")
        return
    print("1. Replace this month's record  2. Delete this month's record  3. Cancel")
    choice = input("Choose (1-3): ").strip()
    if choice == "1":
        old_record = records[index]
        records.pop(index)
        if not add_month_record(records):
            records.insert(index, old_record)
            save_records(records)
    elif choice == "2":
        confirm = input(f"Delete {month}? Type YES to confirm: ").strip()
        if confirm == "YES":
            records.pop(index)
            save_records(records)
            print("Record deleted.")
        else:
            print("Deletion cancelled.")
    elif choice == "3":
        print("Cancelled.")
    else:
        print("Invalid option.")


def main():
    records = load_records()

    while True:
        print("\nStudent Budget Tracker")
        print("1. Add monthly record")
        print("2. View/analyze saved records")
        print("3. Edit or delete a saved month")
        print("4. Exit")

        try:
            choice = input("Choose (1-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if choice == "1":
            add_month_record(records)
        elif choice == "2":
            view_records(records)
        elif choice == "3":
            edit_or_delete(records)
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()