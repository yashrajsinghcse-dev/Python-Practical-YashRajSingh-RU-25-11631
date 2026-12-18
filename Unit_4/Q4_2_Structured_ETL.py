# ============================================================
# Name: Yash Raj Singh
# Roll Number: RU-25-11631
# Course: B.Tech Computer Science Engineering
# Unit: Unit 4
# Question: Q4.2
# Program: Structured Data ETL Pipeline (CSV -> JSON & XML)
# ============================================================
"""Structured ETL pipeline converting student CSV data to JSON, XML, and HTML.

Filter Policy:
    Minimum Score Threshold = 60.0 (records with Score >= 60.0 are retained
    in all three synchronized outputs: JSON, XML, and HTML).
"""

from collections import Counter
import csv
from datetime import datetime
import html
import json
from pathlib import Path
import xml.etree.ElementTree as ET

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "students.csv"
JSON_FILE = BASE_DIR / "cleaned_students.json"
XML_FILE = BASE_DIR / "cleaned_students.xml"
HTML_FILE = BASE_DIR / "student_report.html"

SCORE_THRESHOLD = 60.0

SAMPLE_CSV_ROWS = [
    ["S001", "Aarav Sharma", "CSE", "91.5", "Active"],
    ["S002", "Diya Patel", "CSE", "78.0", "Active"],
    ["S003", "Rohan Verma", "AI", "84.5", "Active"],
    ["S004", "Sneha Nair", "ECE", "56.0", "Review"],
    ["S005", "Kabir Mehta", "ME", "67.5", "Active"],
    ["S006", "Ananya Iyer", "CSE", "94.0", "Active"],
    ["S007", "Vikram Joshi", "AI", "73.0", "Active"],
    ["S008", "Priya Gupta", "ECE", "81.5", "Active"],
    ["S009", "Arjun Rao", "ME", "52.0", "Review"],
    ["S010", "Meera Kulkarni", "AI", "88.0", "Active"],
    ["S011", "Siddharth Das", "CSE", "64.5", "Active"],
    ["S012", "Neha Bansal", "ECE", "76.0", "Active"],
]


def ensure_sample_csv(csv_path: Path = CSV_FILE) -> None:
    """Create sample students.csv if it is missing."""
    if csv_path.exists():
        return
    with csv_path.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
        writer.writerows(SAMPLE_CSV_ROWS)


