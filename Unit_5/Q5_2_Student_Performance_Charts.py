# ============================================================
# Name: Yash Raj Singh
# Roll Number: RU-25-11631
# Course: B.Tech Computer Science Engineering
# Unit: Unit 5
# Question: Q5.2
# Program: Multi-Chart Student Performance Report
# ============================================================
"""Multi-chart student performance analysis using Pandas and Matplotlib.

Reads `student_performance.csv` (20 students across 5 subjects), computes
subject averages, total marks, overall percentages, and letter grades
(A/B/C/D/F), and saves three high-DPI PNG charts:
    1. subject_average_bar.png
    2. grade_distribution_pie.png
    3. percentage_distribution_histogram.png
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_CSV = BASE_DIR / "student_performance.csv"
BAR_PNG = BASE_DIR / "subject_average_bar.png"
PIE_PNG = BASE_DIR / "grade_distribution_pie.png"
HIST_PNG = BASE_DIR / "percentage_distribution_histogram.png"

SUBJECT_COLS = [
    "Python",
    "Mathematics",
    "DBMS",
    "Data_Structures",
    "Operating_Systems",
]
DISPLAY_LABELS = ["Python", "Mathematics", "DBMS", "Data Structures", "Operating Systems"]


def assign_grade(percentage: float) -> str:
    """Assign letter grade based on overall percentage."""
    if percentage >= 85.0:
        return "A"
    if percentage >= 70.0:
        return "B"
    if percentage >= 55.0:
        return "C"
    if percentage >= 40.0:
        return "D"
    return "F"


def load_and_analyze_students(csv_path: Path = DATA_CSV) -> tuple[pd.DataFrame, pd.Series]:
    """Load student performance data and compute totals, percentages, and grades."""
    if not csv_path.exists():
        raise FileNotFoundError(f"Student performance CSV not found: {csv_path}")

    df = pd.read_csv(csv_path)
    df["Total_Marks"] = df[SUBJECT_COLS].sum(axis=1)
    df["Percentage"] = (df["Total_Marks"] / (len(SUBJECT_COLS) * 100.0)) * 100.0
    df["Grade"] = df["Percentage"].apply(assign_grade)

    subject_averages = df[SUBJECT_COLS].mean()
    return df, subject_averages


def create_subject_average_bar_chart(subject_averages: pd.Series, output_path: Path = BAR_PNG) -> None:
    """Chart A: Subject average bar chart with distinct colors and value labels."""
    colors = ["#2563eb", "#059669", "#d97706", "#7c3aed", "#dc2626"]
    fig, ax = plt.subplots(figsize=(9.5, 5.5))

    bars = ax.bar(
        DISPLAY_LABELS,
        subject_averages.values,
        color=colors,
        edgecolor="#1f2937",
        linewidth=0.8,
        width=0.62,
        label="Subject Mean Score",
    )

    for bar, avg in zip(bars, subject_averages.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1.0,
            f"{avg:.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color="#111827",
        )

    ax.set_title(
        "Average Marks per Subject (20 Students)",
        fontsize=14,
        fontweight="bold",
        pad=14,
    )
    ax.set_xlabel("Subjects", fontsize=11, labelpad=8)
    ax.set_ylabel("Average Marks (out of 100)", fontsize=11, labelpad=8)
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.55)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right", frameon=True)

    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def create_grade_distribution_pie_chart(df: pd.DataFrame, output_path: Path = PIE_PNG) -> None:
    """Chart B: Grade distribution pie chart with the largest slice exploded."""
    grade_order = ["A", "B", "C", "D", "F"]
    grade_counts = df["Grade"].value_counts().reindex(grade_order, fill_value=0)
    grade_counts = grade_counts[grade_counts > 0]

    largest_idx = int(grade_counts.values.argmax())
    explode = [0.08 if i == largest_idx else 0.0 for i in range(len(grade_counts))]
    color_map = {
        "A": "#16a34a",
        "B": "#2563eb",
        "C": "#f59e0b",
        "D": "#f97316",
        "F": "#dc2626",
    }
    colors = [color_map[g] for g in grade_counts.index]
    labels = [f"Grade {g} ({c})" for g, c in grade_counts.items()]

    fig, ax = plt.subplots(figsize=(7.5, 6.0))
    wedges, texts, autotexts = ax.pie(
        grade_counts.values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=140,
        explode=explode,
        colors=colors,
        shadow=True,
        wedgeprops={"edgecolor": "white", "linewidth": 1.2},
    )
    for autotext in autotexts:
        autotext.set_color("white")
        autotext.set_fontweight("bold")
        autotext.set_fontsize(10)

    ax.set_title(
        "Student Grade Distribution (Percentage Share)",
        fontsize=14,
        fontweight="bold",
        pad=14,
    )
    ax.axis("equal")

    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def create_percentage_histogram(df: pd.DataFrame, output_path: Path = HIST_PNG) -> None:
    """Chart C: Histogram showing distribution of overall student percentages."""
    fig, ax = plt.subplots(figsize=(9.0, 5.5))
    bins = [30, 40, 50, 60, 70, 80, 90, 100]

    ax.hist(
        df["Percentage"],
        bins=bins,
        color="#0284c7",
        edgecolor="#0f172a",
        linewidth=0.9,
        alpha=0.88,
        label="Student Count",
    )

    mean_pct = float(df["Percentage"].mean())
    ax.axvline(
        mean_pct,
        color="#dc2626",
        linestyle="--",
        linewidth=2.0,
        label=f"Class Mean ({mean_pct:.1f}%)",
    )

    ax.set_title(
        "Distribution of Overall Student Percentages",
        fontsize=14,
        fontweight="bold",
        pad=14,
    )
    ax.set_xlabel("Overall Percentage (%)", fontsize=11, labelpad=8)
    ax.set_ylabel("Number of Students", fontsize=11, labelpad=8)
    ax.set_xticks(bins)
    ax.grid(axis="y", linestyle="--", alpha=0.55)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def main() -> None:
    """Execute performance calculations and generate all three PNG charts."""
    print("=" * 68)
    print("UNIT 5 - Q5.2: MULTI-CHART STUDENT PERFORMANCE REPORT")
    print("Student: Yash Raj Singh | Roll No: RU-25-11631")
    print("=" * 68)

    df, subject_averages = load_and_analyze_students()

    print(f"\nLoaded {len(df)} student records across {len(SUBJECT_COLS)} subjects.")
    print("\nSubject Averages:")
    for label, avg in zip(DISPLAY_LABELS, subject_averages.values):
        print(f"  {label:<20}: {avg:.2f}")

    print("\nGrade Distribution:")
    print(df["Grade"].value_counts().sort_index().to_string())

    create_subject_average_bar_chart(subject_averages)
    create_grade_distribution_pie_chart(df)
    create_percentage_histogram(df)

    print("\nSaved High-DPI Charts:")
    print(f"  1. {BAR_PNG.name}")
    print(f"  2. {PIE_PNG.name}")
    print(f"  3. {HIST_PNG.name}")


if __name__ == "__main__":
    main()
