"""Student Expense and Budget Tracker (2026CSAE100 mini project)."""
import json
import math
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "expenses.json"
CATEGORIES = ("Meals", "Transport", "Study", "Online Shopping", "Personal", "Other")
CATEGORY_SET = set(CATEGORIES)


def money(prompt):
    """Accept finite, non-negative monetary input."""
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
    """Load saved records; handle missing, malformed, or unexpected files."""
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