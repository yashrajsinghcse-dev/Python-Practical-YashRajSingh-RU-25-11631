# ============================================================
# Name: Yash Raj Singh
# Roll Number: RU-25-11631
# Course: B.Tech Computer Science Engineering
# Unit: Unit 4
# Question: Q4.1
# Program: Multi-File Log Analyzer & Report Generator
# ============================================================
"""Multi-file server log analyzer generating formatted reports and audit logs.

Uses `with` context managers across read ('r'), write ('w'), and append ('a')
file modes to analyze `server.log`, write `report.txt`, and preserve historical
execution timestamps in `audit.txt`.
"""

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"

SAMPLE_LOG_LINES = [
    "2026-12-10 08:00:01 | INFO | Server startup initiated on port 8080",
    "2026-12-10 08:00:05 | INFO | Database connection pool established successfully",
    "2026-12-10 08:01:12 | INFO | User authentication service ready for requests",
    "2026-12-10 08:04:19 | INFO | Health check passed for database service",
    "2026-12-10 08:07:45 | WARNING | High memory usage detected on worker node",
    "2026-12-10 08:09:02 | INFO | Cache refresh completed for user sessions",
    "2026-12-10 08:11:30 | ERROR | Database query timeout during report generation",
    "2026-12-10 08:12:10 | INFO | Automatic retry succeeded for database query",
    "2026-12-10 08:15:22 | WARNING | Response latency exceeded threshold on login endpoint",
    "2026-12-10 08:18:04 | INFO | User session created for student portal",
    "2026-12-10 08:21:40 | ERROR | Failed authentication attempt for user admin",
    "2026-12-10 08:22:01 | WARNING | Rate limiter activated for repeated login requests",
    "2026-12-10 08:25:16 | INFO | Backup job started for database archive",
    "2026-12-10 08:28:48 | INFO | Backup job completed successfully without errors",
    "2026-12-10 08:30:11 | WARNING | Disk usage reached warning threshold on log volume",
    "2026-12-10 08:33:55 | ERROR | Network connection reset by remote analytics server",
    "2026-12-10 08:35:09 | INFO | Reconnected to remote analytics server",
    "2026-12-10 08:39:27 | INFO | Scheduled cleanup removed expired session tokens",
    "2026-12-10 08:42:14 | WARNING | Slow database query detected on student table",
    "2026-12-10 08:45:00 | ERROR | Failed to send email notification due to SMTP timeout",
    "2026-12-10 08:47:18 | INFO | Email notification queued for automatic retry",
    "2026-12-10 08:50:33 | INFO | Daily health check completed for server services",
]


def ensure_sample_log(log_path: Path = LOG_FILE) -> bool:
    """Create `server.log` with sample entries if it does not already exist."""
    if log_path.exists():
        return False
    with log_path.open("w", encoding="utf-8") as log_file:
        for line in SAMPLE_LOG_LINES:
            log_file.write(line + "\n")
    return True


def analyze_log_file(log_path: Path = LOG_FILE) -> dict:
    """Parse log file using read mode ('r') and return computed metrics."""
    if not log_path.exists():
        raise FileNotFoundError(f"Log file not found: {log_path}")

    severity_counts = Counter({"INFO": 0, "WARNING": 0, "ERROR": 0})
    word_counter: Counter[str] = Counter()
    total_lines = 0
    total_words = 0
    total_chars = 0

    with log_path.open("r", encoding="utf-8") as log_file:
        for line in log_file:
            total_lines += 1
            total_chars += len(line)
            total_words += len(line.split())

            parts = [part.strip() for part in line.split("|", 2)]
            if len(parts) == 3:
                _, severity, message = parts
                sev_upper = severity.upper()
                if sev_upper in severity_counts:
                    severity_counts[sev_upper] += 1
                else:
                    severity_counts[sev_upper] += 1

                # Extract lowercase alphabetic words from the log message.
                message_words = re.findall(r"[a-zA-Z]+", message.lower())
                word_counter.update(message_words)

    top_5_words = word_counter.most_common(5)
    return {
        "log_file": log_path.name,
        "total_lines": total_lines,
        "total_words": total_words,
        "total_chars": total_chars,
        "info_count": severity_counts["INFO"],
        "warning_count": severity_counts["WARNING"],
        "error_count": severity_counts["ERROR"],
        "top_5_words": top_5_words,
        "is_empty": total_lines == 0,
    }


def write_report(metrics: dict, report_path: Path = REPORT_FILE) -> None:
    """Write a formatted analysis report using write mode ('w')."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "=" * 64,
        "SERVER LOG ANALYSIS REPORT",
        "Student: Yash Raj Singh | Roll No: RU-25-11631 | Unit 4 - Q4.1",
        "=" * 64,
        f"Generated At      : {timestamp}",
        f"Source Log File   : {metrics['log_file']}",
        "-" * 64,
        f"Total Lines       : {metrics['total_lines']}",
        f"Total Words       : {metrics['total_words']}",
        f"Total Characters  : {metrics['total_chars']}",
        "-" * 64,
        "Severity Breakdown:",
        f"  INFO            : {metrics['info_count']}",
        f"  WARNING         : {metrics['warning_count']}",
        f"  ERROR           : {metrics['error_count']}",
        "-" * 64,
        "Top 5 Most Frequent Message Words:",
    ]

    if metrics["top_5_words"]:
        for rank, (word, count) in enumerate(metrics["top_5_words"], start=1):
            lines.append(f"  {rank}. {word:<15} : {count}")
    else:
        lines.append("  (No message words found - log file may be empty)")

    lines.append("=" * 64)

    with report_path.open("w", encoding="utf-8") as report_file:
        report_file.write("\n".join(lines) + "\n")


def append_audit_entry(metrics: dict, audit_path: Path = AUDIT_FILE) -> str:
    """Append an execution timestamp record to `audit.txt` using append mode ('a')."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"[{timestamp}] Analyzed '{metrics['log_file']}' | "
        f"Lines={metrics['total_lines']} | INFO={metrics['info_count']} | "
        f"WARNING={metrics['warning_count']} | ERROR={metrics['error_count']}\n"
    )
    with audit_path.open("a", encoding="utf-8") as audit_file:
        audit_file.write(entry)
    return entry.strip()


def run_log_analysis(
    log_path: Path = LOG_FILE,
    report_path: Path = REPORT_FILE,
    audit_path: Path = AUDIT_FILE,
) -> dict:
    """Run the complete read-analyze-write-append log pipeline."""
    created = ensure_sample_log(log_path)
    if created:
        print(f"Generated sample log file: {log_path.name} ({len(SAMPLE_LOG_LINES)} lines)")
    else:
        print(f"Using existing log file  : {log_path.name}")

    metrics = analyze_log_file(log_path)
    write_report(metrics, report_path)
    audit_line = append_audit_entry(metrics, audit_path)

    print(f"Report written to        : {report_path.name}")
    print(f"Audit appended to        : {audit_path.name}")
    print(f"Latest Audit Entry       : {audit_line}")
    return metrics


def main() -> None:
    """Execute the Multi-File Log Analyzer & Report Generator."""
    print("=" * 62)
    print("UNIT 4 - Q4.1: MULTI-FILE LOG ANALYZER & REPORT GENERATOR")
    print("Student: Yash Raj Singh | Roll No: RU-25-11631")
    print("=" * 62)

    try:
        metrics = run_log_analysis()
        if metrics["is_empty"]:
            print("[Warning] Source log file is empty. Zeroed report generated.")
        print("\n" + REPORT_FILE.read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"[File Error] {exc}")


if __name__ == "__main__":
    main()
