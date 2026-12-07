
from pathlib import Path
from datetime import datetime
import csv

# ==========================================
# TASKFLOW - TASK MANAGEMENT MODULE
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
TASKS_FILE = DATA_DIR / "tasks.csv"

TASK_FIELDS = [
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

CATEGORIES = [
    "Education",
    "Personal",
    "Work",
    "Health",
    "Other"
]

PRIORITIES = ["Low", "Medium", "High"]

STATUSES = ["Pending", "In Progress", "Completed"]


# ==========================================
# 1. INITIALIZE CSV STORAGE
# ==========================================

def initialize_storage():
    """Create the data folder and CSV file."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not TASKS_FILE.exists() or TASKS_FILE.stat().st_size == 0:
        with TASKS_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=TASK_FIELDS)
            writer.writeheader()


# ==========================================
# 2. LOAD TASKS
# ==========================================

def load_tasks():
    """Read all tasks from the CSV file."""

    initialize_storage()

    with TASKS_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


# ==========================================
# 3. SAVE TASKS
# ==========================================

def save_tasks(tasks):
    """Save task records into CSV."""

    with TASKS_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=TASK_FIELDS)
        writer.writeheader()
        writer.writerows(tasks)


# ==========================================
# 4. GENERATE UNIQUE TASK ID
# ==========================================

def generate_task_id(tasks):
    """Generate the next available task ID."""

    if not tasks:
        return 101

    existing_ids = [int(task["task_id"]) for task in tasks]

    return max(existing_ids) + 1


# ==========================================
# 5. VALIDATE DATE
# ==========================================

def validate_date(date_text):
    """Check whether date follows YYYY-MM-DD."""

    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True

    except ValueError:
        return False


# ==========================================
# 6. ADD NEW TASK
# ==========================================

def add_task():

    print("\n========== ADD NEW TASK ==========")

    tasks = load_tasks()

    # Task title
    title = input("Enter task title: ").strip()

    if not title:
        print("Error: Task title cannot be empty!")
        return

    # Description
    description = input("Enter task description: ").strip()

    # Category
    print("\nAvailable Categories:", ", ".join(CATEGORIES))
    category = input("Enter category: ").strip().title()

    if category not in CATEGORIES:
        print("Error: Invalid category!")
        return

    # Priority
    print("\nAvailable Priorities:", ", ".join(PRIORITIES))
    priority = input("Enter priority: ").strip().title()

    if priority not in PRIORITIES:
        print("Error: Invalid priority!")
        return

    # Due date
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()

    if not validate_date(due_date):
        print("Error: Invalid date format or date!")
        return

    # Current date
    created_date = datetime.now().strftime("%Y-%m-%d")

    # Generate task ID
    task_id = generate_task_id(tasks)

    # Create task record
    new_task = {
        "task_id": task_id,
        "title": title,
        "description": description,
        "category": category,
        "priority": priority,
        "status": "Pending",
        "created_date": created_date,
        "due_date": due_date,
        "completed_date": ""
    }

    # Save task
    tasks.append(new_task)
    save_tasks(tasks)

    print("\nTask added successfully!")
    print(f"Your Task ID is: {task_id}")
    print(f"Task Name: {title}")
    print("Status: Pending")


# ==========================================
# 7. VIEW ALL TASKS
# ==========================================

def view_tasks():
    """Display all saved tasks in a formatted table."""

    tasks = load_tasks()

    print("\n" + "=" * 90)
    print("                    TASKFLOW - ALL TASKS")
    print("=" * 90)

    if not tasks:
        print("No tasks found. Please add a task first.")
        return

    print(
        f"{'ID':<6}"
        f"{'TITLE':<25}"
        f"{'CATEGORY':<15}"
        f"{'PRIORITY':<12}"
        f"{'STATUS':<15}"
        f"{'DUE DATE':<12}"
    )

    print("-" * 90)

    for task in tasks:
        print(
            f"{task['task_id']:<6}"
            f"{task['title'][:23]:<25}"
            f"{task['category']:<15}"
            f"{task['priority']:<12}"
            f"{task['status']:<15}"
            f"{task['due_date']:<12}"
        )

    print("=" * 90)
    print(f"Total tasks: {len(tasks)}")


# ==========================================
# 8. UPDATE EXISTING TASK
# ==========================================

def update_task():
    """Update an existing task using its ID."""

    tasks = load_tasks()

    print("\n========== UPDATE TASK ==========")

    if not tasks:
        print("No tasks available to update.")
        return

    task_id = input("Enter Task ID to update: ").strip()

    # Find task
    task = next(
        (t for t in tasks if t["task_id"] == task_id),
        None
    )

    if task is None:
        print("Error: Task ID not found!")
        return

    print("\nCurrent Task Details:")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Category: {task['category']}")
    print(f"Priority: {task['priority']}")
    print(f"Status: {task['status']}")
    print(f"Due Date: {task['due_date']}")

    print("\nPress ENTER to keep the existing value.")

    # Update title
    title = input("New title: ").strip()
    if title:
        task["title"] = title

    # Update description
    description = input("New description: ").strip()
    if description:
        task["description"] = description

    # Update category
    category = input(
        f"New category ({', '.join(CATEGORIES)}): "
    ).strip()

    if category:
        category = category.title()

        if category not in CATEGORIES:
            print("Invalid category! Update cancelled.")
            return

        task["category"] = category

    # Update priority
    priority = input(
        f"New priority ({', '.join(PRIORITIES)}): "
    ).strip()

    if priority:
        priority = priority.title()

        if priority not in PRIORITIES:
            print("Invalid priority! Update cancelled.")
            return

        task["priority"] = priority

    # Update status
    status = input(
        f"New status ({', '.join(STATUSES)}): "
    ).strip()

    if status:
        status = status.title()

        if status not in STATUSES:
            print("Invalid status! Update cancelled.")
            return

        task["status"] = status

    # Update due date
    due_date = input("New due date (YYYY-MM-DD): ").strip()

    if due_date:
        if not validate_date(due_date):
            print("Invalid date! Update cancelled.")
            return

        task["due_date"] = due_date

    # Manage completion date
    if task["status"] == "Completed":
        if not task["completed_date"]:
            task["completed_date"] = datetime.now().strftime("%Y-%m-%d")
    else:
        task["completed_date"] = ""

    # Save changes
    save_tasks(tasks)

    print("\nTask updated successfully!")
    print(f"Updated Task ID: {task_id}")


# ==========================================
# 9. DELETE EXISTING TASK
# ==========================================

def delete_task():
    """Delete a task using its unique ID."""

    tasks = load_tasks()

    print("\n========== DELETE TASK ==========")

    if not tasks:
        print("No tasks available to delete.")
        return

    task_id = input("Enter Task ID to delete: ").strip()

    # Find the requested task
    task = next(
        (t for t in tasks if t["task_id"] == task_id),
        None
    )

    # Check whether task exists
    if task is None:
        print("Error: Task ID not found!")
        return

    # Display task information
    print("\nTask selected for deletion:")
    print(f"ID: {task['task_id']}")
    print(f"Title: {task['title']}")
    print(f"Category: {task['category']}")

    # Ask for confirmation
    confirmation = input(
        "\nAre you sure you want to delete this task? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":

        # Remove task from list
        tasks.remove(task)

        # Save updated records
        save_tasks(tasks)

        print("\nTask deleted successfully!")

    else:
        print("\nDeletion cancelled.")

# ==========================================
# 10. SEARCH TASKS
# ==========================================

def search_tasks():
    import csv
    from pathlib import Path

    file_path = Path(__file__).parent / "data" / "tasks.csv"

    if not file_path.exists():
        print("Task file not found!")
        return

    keyword = input("Enter title or keyword to search: ").strip().lower()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    found = False

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for task in reader:
            searchable_text = " ".join([
                task.get("title", ""),
                task.get("description", ""),
                task.get("category", ""),
                task.get("priority", ""),
                task.get("status", "")
            ]).lower()

            if keyword in searchable_text:
                found = True
                print("\nTask Found!")
                print("-" * 40)
                print(f"ID: {task.get('task_id')}")
                print(f"Title: {task.get('title')}")
                print(f"Description: {task.get('description')}")
                print(f"Category: {task.get('category')}")
                print(f"Priority: {task.get('priority')}")
                print(f"Status: {task.get('status')}")
                print(f"Due Date: {task.get('due_date')}")

    if not found:
        print("No matching tasks found.")

# ==========================================
# RUN MODULE DIRECTLY FOR TESTING
# ==========================================

if __name__ == "__main__":
    initialize_storage()
    add_task()
