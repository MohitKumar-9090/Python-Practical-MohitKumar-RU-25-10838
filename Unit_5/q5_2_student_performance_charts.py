# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 5 | Question Number: 5.2
"""Pandas student-performance calculations with three high-DPI Matplotlib charts."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


OUTPUT_DIR = Path(__file__).resolve().parent
CSV_PATH = OUTPUT_DIR / "student_performance.csv"
BAR_PATH = OUTPUT_DIR / "subject_averages_bar.png"
PIE_PATH = OUTPUT_DIR / "grade_distribution_pie.png"
HISTOGRAM_PATH = OUTPUT_DIR / "percentage_histogram.png"
SUBJECTS = ["Python", "Mathematics", "Database", "Networking", "Communication"]


def create_student_dataframe() -> pd.DataFrame:
    """Create a deterministic dataset of 22 students across five subjects."""
    rows = [
        ("S001", "Aarav", 88, 82, 84, 79, 90),
        ("S002", "Diya", 76, 80, 78, 74, 82),
        ("S003", "Kabir", 64, 59, 62, 68, 60),
        ("S004", "Isha", 94, 91, 89, 92, 95),
        ("S005", "Rohan", 55, 58, 52, 61, 57),
        ("S006", "Ananya", 83, 86, 88, 80, 85),
        ("S007", "Vivaan", 71, 69, 73, 75, 70),
        ("S008", "Meera", 97, 94, 96, 93, 98),
        ("S009", "Aditya", 48, 52, 50, 45, 54),
        ("S010", "Sana", 79, 77, 81, 83, 80),
        ("S011", "Yash", 66, 63, 68, 65, 67),
        ("S012", "Naina", 91, 89, 93, 90, 92),
        ("S013", "Reyansh", 58, 61, 56, 60, 59),
        ("S014", "Kiara", 85, 87, 84, 88, 86),
        ("S015", "Dev", 73, 71, 75, 69, 72),
        ("S016", "Tanya", 62, 64, 60, 63, 65),
        ("S017", "Arnav", 88, 84, 86, 90, 87),
        ("S018", "Myra", 52, 49, 55, 51, 53),
        ("S019", "Siddharth", 77, 79, 76, 78, 80),
        ("S020", "Aditi", 93, 95, 91, 94, 92),
        ("S021", "Laksh", 69, 66, 70, 68, 67),
        ("S022", "Prisha", 81, 83, 80, 84, 82),
    ]
    return pd.DataFrame(rows, columns=["Student_ID", "Name", *SUBJECTS])


def grade_for(percentage: float) -> str:
    """Map an overall percentage to A/B/C/D/F."""
    if percentage >= 85:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "F"


def add_calculations(students: pd.DataFrame) -> pd.DataFrame:
    """Calculate totals, percentages, and grades."""
    calculated = students.copy()
    calculated["Total"] = calculated[SUBJECTS].sum(axis=1)
    calculated["Percentage"] = (calculated["Total"] / (len(SUBJECTS) * 100) * 100).round(2)
    calculated["Grade"] = calculated["Percentage"].apply(grade_for)
    return calculated


def create_bar_chart(subject_averages: pd.Series) -> None:
    """Save a colored bar chart with value labels, grid, title, and legend."""
    figure, axis = plt.subplots(figsize=(10, 6))
    bars = axis.bar(
        subject_averages.index,
        subject_averages.values,
        color=["#2563eb", "#0ea5e9", "#14b8a6", "#8b5cf6", "#f59e0b"],
        label="Average marks",
    )
    axis.bar_label(bars, labels=[f"{value:.1f}" for value in subject_averages.values], padding=3)
    axis.set_ylim(0, 100)
    axis.set_ylabel("Average marks (out of 100)")
    axis.set_title("Average Marks by Subject")
    axis.grid(axis="y", linestyle="--", alpha=0.55)
    axis.legend()
    figure.tight_layout()
    figure.savefig(BAR_PATH, dpi=300, bbox_inches="tight")
    plt.close(figure)


def create_pie_chart(students: pd.DataFrame) -> None:
    """Save an exploded grade-distribution pie chart."""
    grade_counts = students["Grade"].value_counts().sort_index()
    top_position = int(grade_counts.argmax())
    explode = [0.10 if position == top_position else 0 for position in range(len(grade_counts))]
    figure, axis = plt.subplots(figsize=(8, 7))
    wedges, _, _ = axis.pie(
        grade_counts.values,
        explode=explode,
        labels=grade_counts.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=["#22c55e", "#3b82f6", "#f59e0b", "#ef4444", "#6b7280"][: len(grade_counts)],
        wedgeprops={"edgecolor": "white"},
    )
    axis.set_title("Grade Distribution")
    axis.legend(wedges, grade_counts.index, title="Grades", loc="best")
    figure.tight_layout()
    figure.savefig(PIE_PATH, dpi=300, bbox_inches="tight")
    plt.close(figure)


def create_histogram(students: pd.DataFrame) -> None:
    """Save a percentage histogram with grid, title, and legend."""
    figure, axis = plt.subplots(figsize=(10, 6))
    axis.hist(
        students["Percentage"],
        bins=7,
        color="#7c3aed",
        edgecolor="white",
        alpha=0.85,
        label="Students",
    )
    axis.set_xlabel("Overall percentage")
    axis.set_ylabel("Number of students")
    axis.set_title("Distribution of Overall Student Percentages")
    axis.grid(axis="y", linestyle="--", alpha=0.55)
    axis.legend()
    figure.tight_layout()
    figure.savefig(HISTOGRAM_PATH, dpi=300, bbox_inches="tight")
    plt.close(figure)


def main() -> None:
    """Create the performance CSV and all required high-DPI charts."""
    students = add_calculations(create_student_dataframe())
    students.to_csv(CSV_PATH, index=False)
    subject_averages = students[SUBJECTS].mean().round(2)

    print("=== Student Performance Report ===")
    print("Subject averages:")
    print(subject_averages.to_string())
    print("\nGrade distribution:")
    print(students["Grade"].value_counts().sort_index().to_string())

    create_bar_chart(subject_averages)
    create_pie_chart(students)
    create_histogram(students)
    print(f"\nSaved {CSV_PATH.name} and three chart images.")


if __name__ == "__main__":
    main()
