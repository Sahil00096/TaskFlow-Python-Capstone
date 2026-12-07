
import pandas as pd
import pytest
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
TASKS_FILE = BASE_DIR / "data" / "tasks.csv"

# Required CSV columns
REQUIRED_COLUMNS = [
    "task_id",
    "title",
    "description",
    "category",
    "priority",
    "status",
    "created_date",
    "due_date",
    "completed_date"
]


def load_tasks():
    return pd.read_csv(TASKS_FILE)


def test_csv_file_exists():
    assert TASKS_FILE.exists()


def test_csv_not_empty():
    df = load_tasks()
    assert not df.empty


def test_required_columns():
    df = load_tasks()
    for column in REQUIRED_COLUMNS:
        assert column in df.columns


def test_unique_task_ids():
    df = load_tasks()
    assert df["task_id"].is_unique


def test_task_titles_not_empty():
    df = load_tasks()
    assert df["title"].notna().all()
    assert df["title"].astype(str).str.strip().ne("").all()


def test_valid_priorities():
    df = load_tasks()
    valid_priorities = ["Low", "Medium", "High"]

    assert df["priority"].isin(valid_priorities).all()


def test_valid_status():
    df = load_tasks()
    valid_status = ["Pending", "In Progress", "Completed"]

    assert df["status"].isin(valid_status).all()


def test_valid_dates():
    df = load_tasks()

    created = pd.to_datetime(df["created_date"], errors="coerce")
    due = pd.to_datetime(df["due_date"], errors="coerce")

    assert created.notna().all()
    assert due.notna().all()


def test_completed_tasks_have_completion_date():
    df = load_tasks()

    completed = df[df["status"] == "Completed"]

    if not completed.empty:
        dates = pd.to_datetime(
            completed["completed_date"], errors="coerce"
        )
        assert dates.notna().all()


def test_task_count():
    df = load_tasks()
    assert len(df) >= 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
