# Python Programming Lab

My six BCA practicals run in the terminal using Python 3.

| Program | What I practised |
| --- | --- |
| [Attendance Planner](./attendance_planner.py) | Using functions to calculate how many classes I need to attend |
| [Expense Tracker](./expense_tracker.py) | Saving expenses in SQLite and grouping them by category |
| [Quiz App](./quiz_app.py) | Using lists and dictionaries for a Python and DBMS quiz |
| [Cricket Score Simulator](./cricket_score.py) | Using random choices and loops to keep score for two innings |
| [File Organizer](./file_organizer.py) | Sorting files into folders by extension and checking for duplicates |
| [Sales Analysis](./sales_analysis.py) | Reading a [sample CSV](./sample_sales.csv) and adding up revenue by product |

## Running a program

With Python 3 installed, open PowerShell in this folder and run one command at a time.

```powershell
py attendance_planner.py
py expense_tracker.py
py quiz_app.py
py cricket_score.py
py file_organizer.py
py sales_analysis.py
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
- **Cricket Score Simulator** — Choose 1 to 20 overs per team. Each line shows the balls in that over and the total runs/wickets. `W` means a wicket. The chase ends when Team B reaches the target. All balls count, with no extras.
- **File Organizer** — Start with a separate test folder containing copies. Check the preview before typing `MOVE`. Press Enter to cancel. Existing names are skipped. Subfolders are left alone.
- **Sales Analysis** — The sample has 30 units and Rs. 660.00 in sales. Notebooks earned the most (Rs. 270.00). For another CSV, use `py sales_analysis.py my_sales.csv` with columns `product,quantity,unit_price`.
