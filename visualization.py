
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# File location
BASE_DIR = Path(__file__).resolve().parent
TASKS_FILE = BASE_DIR / "data" / "tasks.csv"
CHART_DIR = BASE_DIR / "charts"

CHART_DIR.mkdir(exist_ok=True)


def create_visualizations():

    if not TASKS_FILE.exists():
        print("Tasks CSV file not found!")
        return

    df = pd.read_csv(TASKS_FILE)

    if df.empty:
        print("No tasks available for visualization!")
        return

    # Clean data
    for col in ["status", "priority", "category"]:
        df[col] = df[col].fillna("Unknown").astype(str).str.strip().str.title()

    # 1. Task Status Chart
    status_counts = df["status"].value_counts()

    plt.figure(figsize=(8, 5))
    status_counts.plot(kind="bar")
    plt.title("Task Status Distribution")
    plt.xlabel("Status")
    plt.ylabel("Number of Tasks")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "task_status.png")
    plt.show()
    plt.close()

    # 2. Priority Chart
    priority_counts = df["priority"].value_counts()

    plt.figure(figsize=(8, 5))
    priority_counts.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Task Priority Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "task_priority.png")
    plt.show()
    plt.close()

    # 3. Category Chart
    category_counts = df["category"].value_counts()

    plt.figure(figsize=(8, 5))
    category_counts.plot(kind="bar")
    plt.title("Tasks by Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "task_category.png")
    plt.show()
    plt.close()

    print("All visualizations generated successfully!")
    print(f"Charts saved in: {CHART_DIR}")


if __name__ == "__main__":
    create_visualizations()
