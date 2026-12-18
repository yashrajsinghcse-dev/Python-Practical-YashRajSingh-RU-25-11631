# TEST REPORT — Python Programming Practical Assignment

- **Student Name:** Yash Raj Singh
- **Roll Number:** RU-25-11631
- **Course:** B.Tech Computer Science Engineering
- **Institution:** Rungta International Skills University (RISU)
- **Testing Date & Time:** 2026-12-18 (IST)
- **Operating System:** Windows 11 (`Microsoft Windows NT 10.0.26300.0`)
- **Python Version:** `3.13.15` (64-bit, MSC v.1944)
- **Virtual Environment:** Project-isolated `.venv` (excluded from ZIP archive)

---

## Installed Dependency Versions (`.venv`)

| Package | Installed Version |
|---|---|
| `pandas` | `3.1.2` |
| `matplotlib` | `3.11.2` |
| `numpy` | `2.5.5` |
| `pillow` | `13.0.0` |

---

## Program Compilation & Execution Results

| Program | Compilation | Execution | Output Check | Final Status |
|---|---|---|---|---|
| `Unit_1/Q1_2_Text_Forensics.py` | PASS | PASS | PASS | PASS |
| `Unit_1/Q1_3_Student_Gradebook.py` | PASS | PASS | PASS | PASS |
| `Unit_2/Q2_2_Recursive_Data_Pipeline.py` | PASS | PASS | PASS | PASS |
| `Unit_2/Q2_3_Scientific_Calculator.py` | PASS | PASS | PASS | PASS |
| `Unit_3/Q3_2_Employee_Payroll.py` | PASS | PASS | PASS | PASS |
| `Unit_3/Q3_3_Library_Management.py` | PASS | PASS | PASS | PASS |
| `Unit_4/Q4_1_Log_Analyzer.py` | PASS | PASS | PASS | PASS |
| `Unit_4/Q4_2_Structured_ETL.py` | PASS | PASS | PASS | PASS |
| `Unit_5/Q5_1_Sales_Data_Analysis.py` | PASS | PASS | PASS | PASS |
| `Unit_5/Q5_2_Student_Performance_Charts.py` | PASS | PASS | PASS | PASS |

---

## Defect Found & Fixed During Testing

- **`Unit_1/Q1_2_Text_Forensics.py` (`count_sentences`)**: Initial regex split on every `.`, which split inside email addresses (e.g., `yash@risu.edu.in`). Updated pattern to `[.!?]+(?:\s+|$)` so sentence boundaries are only counted when followed by whitespace or end-of-string. Re-tested and passed.

---

## Supporting Output & Dataset Validation

- **Unit 4 — `Q4_1_Log_Analyzer.py`:**
  - `server.log`: 22 lines containing timestamps, `INFO` (13), `WARNING` (5), and `ERROR` (4) entries.
  - `report.txt`: Verified total lines (22), words (251), characters (1675), severity counts, and top 5 frequent message words.
  - `audit.txt`: Verified append-only preservation across repeated runs inside isolated temp directory.
- **Unit 4 — `Q4_2_Structured_ETL.py`:**
  - `students.csv`: 12 valid records across `AI`, `CSE`, `ECE`, `ME`.
  - Filter threshold `Score >= 60.0` retains 10 records (Mean `79.85`, Min `64.50`, Max `94.00`).
  - `cleaned_students.json`, `cleaned_students.xml`, and `student_report.html` validated and confirmed to contain identical filtered record IDs.
- **Unit 5 — `Q5_1_Sales_Data_Analysis.py`:**
  - `sales_data.csv`: 18 rows (16 genuine + 2 exact duplicates) with intentional missing values (`Region`: 1, `Category`: 1, `Units_Sold`: 2, `Unit_Price`: 1). Preserved unmodified.
  - `cleaned_sales_data.csv`: 16 unique rows, 0 missing values, 0 duplicates, includes `Total_Sales`, `Discount_Applied`, and `Net_Sales`.
- **Unit 5 — `Q5_2_Student_Performance_Charts.py`:**
  - `student_performance.csv`: 20 student records across 5 subjects (`Python`, `Mathematics`, `DBMS`, `Data_Structures`, `Operating_Systems`).
  - High-DPI (300 DPI) PNG verification via `Pillow`:
    - `subject_average_bar.png`: Valid PNG, verified dimensions ≥ 1500×1000 px.
    - `grade_distribution_pie.png`: Valid PNG, verified dimensions ≥ 1500×1000 px.
    - `percentage_distribution_histogram.png`: Valid PNG, verified dimensions ≥ 1500×1000 px.

---

## Archive Validation

- **Archive Path:** `dist/Python-Practical-YashRajSingh-RU-25-11631.zip`
- **Integrity Check (`zipfile.testzip()`):** Executed immediately after build (verified externally via independent extraction script).
- **Exclusions:** `.venv/`, `__pycache__/`, `*.pyc`, `dist/`, temporary test files, IDE configs, OS metadata files.

---

## Known Limitations

- `Unit_4/Q4_1_Log_Analyzer.py` counts raw alphabetic message tokens without stop-word removal, so common words like `for` and `on` appear in the top 5 list (strictly matching the prompt specification).
- Interactive CLI programs require standard terminal input when run manually; automated tests exercised all menus and edge cases via `subprocess` stdin piping.
