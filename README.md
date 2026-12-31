# Python Programming Lab

These are three Python programs from my BCA practice. Each one runs in the terminal.

| Program | What I practised |
| --- | --- |
| [Attendance Planner](./attendance_planner.py) | Using functions to calculate how many classes I need to attend |
| [Expense Tracker](./expense_tracker.py) | Saving expenses in SQLite and grouping them by category |
| [Quiz App](./quiz_app.py) | Using lists and dictionaries for a Python and DBMS quiz |

## Running a program

With Python 3 installed, open PowerShell in this folder and run one command at a time.

```powershell
py attendance_planner.py
py expense_tracker.py
py quiz_app.py
```

On Linux or macOS, use `python3` instead of `py`. No extra packages are needed.

## Attendance example

For 40 classes held and 28 attended, press Enter at the target prompt to keep the default of 75%.

```text
Current attendance: 28/40 (70.00%)
Target: 75%. You must attend 8 consecutive classes.
Projected attendance: 36/48 (75.00%)
```

The total number of classes goes up too. After attending 8 more, the count is 36 out of 48.

## Lab notes

- **Expense Tracker** — Adding a bus fare of Rs. 25 under Bus also adds Rs. 25 to that month's total.
- **Quiz App** — Python and DBMS have 5 questions each. Mixed includes all 10.
