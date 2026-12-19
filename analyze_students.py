"""
Student Performance Data Analysis
Run from the project root:
    python src/analyze_students.py
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "student_scores.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

SUBJECTS = ["math", "science", "english", "computer"]


def load_data(file_path: Path) -> pd.DataFrame:
    """Load the CSV dataset and return it as a DataFrame."""
    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")
    return pd.read_csv(file_path)


def prepare_data(df: pd.DataFrame) -> pd.DataFrame:
    """Create total, average, and performance category columns."""
    result = df.copy()

    # Convert subject and attendance columns to numeric values safely.
    numeric_columns = SUBJECTS + ["attendance"]
    for column in numeric_columns:
        result[column] = pd.to_numeric(result[column], errors="coerce")

    # Fill missing subject marks with that subject's mean.
    for subject in SUBJECTS:
        result[subject] = result[subject].fillna(result[subject].mean())

    result["total_marks"] = result[SUBJECTS].sum(axis=1)
    result["average_marks"] = result[SUBJECTS].mean(axis=1)

    conditions = [
        result["average_marks"] >= 85,
        result["average_marks"] >= 70,
        result["average_marks"] >= 50,
    ]
    labels = ["Excellent", "Good", "Average"]
    result["performance"] = np.select(
        conditions, labels, default="Needs Improvement"
    )
    return result


def create_visualizations(df: pd.DataFrame) -> None:
    """Create and save the project's charts."""
    sns.set_theme(style="whitegrid")

    # 1. Average marks by subject
    subject_means = df[SUBJECTS].mean().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    sns.barplot(x=subject_means.index.str.title(), y=subject_means.values)
    plt.title("Average Marks by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "average_marks_by_subject.png", dpi=150)
    plt.close()

    # 2. Distribution of student average marks
    plt.figure(figsize=(8, 5))
    sns.histplot(df["average_marks"], bins=8, kde=True)
    plt.title("Distribution of Student Average Marks")
    plt.xlabel("Average Marks")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "average_marks_distribution.png", dpi=150)
    plt.close()

    # 3. Attendance versus average marks
    plt.figure(figsize=(8, 5))
    sns.scatterplot(
        data=df, x="attendance", y="average_marks",
        hue="performance", s=90
    )
    plt.title("Attendance vs Average Marks")
    plt.xlabel("Attendance (%)")
    plt.ylabel("Average Marks")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "attendance_vs_average.png", dpi=150)
    plt.close()

    # 4. Correlation heatmap
    plt.figure(figsize=(8, 6))
    correlation = df[SUBJECTS + ["attendance", "average_marks"]].corr()
    sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Between Marks and Attendance")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "correlation_heatmap.png", dpi=150)
    plt.close()


def main() -> None:
    df = load_data(DATA_FILE)
    analyzed = prepare_data(df)

    print("\\n--- DATASET OVERVIEW ---")
    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
    print("\\nFirst five records:")
    print(df.head().to_string(index=False))

    print("\\n--- MISSING VALUES ---")
    print(df.isnull().sum())

    print("\\n--- SUBJECT SUMMARY ---")
    print(analyzed[SUBJECTS].agg(["mean", "min", "max"]).round(2))

    print("\\n--- OVERALL RESULTS ---")
    print(f"Class average: {np.mean(analyzed['average_marks']):.2f}")
    print(f"Highest student average: {analyzed['average_marks'].max():.2f}")
    print(f"Lowest student average: {analyzed['average_marks'].min():.2f}")

    print("\\n--- PERFORMANCE COUNTS ---")
    print(analyzed["performance"].value_counts())

    analyzed.to_csv(OUTPUT_DIR / "analyzed_student_scores.csv", index=False)
    create_visualizations(analyzed)

    print(f"\\nAnalysis complete. Results saved in: {OUTPUT_DIR}")
    print("Generated: analyzed CSV and four PNG charts.")


if __name__ == "__main__":
    main()
