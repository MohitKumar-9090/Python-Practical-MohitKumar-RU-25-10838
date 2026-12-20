# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 4 | Question Number: 4.1
"""Generate, analyze, and report on a multi-severity server log."""

from collections import Counter
from datetime import datetime
from pathlib import Path
import re


OUTPUT_DIR = Path(__file__).resolve().parent
LOG_PATH = OUTPUT_DIR / "server.log"
REPORT_PATH = OUTPUT_DIR / "report.txt"
AUDIT_PATH = OUTPUT_DIR / "audit.txt"

LOG_LINES = [
    "2026-12-20 09:00:01 INFO API server started on port 8080",
    "2026-12-20 09:01:14 INFO User login accepted for student portal",
    "2026-12-20 09:02:43 WARNING Slow database query detected",
    "2026-12-20 09:03:22 INFO Cache refreshed for course catalog",
    "2026-12-20 09:04:57 ERROR Payment gateway timeout during checkout",
    "2026-12-20 09:05:18 INFO Retry request queued for payment gateway",
    "2026-12-20 09:06:41 INFO Backup task started successfully",
    "2026-12-20 09:07:03 WARNING Disk usage reached eighty percent",
    "2026-12-20 09:08:27 INFO User logout completed for student portal",
    "2026-12-20 09:09:51 ERROR Database connection refused by replica",
    "2026-12-20 09:10:09 INFO Failover connection established",
    "2026-12-20 09:11:36 INFO API health check returned healthy",
    "2026-12-20 09:12:48 WARNING Login rate limit approached",
    "2026-12-20 09:13:20 INFO Cache refreshed for course catalog",
    "2026-12-20 09:14:02 ERROR File upload failed validation",
    "2026-12-20 09:15:45 INFO Validation error notification sent",
    "2026-12-20 09:16:33 INFO Backup task completed successfully",
    "2026-12-20 09:17:11 WARNING Slow database query detected",
    "2026-12-20 09:18:59 INFO API server processed daily summary",
    "2026-12-20 09:19:25 ERROR Report service unavailable",
    "2026-12-20 09:20:42 INFO Report service recovery started",
    "2026-12-20 09:21:07 INFO API health check returned healthy",
]


def generate_log() -> None:
    """Create the required sample log using write mode."""
    with LOG_PATH.open("w", encoding="utf-8") as log_file:
        log_file.write("\n".join(LOG_LINES) + "\n")


def analyze_log() -> dict[str, object]:
    """Read and analyze the log using a context manager."""
    with LOG_PATH.open("r", encoding="utf-8") as log_file:
        lines = log_file.readlines()
    text = "".join(lines)
    words = re.findall(r"[A-Za-z]+", text.lower())
    severity_counts = Counter()
    for line in lines:
        for severity in ("INFO", "WARNING", "ERROR"):
            if f" {severity} " in line:
                severity_counts[severity] += 1
                break
    meaningful_words = [
        word
        for word in words
        if word not in {"info", "warning", "error", "for", "the", "on", "by"}
    ]
    return {
        "line_count": len(lines),
        "word_count": len(words),
        "character_count": len(text),
        "severity_counts": severity_counts,
        "top_words": Counter(meaningful_words).most_common(5),
    }


def write_report(results: dict[str, object]) -> None:
    """Write a formatted report with write mode."""
    severity_counts = results["severity_counts"]
    top_words = results["top_words"]
    report_lines = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 42,
        f"Total lines: {results['line_count']}",
        f"Total words: {results['word_count']}",
        f"Total characters: {results['character_count']}",
        "",
        "Severity counts:",
        f"  INFO: {severity_counts['INFO']}",
        f"  WARNING: {severity_counts['WARNING']}",
        f"  ERROR: {severity_counts['ERROR']}",
        "",
        "Top 5 frequent words:",
    ]
    report_lines.extend(f"  {word}: {count}" for word, count in top_words)
    with REPORT_PATH.open("w", encoding="utf-8") as report_file:
        report_file.write("\n".join(report_lines) + "\n")


def append_audit(results: dict[str, object]) -> None:
    """Append an execution record using append mode."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with AUDIT_PATH.open("a", encoding="utf-8") as audit_file:
        audit_file.write(
            f"{timestamp} | analyzed {results['line_count']} log lines | "
            f"report={REPORT_PATH.name}\n"
        )


def main() -> None:
    """Generate inputs and all log-analysis outputs."""
    generate_log()
    results = analyze_log()
    write_report(results)
    append_audit(results)
    print(f"Generated {LOG_PATH.name}, {REPORT_PATH.name}, and {AUDIT_PATH.name}.")
    print(f"Severity counts: {dict(results['severity_counts'])}")


if __name__ == "__main__":
    main()
