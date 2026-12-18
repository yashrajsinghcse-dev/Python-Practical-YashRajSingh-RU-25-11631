# Python Programming Practical Assignment

**Repository Name:** `Python-Practical-YashRajSingh-RU-25-11631`  
**Student Name:** Yash Raj Singh  
**Roll Number:** RU-25-11631  
**Course:** B.Tech Computer Science Engineering  
**Institution:** Rungta International Skills University (RISU)  
**Assessment Scheme:** 5 Units × 2 Programs per Unit = **10 Programs (10 Marks Total)**  
**Submission Deadline:** 20 December 2026

---

## Assignment Overview

This repository contains the complete, tested, and portable implementation of **10 selected Python practical programs** (2 out of 3 per unit) from the official *Python Programming Practical Assignment List*.

Every program:
- Includes a standardized student identification header.
- Uses `pathlib.Path(__file__).resolve().parent` so all supporting files resolve portably regardless of current working directory.
- Implements input validation, error handling, docstrings, and clear console output.

---

## Selected Questions Summary

| Unit | Unit Topic | Attempted Questions |
|---|---|---|
| **Unit 1** | Python Fundamentals, Strings & Tuples | **Q1.2**, **Q1.3** |
| **Unit 2** | Python Collections, Modules & Functions | **Q2.2**, **Q2.3** |
| **Unit 3** | Object-Oriented Programming in Python | **Q3.2**, **Q3.3** |
| **Unit 4** | File Handling & Introduction to NumPy | **Q4.1**, **Q4.2** |
| **Unit 5** | Data Manipulation & Visualization using Pandas & Matplotlib | **Q5.1**, **Q5.2** |

---

## Program Descriptions

### Unit 1 — Python Fundamentals, Strings & Tuples
- **Q1.2 — `Unit_1/Q1_2_Text_Forensics.py`**: Interactive text forensics report (word/sentence/character counts, palindrome detection, slicing reversals, email & phone masking) and a 5-rule password policy auditor (length ≥ 10, mixed case, digit, special symbol, no spaces) that scores strength out of 5 without exposing plaintext passwords.
- **Q1.3 — `Unit_1/Q1_3_Student_Gradebook.py`**: Collects `N` students into an immutable nested tuple `(roll_no, name, (m1, m2, m3, m4))`, demonstrates tuple packing/unpacking, validates marks (0–100) and unique roll numbers, assigns grades (`A>=85`, `B>=70`, `C>=55`, `D>=40`, `F<40`), computes subject averages, topper, lowest scorer, pass count (≥ 40 in all subjects), and ranked names tuple.

### Unit 2 — Python Collections, Modules & Functions
- **Q2.2 — `Unit_2/Q2_2_Recursive_Data_Pipeline.py`**: Menu-driven toolkit with genuine recursive implementations (Fibonacci sequence, factorial, recursive list sum, recursive binary search with depth safeguards), positional/default/keyword argument demonstrations, local vs. global scope with a global operation counter, and a `lambda`/`filter()`/`map()` data pipeline.
- **Q2.3 — `Unit_2/Q2_3_Scientific_Calculator.py`**: Modular scientific calculator supporting addition, subtraction, multiplication, division, power, square root, logarithm, sine, cosine, and tangent (in degrees) using `math`, comprehensive `try-except-else-finally` handling (`ValueError`, `ZeroDivisionError`, `OverflowError`, custom `NegativeSqrtError`), in-memory calculation history, and audit logging in `finally`.

### Unit 3 — Object-Oriented Programming in Python
- **Q3.2 — `Unit_3/Q3_2_Employee_Payroll.py`**: Base class `Employee` and subclasses `FullTimeEmployee` (`base + HRA + DA + bonus`), `PartTimeEmployee` (`hourly_rate × hours_worked`), and `Intern` (`fixed_stipend × attendance_factor`). Demonstrates inheritance, method overriding, polymorphism across a mixed object list, salary breakdown, and total monthly expenditure.
- **Q3.3 — `Unit_3/Q3_3_Library_Management.py`**: Interactive OOP library system with three collaborating classes (`Book` with `@staticmethod` ISBN validation, `Member` with borrowing limits and fine balance, `Library` with `@classmethod` default loan period of 14 days, late fine of INR 5/day, issuing/returning via `datetime`, title/author search, and transaction logging).

### Unit 4 — File Handling & Introduction to NumPy
- **Q4.1 — `Unit_4/Q4_1_Log_Analyzer.py`**: Uses `with` context managers in read (`r`), write (`w`), and append (`a`) modes to auto-generate (if missing) and analyze `server.log` (22 log entries across `INFO`, `WARNING`, `ERROR`), compute line/word/character/severity counts and top 5 frequent message words, write `report.txt`, and append timestamped entries to `audit.txt`.
- **Q4.2 — `Unit_4/Q4_2_Structured_ETL.py`**: Reads `students.csv` (12 records) using `csv`, validates scores, computes summary statistics (mean, min, max, branch counts), filters records with `Score >= 60.0`, and exports synchronized UTF-8 outputs to `cleaned_students.json`, `cleaned_students.xml`, and styled `student_report.html`.

