# Student Expense and Budget Tracker

**Course:** 2026CSAE100 — Computational Thinking and Programming (Bennett University, 2026–27)

A beginner-friendly, menu-driven Python program to record a student's monthly allowance and expenses, categorize spending, calculate a balance and spending summary, and suggest an allowance for the following month.

## Project alignment
The supplied Milestone 1 report describes a student-budget problem, expense input, budget comparison, remaining-budget calculation, warnings/status messages, and basic categories. This implementation retains that core and extends it into saved monthly records and category summaries. It uses introductory Python concepts: variables/data types, input/output, conversion, arithmetic/comparison/logical operators, conditionals, loops, list/tuple/set/dictionary structures, functions, file handling, and exceptions.

## Run
Requires Python 3 (standard library only; Python 3.9+ recommended).

```bash
python3 src/Tracker.py
```

## Menu
1. Add monthly record (month, allowance and expenses)
2. View/analyze saved monthly records
3. Edit or delete a saved month (replacement or deletion requires confirmation)
4. Exit

Categories: Meals, Transport, Study, Online Shopping, Personal, Other.

## Data
Saved locally in `data/expenses.json`. Do not place confidential information in this file. The sample file is empty.

## Tests
```bash
python3 tests/test_tracker.py
```
The test script checks six calculation/date cases. The final report PDF distinguishes automated tests from manual interface checks; complete the manual checks on your own computer before submission.

## Calculation rules
- Total: sum of all expenses.
- Balance: allowance − total.
- Balance percentage: balance / allowance × 100; set to 0 when allowance is 0.
- Overspend: max(0, total − allowance).
- Suggested allowance: when overspent, current allowance + overspend + 10% of overspend; otherwise spending total plus 5%, rounded up to the next ₹100 (0 if no spending). This is a transparent heuristic, not financial advice.

## Submission preparation
- Confirm that the report PDF's team-member and contribution entries accurately reflect the team's work.
- Capture three genuine screenshots after running the program (entry, analysis, test/data view).
- Verify the faculty-prescribed report format and any instructions beyond the supplied format.
- Each member should run the program and explain the calculations and code.
- Review `docs/Presentation.pptx` and `docs/viva_questions.md` before presenting.
- Final report: `docs/Project_Report.pdf`.
- Flowchart files: `docs/flowchart.mmd` (editable source) and `docs/flowchart.jpg` (rendered image).
