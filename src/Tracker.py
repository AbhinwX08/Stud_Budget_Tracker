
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
        return

    if any(item.get("month") == month for item in records):
        print("A record for this month already exists. Choose Edit/Delete from the menu.")
        return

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
