# ============================================================
# Name: Yash Raj Singh
# Roll Number: RU-25-11631
# Course: B.Tech Computer Science Engineering
# Unit: Unit 1
# Question: Q1.3
# Program: Immutable Student Gradebook Analytics
# ============================================================
"""Immutable student gradebook using nested tuples and tuple unpacking.

Grade Thresholds (based on overall percentage):
    A : >= 85%
    B : >= 70% and < 85%
    C : >= 55% and < 70%
    D : >= 40% and < 55%
    F : < 40%

Pass Criteria:
    Minimum pass mark per subject = 40 out of 100.
    A student is counted as passing all subjects only if all 4 marks >= 40.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SUBJECT_NAMES = ("Python", "Mathematics", "DBMS", "Data Structures")
PASS_MARK = 40.0
MAX_MARK = 100.0


def assign_grade(percentage: float) -> str:
    """Assign a letter grade (A/B/C/D/F) based on overall percentage."""
    if percentage >= 85.0:
        return "A"
    if percentage >= 70.0:
        return "B"
    if percentage >= 55.0:
        return "C"
    if percentage >= 40.0:
        return "D"
    return "F"


def read_positive_int(prompt: str) -> int:
    """Prompt until the user provides a positive integer."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if value <= 0:
                print("  [Error] Please enter a positive integer greater than 0.")
                continue
            return value
        except ValueError:
            print("  [Error] Invalid integer. Please try again.")


def read_valid_mark(subject: str) -> float:
    """Prompt until the user enters a valid mark between 0 and 100."""
    while True:
        raw = input(f"    Enter marks for {subject} (0-100): ").strip()
        try:
            mark = float(raw)
            if 0.0 <= mark <= MAX_MARK:
                return mark
            print("  [Error] Marks must be between 0 and 100.")
        except ValueError:
            print("  [Error] Invalid numeric value. Please try again.")


def collect_gradebook() -> tuple:
    """Collect N students and return an immutable tuple of nested tuples."""
    count = read_positive_int("Enter number of students (N): ")
    records_list = []
    seen_rolls = set()

    for idx in range(1, count + 1):
        print(f"\n--- Student {idx} of {count} ---")
        while True:
            roll_no = input("  Enter Roll Number: ").strip()
            if not roll_no:
                print("  [Error] Roll number cannot be empty.")
                continue
            if roll_no.upper() in seen_rolls:
                print(f"  [Error] Duplicate roll number '{roll_no}'. Enter a unique roll number.")
                continue
            seen_rolls.add(roll_no.upper())
            break

        while True:
            name = input("  Enter Student Name: ").strip()
            if not name:
                print("  [Error] Student name cannot be empty.")
                continue
            break

        marks_temp = []
        for subject in SUBJECT_NAMES:
            marks_temp.append(read_valid_mark(subject))

        # Tuple packing: marks tuple and full student record tuple.
        marks_tuple = (marks_temp[0], marks_temp[1], marks_temp[2], marks_temp[3])
        student_record = (roll_no, name, marks_tuple)
        records_list.append(student_record)

    # Convert the final dataset into an immutable tuple of tuples.
    return tuple(records_list)


def analyze_gradebook(gradebook: tuple) -> dict:
    """Analyze the immutable gradebook tuple using tuple unpacking."""
    results = []
    subject_totals = [0.0] * len(SUBJECT_NAMES)
    passed_all_count = 0

    for student_record in gradebook:
        # Tuple unpacking of nested record: (roll_no, name, (m1, m2, m3, m4)).
        roll_no, name, (m1, m2, m3, m4) = student_record
        marks = (m1, m2, m3, m4)
        total = m1 + m2 + m3 + m4
        percentage = total / (len(SUBJECT_NAMES) * MAX_MARK) * 100.0
        grade = assign_grade(percentage)
        passed_all = all(mark >= PASS_MARK for mark in marks)

        if passed_all:
            passed_all_count += 1

        for i, mark in enumerate(marks):
            subject_totals[i] += mark

        results.append(
            {
                "roll_no": roll_no,
                "name": name,
                "marks": marks,
                "total": total,
                "percentage": percentage,
                "grade": grade,
                "passed_all": passed_all,
            }
        )

    num_students = len(gradebook)
    subject_averages = tuple(total / num_students for total in subject_totals)

    topper = max(results, key=lambda item: item["percentage"])
    lowest = min(results, key=lambda item: item["percentage"])
    ranked_names = tuple(
        item["name"]
        for item in sorted(results, key=lambda item: item["percentage"], reverse=True)
    )

    return {
        "results": results,
        "subject_averages": subject_averages,
        "passed_all_count": passed_all_count,
        "topper": topper,
        "lowest": lowest,
        "ranked_names": ranked_names,
    }


def display_report(gradebook: tuple, analytics: dict) -> None:
    """Print the formatted gradebook analytics report."""
    print("\n" + "=" * 82)
    print("IMMUTABLE STUDENT GRADEBOOK ANALYTICS REPORT")
    print("=" * 82)
    print(f"Total Students Recorded : {len(gradebook)} (Stored as immutable tuple of tuples)")
    print(f"Pass Mark Per Subject   : {PASS_MARK:.0f} / {MAX_MARK:.0f}")
    print("Grade Scale             : A>=85 | B>=70 | C>=55 | D>=40 | F<40")
    print("-" * 82)
    header = (
        f"{'Roll No':<12}{'Name':<18}{'Py':>6}{'Math':>6}{'DBMS':>6}{'DS':>6}"
        f"{'Total':>8}{'Pct%':>8}{'Grade':>7}{'Status':>10}"
    )
    print(header)
    print("-" * 82)

    for entry in analytics["results"]:
        m1, m2, m3, m4 = entry["marks"]
        status = "PASS" if entry["passed_all"] else "FAIL"
        print(
            f"{entry['roll_no']:<12}{entry['name']:<18}"
            f"{m1:>6.1f}{m2:>6.1f}{m3:>6.1f}{m4:>6.1f}"
            f"{entry['total']:>8.1f}{entry['percentage']:>7.2f}%{entry['grade']:>6}{status:>10}"
        )

    print("-" * 82)
    print("Subject-wise Averages:")
    for subject, avg in zip(SUBJECT_NAMES, analytics["subject_averages"]):
        print(f"  {subject:<18}: {avg:.2f} / {MAX_MARK:.0f}")

    topper = analytics["topper"]
    lowest = analytics["lowest"]
    print("\nClass Highlights:")
    print(
        f"  Class Topper            : {topper['name']} ({topper['roll_no']}) "
        f"- {topper['percentage']:.2f}% (Grade {topper['grade']})"
    )
    print(
        f"  Lowest Scorer           : {lowest['name']} ({lowest['roll_no']}) "
        f"- {lowest['percentage']:.2f}% (Grade {lowest['grade']})"
    )
    print(f"  Passed All Subjects     : {analytics['passed_all_count']} / {len(gradebook)}")
    print(f"  Ranked Names Tuple      : {analytics['ranked_names']}")
    print("=" * 82)


def main() -> None:
    """Run the interactive Immutable Student Gradebook Analytics program."""
    print("=" * 62)
    print("UNIT 1 - Q1.3: IMMUTABLE STUDENT GRADEBOOK ANALYTICS")
    print("Student: Yash Raj Singh | Roll No: RU-25-11631")
    print("=" * 62)

    try:
        gradebook = collect_gradebook()
    except EOFError:
        print("\n[Error] Input stream ended unexpectedly before completion.")
        return

    analytics = analyze_gradebook(gradebook)
    display_report(gradebook, analytics)


if __name__ == "__main__":
    main()
