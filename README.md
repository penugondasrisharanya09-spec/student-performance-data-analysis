# Student Performance Data Analysis Using Python

A beginner-friendly Data Science project that explores a sample student marks dataset using Python, NumPy, Pandas, Matplotlib, and Seaborn.

## Project objectives
- Load and inspect a CSV dataset with Pandas.
- Calculate averages and summary statistics with NumPy and Pandas.
- Create a total score, average score, and performance category.
- Visualize subject-wise marks and student performance.
- Save charts and a cleaned analysis dataset.

## Tools used
- Python 3.9+
- NumPy
- Pandas
- Matplotlib
- Seaborn

## Folder structure
```text
student_performance_data_analysis/
├── data/
│   └── student_scores.csv
├── outputs/                 # Charts and analysis CSV are saved here
├── src/
│   └── analyze_students.py
├── requirements.txt
├── README.md
└── PROJECT_DESCRIPTION.md
```

## Setup and run

1. Install Python 3.9 or later.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Install the libraries:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the analysis:

   ```bash
   python src/analyze_students.py
   ```

The script prints summary results and saves charts and an analyzed CSV file in the `outputs/` folder.

## Dataset
`data/student_scores.csv` is a small illustrative sample dataset created for learning and demonstration. It is not real student or institutional data. Marks are on a 0–100 scale and attendance is represented as a percentage.

## Main analysis
- Dataset dimensions, data types, and missing-value check
- Subject-wise mean, minimum, and maximum
- Student total and average marks
- Performance categories: Excellent (85+), Good (70–84.99), Average (50–69.99), Needs Improvement (below 50)
- Bar chart of average marks by subject
- Histogram of student average marks
- Scatter plot of attendance versus average marks
- Correlation heatmap

## Important note
This is an educational project. Review the code, run it yourself, and update the report with your own screenshots and observations before submitting it for assessment.