### Unit 5 — Data Manipulation & Visualization using Pandas & Matplotlib
- **Q5.1 — `Unit_5/Q5_1_Sales_Data_Analysis.py`**: Loads `sales_data.csv` (16 genuine transactions + 2 exact duplicates with intentional missing values), removes duplicates, applies median/mode imputation, computes `Total_Sales` via Series arithmetic and index alignment, demonstrates `.loc`/`.iloc`, `groupby().agg()` (`sum`, `mean`, `count`) by Region and Category, `describe()`, and saves `cleaned_sales_data.csv` while preserving the raw CSV.
- **Q5.2 — `Unit_5/Q5_2_Student_Performance_Charts.py`**: Reads `student_performance.csv` (20 students × 5 subjects), computes subject averages, totals, percentages, and grades (`A/B/C/D/F`), and saves three high-DPI (300 DPI) Matplotlib charts:
  - `subject_average_bar.png` — Colored bar chart of subject averages with value labels, legend, and grid.
  - `grade_distribution_pie.png` — Pie chart of percentage grade distribution with the largest slice exploded.
  - `percentage_distribution_histogram.png` — Histogram of overall student percentages with class mean line and grid.

---

## Project Folder Structure

```text
Python-Practical-YashRajSingh-RU-25-11631/
├── README.md
├── requirements.txt
├── .gitignore
├── TEST_REPORT.md
├── Unit_1/
│   ├── Q1_2_Text_Forensics.py
│   └── Q1_3_Student_Gradebook.py
├── Unit_2/
│   ├── Q2_2_Recursive_Data_Pipeline.py
│   └── Q2_3_Scientific_Calculator.py
├── Unit_3/
│   ├── Q3_2_Employee_Payroll.py
│   └── Q3_3_Library_Management.py
├── Unit_4/
│   ├── Q4_1_Log_Analyzer.py
│   ├── server.log
│   ├── report.txt
│   ├── audit.txt
│   ├── Q4_2_Structured_ETL.py
│   ├── students.csv
│   ├── cleaned_students.json
│   ├── cleaned_students.xml
│   └── student_report.html
└── Unit_5/
    ├── Q5_1_Sales_Data_Analysis.py
    ├── sales_data.csv
    ├── cleaned_sales_data.csv
    ├── Q5_2_Student_Performance_Charts.py
    ├── student_performance.csv
    ├── subject_average_bar.png
    ├── grade_distribution_pie.png
    └── percentage_distribution_histogram.png
```

---

## Environment Setup & Execution

### Prerequisites
- Python **3.10+** (verified on **Python 3.13.15**)

### Virtual Environment & Dependency Installation

Run from the project root (`Python-Practical-YashRajSingh-RU-25-11631/`):

```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Activate (macOS / Linux)
source .venv/bin/activate

# Install required packages (pandas, matplotlib)
python -m pip install -r requirements.txt
```

### Running Each Program (from project root)

```bash
# Unit 1
python Unit_1/Q1_2_Text_Forensics.py
python Unit_1/Q1_3_Student_Gradebook.py

# Unit 2
python Unit_2/Q2_2_Recursive_Data_Pipeline.py
python Unit_2/Q2_3_Scientific_Calculator.py

# Unit 3
python Unit_3/Q3_2_Employee_Payroll.py
python Unit_3/Q3_3_Library_Management.py

# Unit 4
python Unit_4/Q4_1_Log_Analyzer.py
python Unit_4/Q4_2_Structured_ETL.py

# Unit 5
python Unit_5/Q5_1_Sales_Data_Analysis.py
python Unit_5/Q5_2_Student_Performance_Charts.py
```

---

## Supporting Files & Generated Outputs

- **`Unit_4/server.log`**: 22 realistic server log entries containing timestamps, severity levels, and messages.
- **`Unit_4/report.txt`**: Formatted log analytics summary with line/word/char counts, severity breakdown, and top 5 message words.
- **`Unit_4/audit.txt`**: Append-only execution audit log preserving run history timestamps.
- **`Unit_4/students.csv`**: Source dataset of 12 student records (`ID`, `Name`, `Branch`, `Score`, `Status`).
- **`Unit_4/cleaned_students.json`**, **`cleaned_students.xml`**, **`student_report.html`**: Synchronized exports of the 10 filtered student records (`Score >= 60.0`).
- **`Unit_5/sales_data.csv`**: Raw sales dataset with 16 unique transactions + 2 exact duplicates and intentional missing values (preserved untouched).
- **`Unit_5/cleaned_sales_data.csv`**: Cleaned dataset after deduplication, median/mode imputation, and Series-aligned `Total_Sales` / `Discount_Applied` / `Net_Sales` calculations.
- **`Unit_5/student_performance.csv`**: Performance dataset of 20 students across 5 engineering subjects.
- **`Unit_5/*.png`**: Three 300-DPI Matplotlib visualization charts.

---

## Notes for Evaluators

- All scripts can be run from any working directory because file paths are anchored relative to each script (`Path(__file__).resolve().parent`).
- Units 1–4 use only the Python Standard Library; Unit 5 requires `pandas` and `matplotlib` (listed in `requirements.txt`).
- Detailed verification results are documented in [TEST_REPORT.md](TEST_REPORT.md).
