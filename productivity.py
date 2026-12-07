
import pandas as pd
from pathlib import Path

# ==========================================
# TASKFLOW - PRODUCTIVITY ANALYSIS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
TASKS_FILE = BASE_DIR / "data" / "tasks.csv"


def load_task_data():

    if not TASKS_FILE.exists():
        print("Tasks CSV file does not exist!")
        return None

    try:
        df = pd.read_csv(TASKS_FILE)

        if df.empty:
            print("No task records found.")
            print("Please add some tasks first.")
            return None

        required_columns = [
            "task_id", "title", "category",
            "priority", "status", "due_date"
        ]

        if not all(col in df.columns for col in required_columns):
            print("Invalid CSV structure!")
            return None

        return df

    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print(f"CSV reading error: {error}")
        return None


# ==========================================
# PRODUCTIVITY ANALYSIS
# ==========================================

def analyze_productivity():

    df = load_task_data()

    if df is None:
        return

    # Clean data
    for col in ["status", "category", "priority"]:
        df[col] = df[col].fillna("Unknown").astype(str).str.strip()

    df["status"] = df["status"].str.title()
    df["priority"] = df["priority"].str.title()

    # Task statistics
    total = len(df)

    completed = (df["status"] == "Completed").sum()
    pending = (df["status"] == "Pending").sum()
    progress = (df["status"] == "In Progress").sum()

    completion_rate = (completed / total * 100) if total > 0 else 0

    # Overdue tasks
    due_dates = pd.to_datetime(df["due_date"], errors="coerce")
    today = pd.Timestamp.today().normalize()

    overdue = (
        (due_dates < today) &
        (df["status"] != "Completed")
    ).sum()

    # ======================================
    # DISPLAY REPORT
    # ======================================

    print("\n" + "=" * 50)
    print("         TASKFLOW PRODUCTIVITY REPORT")
    print("=" * 50)

    print(f"Total Tasks       : {total}")
    print(f"Completed Tasks   : {completed}")
    print(f"Pending Tasks     : {pending}")
    print(f"In Progress Tasks : {progress}")
    print(f"Overdue Tasks     : {overdue}")

    print("-" * 50)

    print(f"Completion Rate   : {completion_rate:.2f}%")

    print("=" * 50)

    # ======================================
    # CATEGORY ANALYSIS
    # ======================================

    print("\nCATEGORY-WISE PRODUCTIVITY")

    category_report = df.groupby("category").agg(
        Total_Tasks=("task_id", "count"),
        Completed_Tasks=(
            "status",
            lambda x: (x == "Completed").sum()
        )
    )

    print(category_report.to_string())

    # ======================================
    # PRIORITY ANALYSIS
    # ======================================

    print("\nPRIORITY-WISE DISTRIBUTION")

    print(df["priority"].value_counts().to_string())

    # ======================================
    # STATUS ANALYSIS
    # ======================================

    print("\nTASK STATUS DISTRIBUTION")

    print(df["status"].value_counts().to_string())

    print("\nAnalysis completed successfully!")


if __name__ == "__main__":
    analyze_productivity()

