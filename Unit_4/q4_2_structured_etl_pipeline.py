# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 4 | Question Number: 4.2
"""CSV-to-JSON/XML/HTML student ETL pipeline."""

import csv
import json
from pathlib import Path
from statistics import mean
import xml.etree.ElementTree as ET


OUTPUT_DIR = Path(__file__).resolve().parent
CSV_PATH = OUTPUT_DIR / "students_data.csv"
JSON_PATH = OUTPUT_DIR / "cleaned_output.json"
XML_PATH = OUTPUT_DIR / "cleaned_output.xml"
HTML_PATH = OUTPUT_DIR / "report.html"
PASS_THRESHOLD = 60.0

STUDENTS = [
    {"ID": "S001", "Name": "Aarav Sharma", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": "S002", "Name": "Diya Gupta", "Branch": "ECE", "Score": 76, "Status": "Pass"},
    {"ID": "S003", "Name": "Kabir Singh", "Branch": "ME", "Score": 58, "Status": "Needs Review"},
    {"ID": "S004", "Name": "Isha Patel", "Branch": "CSE", "Score": 91, "Status": "Pass"},
    {"ID": "S005", "Name": "Rohan Verma", "Branch": "CE", "Score": 67, "Status": "Pass"},
    {"ID": "S006", "Name": "Ananya Das", "Branch": "ECE", "Score": 83, "Status": "Pass"},
    {"ID": "S007", "Name": "Vivaan Khan", "Branch": "ME", "Score": 72, "Status": "Pass"},
    {"ID": "S008", "Name": "Meera Joshi", "Branch": "CSE", "Score": 95, "Status": "Pass"},
    {"ID": "S009", "Name": "Aditya Rao", "Branch": "CE", "Score": 49, "Status": "Needs Review"},
    {"ID": "S010", "Name": "Sana Iyer", "Branch": "ECE", "Score": 79, "Status": "Pass"},
    {"ID": "S011", "Name": "Yash Malhotra", "Branch": "ME", "Score": 64, "Status": "Pass"},
    {"ID": "S012", "Name": "Naina Kapoor", "Branch": "CSE", "Score": 86, "Status": "Pass"},
]


def create_source_csv() -> None:
    """Write the input records to a CSV file."""
    with CSV_PATH.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=["ID", "Name", "Branch", "Score", "Status"])
        writer.writeheader()
        writer.writerows(STUDENTS)


def read_students() -> list[dict[str, object]]:
    """Read CSV data while converting numeric scores."""
    with CSV_PATH.open("r", newline="", encoding="utf-8") as csv_file:
        students = list(csv.DictReader(csv_file))
    for student in students:
        student["Score"] = float(student["Score"])
    return students


def stats(scores: list[float]) -> dict[str, float | int]:
    """Compute the requested score statistics."""
    return {
        "mean": round(mean(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "count": len(scores),
    }


def build_statistics(students: list[dict[str, object]]) -> dict[str, object]:
    """Build overall and branch-level statistical summaries."""
    branch_scores: dict[str, list[float]] = {}
    for student in students:
        branch_scores.setdefault(str(student["Branch"]), []).append(float(student["Score"]))
    return {
        "overall": stats([float(student["Score"]) for student in students]),
        "by_branch": {branch: stats(scores) for branch, scores in sorted(branch_scores.items())},
    }


def export_json(summary: dict[str, object], cleaned: list[dict[str, object]]) -> None:
    """Export threshold-filtered records and summary as formatted JSON."""
    payload = {
        "threshold": PASS_THRESHOLD,
        "statistics": summary,
        "cleaned_records": cleaned,
    }
    with JSON_PATH.open("w", encoding="utf-8") as json_file:
        json.dump(payload, json_file, indent=2)


def export_xml(summary: dict[str, object], cleaned: list[dict[str, object]]) -> None:
    """Export a structured XML representation."""
    root = ET.Element("student_etl", threshold=str(PASS_THRESHOLD))
    summary_element = ET.SubElement(root, "summary")
    overall = ET.SubElement(summary_element, "overall")
    for key, value in summary["overall"].items():
        ET.SubElement(overall, key).text = str(value)
    branches = ET.SubElement(summary_element, "branches")
    for branch, branch_stats in summary["by_branch"].items():
        branch_element = ET.SubElement(branches, "branch", name=branch)
        for key, value in branch_stats.items():
            ET.SubElement(branch_element, key).text = str(value)
    records = ET.SubElement(root, "cleaned_records")
    for student in cleaned:
        student_element = ET.SubElement(records, "student")
        for key, value in student.items():
            ET.SubElement(student_element, key.lower()).text = str(value)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(XML_PATH, encoding="utf-8", xml_declaration=True)


def export_html(summary: dict[str, object], cleaned: list[dict[str, object]]) -> None:
    """Create a self-contained styled HTML report."""
    branch_rows = "".join(
        (
            f"<tr><td>{branch}</td><td>{data['mean']}</td><td>{data['min']}</td>"
            f"<td>{data['max']}</td><td>{data['count']}</td></tr>"
        )
        for branch, data in summary["by_branch"].items()
    )
    student_rows = "".join(
        (
            f"<tr><td>{student['ID']}</td><td>{student['Name']}</td>"
            f"<td>{student['Branch']}</td><td>{student['Score']}</td>"
            f"<td>{student['Status']}</td></tr>"
        )
        for student in cleaned
    )
    overall = summary["overall"]
    document = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Student ETL Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 2rem; color: #1f2937; }}
h1, h2 {{ color: #0f4c81; }} table {{ border-collapse: collapse; width: 100%; margin-bottom: 1.5rem; }}
th, td {{ border: 1px solid #cbd5e1; padding: .55rem; text-align: left; }}
th {{ background: #0f4c81; color: white; }} tr:nth-child(even) {{ background: #f1f5f9; }}
.summary {{ background: #e0f2fe; padding: 1rem; border-radius: .4rem; }}
</style></head><body>
<h1>Structured Student ETL Report</h1>
<p class="summary">Filter threshold: {PASS_THRESHOLD}. Overall mean: {overall['mean']};
minimum: {overall['min']}; maximum: {overall['max']}; count: {overall['count']}.</p>
<h2>Branch statistics</h2><table><tr><th>Branch</th><th>Mean</th><th>Min</th><th>Max</th><th>Count</th></tr>{branch_rows}</table>
<h2>Cleaned records (score at least {PASS_THRESHOLD})</h2>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>{student_rows}</table>
</body></html>"""
    HTML_PATH.write_text(document, encoding="utf-8")


def main() -> None:
    """Execute the source creation, transformation, and exports."""
    create_source_csv()
    students = read_students()
    summary = build_statistics(students)
    cleaned = [student for student in students if float(student["Score"]) >= PASS_THRESHOLD]
    export_json(summary, cleaned)
    export_xml(summary, cleaned)
    export_html(summary, cleaned)
    print(f"Created {CSV_PATH.name}, {JSON_PATH.name}, {XML_PATH.name}, and {HTML_PATH.name}.")
    print(f"Filtered {len(cleaned)} of {len(students)} records at score >= {PASS_THRESHOLD}.")


if __name__ == "__main__":
    main()