def load_and_validate_csv(csv_path: Path = CSV_FILE) -> tuple[list[dict], list[str]]:
    """Load CSV rows, validate scores, and collect any malformed row warnings."""
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    valid_records: list[dict] = []
    warnings: list[str] = []

    with csv_path.open("r", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        required_fields = {"ID", "Name", "Branch", "Score", "Status"}
        if not reader.fieldnames or not required_fields.issubset(set(reader.fieldnames)):
            raise ValueError(f"CSV must contain columns: {sorted(required_fields)}")

        for row_num, row in enumerate(reader, start=2):
            sid = (row.get("ID") or "").strip()
            name = (row.get("Name") or "").strip()
            branch = (row.get("Branch") or "").strip()
            score_raw = (row.get("Score") or "").strip()
            status = (row.get("Status") or "").strip()

            if not sid or not name or not branch or not status:
                warnings.append(f"Row {row_num}: Missing required text field; skipped.")
                continue

            try:
                score = float(score_raw)
            except ValueError:
                warnings.append(f"Row {row_num}: Non-numeric score '{score_raw}'; skipped.")
                continue

            if not (0.0 <= score <= 100.0):
                warnings.append(f"Row {row_num}: Out-of-range score {score}; skipped.")
                continue

            valid_records.append(
                {
                    "ID": sid,
                    "Name": name,
                    "Branch": branch,
                    "Score": round(score, 2),
                    "Status": status,
                }
            )

    return valid_records, warnings


def compute_summary_stats(records: list[dict]) -> dict:
    """Compute mean, min, max scores and record counts per branch."""
    if not records:
        return {
            "total_records": 0,
            "mean_score": 0.0,
            "min_score": 0.0,
            "max_score": 0.0,
            "branch_counts": {},
        }

    scores = [rec["Score"] for rec in records]
    branch_counts = dict(sorted(Counter(rec["Branch"] for rec in records).items()))

    return {
        "total_records": len(records),
        "mean_score": round(sum(scores) / len(scores), 2),
        "min_score": min(scores),
        "max_score": max(scores),
        "branch_counts": branch_counts,
    }


def export_json(records: list[dict], summary: dict, json_path: Path = JSON_FILE) -> None:
    """Export filtered records and metadata as formatted UTF-8 JSON."""
    payload = {
        "metadata": {
            "student_name": "Yash Raj Singh",
            "roll_number": "RU-25-11631",
            "score_threshold": SCORE_THRESHOLD,
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        },
        "summary": summary,
        "records": records,
    }
    with json_path.open("w", encoding="utf-8") as jsonfile:
        json.dump(payload, jsonfile, indent=4, ensure_ascii=False)


def export_xml(records: list[dict], summary: dict, xml_path: Path = XML_FILE) -> None:
    """Export filtered records as structured, indented UTF-8 XML."""
    root = ET.Element("StudentETLReport", threshold=str(SCORE_THRESHOLD))

    summary_el = ET.SubElement(root, "Summary")
    ET.SubElement(summary_el, "TotalRecords").text = str(summary["total_records"])
    ET.SubElement(summary_el, "MeanScore").text = str(summary["mean_score"])
    ET.SubElement(summary_el, "MinScore").text = str(summary["min_score"])
    ET.SubElement(summary_el, "MaxScore").text = str(summary["max_score"])

    branches_el = ET.SubElement(summary_el, "BranchCounts")
    for branch, count in summary["branch_counts"].items():
        ET.SubElement(branches_el, "Branch", name=branch).text = str(count)

    students_el = ET.SubElement(root, "Students")
    for rec in records:
        student_el = ET.SubElement(students_el, "Student", id=rec["ID"])
        ET.SubElement(student_el, "Name").text = rec["Name"]
        ET.SubElement(student_el, "Branch").text = rec["Branch"]
        ET.SubElement(student_el, "Score").text = f"{rec['Score']:.2f}"
        ET.SubElement(student_el, "Status").text = rec["Status"]

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ", level=0)
    tree.write(xml_path, encoding="utf-8", xml_declaration=True)


def export_html(records: list[dict], summary: dict, html_path: Path = HTML_FILE) -> None:
    """Export filtered records as a clean styled HTML table report."""
    rows_html = []
    for rec in records:
        rows_html.append(
            "            <tr>"
            f"<td>{html.escape(rec['ID'])}</td>"
            f"<td>{html.escape(rec['Name'])}</td>"
            f"<td>{html.escape(rec['Branch'])}</td>"
            f"<td class='num'>{rec['Score']:.2f}</td>"
            f"<td><span class='badge'>{html.escape(rec['Status'])}</span></td>"
            "</tr>"
        )

    branch_items = ", ".join(
        f"{html.escape(b)}: {c}" for b, c in summary["branch_counts"].items()
    )

    content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student ETL Report - Yash Raj Singh (RU-25-11631)</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: #f4f6f9;
            color: #1f2937;
            margin: 0;
            padding: 32px;
        }}
        .container {{
            max-width: 900px;
            margin: 0 auto;
            background: #ffffff;
            border-radius: 10px;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
            padding: 28px 32px;
        }}
        h1 {{
            margin-top: 0;
            color: #1d4ed8;
            font-size: 24px;
        }}
        .meta {{
            color: #4b5563;
            font-size: 14px;
            margin-bottom: 20px;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
            gap: 12px;
            margin-bottom: 24px;
        }}
        .stat-card {{
            background: #eff6ff;
            border-left: 4px solid #2563eb;
            padding: 12px 14px;
            border-radius: 6px;
        }}
        .stat-label {{
            font-size: 12px;
            color: #374151;
            text-transform: uppercase;
            letter-spacing: 0.4px;
        }}
        .stat-value {{
            font-size: 20px;
            font-weight: 700;
            color: #1e3a8a;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 12px;
        }}
        th, td {{
            padding: 10px 12px;
            text-align: left;
            border-bottom: 1px solid #e5e7eb;
        }}
        th {{
            background: #1e3a8a;
            color: #ffffff;
            font-weight: 600;
        }}
        tr:nth-child(even) {{
            background: #f9fafb;
        }}
        .num {{
            text-align: right;
            font-variant-numeric: tabular-nums;
        }}
        .badge {{
            background: #dcfce7;
            color: #166534;
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 12px;
            font-weight: 600;
        }}
        .footer {{
            margin-top: 18px;
            font-size: 13px;
            color: #6b7280;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Structured Student ETL Report</h1>
        <div class="meta">
            Student: <strong>Yash Raj Singh</strong> | Roll Number: <strong>RU-25-11631</strong> |
            Filter Threshold: <strong>Score &ge; {SCORE_THRESHOLD:.1f}</strong>
        </div>
        <div class="stats">
            <div class="stat-card">
                <div class="stat-label">Filtered Records</div>
                <div class="stat-value">{summary['total_records']}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Mean Score</div>
                <div class="stat-value">{summary['mean_score']:.2f}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Min Score</div>
                <div class="stat-value">{summary['min_score']:.2f}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Max Score</div>
                <div class="stat-value">{summary['max_score']:.2f}</div>
            </div>
        </div>
        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Branch</th>
                    <th class="num">Score</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>
{chr(10).join(rows_html)}
            </tbody>
        </table>
        <div class="footer">
            Branch Counts (Filtered): {branch_items}
        </div>
    </div>
</body>
</html>
"""
    html_path.write_text(content, encoding="utf-8")


def run_etl_pipeline(
    csv_path: Path = CSV_FILE,
    json_path: Path = JSON_FILE,
    xml_path: Path = XML_FILE,
    html_path: Path = HTML_FILE,
    threshold: float = SCORE_THRESHOLD,
) -> dict:
    """Execute the full Extract -> Transform -> Load pipeline."""
    ensure_sample_csv(csv_path)
    all_records, warnings = load_and_validate_csv(csv_path)
    all_summary = compute_summary_stats(all_records)

    filtered_records = [rec for rec in all_records if rec["Score"] >= threshold]
    filtered_summary = compute_summary_stats(filtered_records)

    export_json(filtered_records, filtered_summary, json_path)
    export_xml(filtered_records, filtered_summary, xml_path)
    export_html(filtered_records, filtered_summary, html_path)

    return {
        "warnings": warnings,
        "all_summary": all_summary,
        "filtered_summary": filtered_summary,
        "filtered_count": len(filtered_records),
        "all_count": len(all_records),
    }


def main() -> None:
    """Run the Structured Data ETL Pipeline and print summary output."""
    print("=" * 62)
    print("UNIT 4 - Q4.2: STRUCTURED DATA ETL PIPELINE (CSV -> JSON & XML)")
    print("Student: Yash Raj Singh | Roll No: RU-25-11631")
    print("=" * 62)

    try:
        result = run_etl_pipeline()
    except (FileNotFoundError, ValueError, OSError) as exc:
        print(f"[ETL Error] {exc}")
        return

    if result["warnings"]:
        print("\nValidation Warnings:")
        for warning in result["warnings"]:
            print(f"  - {warning}")

    print("\nOverall Dataset Statistics (Before Threshold Filter):")
    print(f"  Total Valid Records : {result['all_summary']['total_records']}")
    print(f"  Mean / Min / Max    : {result['all_summary']['mean_score']:.2f} / "
          f"{result['all_summary']['min_score']:.2f} / {result['all_summary']['max_score']:.2f}")
    print(f"  Branch Counts       : {result['all_summary']['branch_counts']}")

    print(f"\nFiltered Dataset Statistics (Score >= {SCORE_THRESHOLD:.1f}):")
    print(f"  Retained Records    : {result['filtered_summary']['total_records']}")
    print(f"  Mean / Min / Max    : {result['filtered_summary']['mean_score']:.2f} / "
          f"{result['filtered_summary']['min_score']:.2f} / {result['filtered_summary']['max_score']:.2f}")
    print(f"  Branch Counts       : {result['filtered_summary']['branch_counts']}")

    print("\nExported Synchronized Outputs:")
    print(f"  JSON : {JSON_FILE.name}")
    print(f"  XML  : {XML_FILE.name}")
    print(f"  HTML : {HTML_FILE.name}")


if __name__ == "__main__":
    main()
