
from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
import task_manager as tm

app = Flask(__name__)
app.secret_key = "taskflow-secret-key"

# Initialize CSV storage
tm.initialize_storage()


# =====================================
# 1. DASHBOARD
# =====================================

@app.route("/")
def dashboard():

    tasks = tm.load_tasks()

    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks
        if task["status"] == "Completed"
    )

    pending_tasks = sum(
        1 for task in tasks
        if task["status"] == "Pending"
    )

    today = datetime.now().strftime("%Y-%m-%d")

    overdue_tasks = sum(
        1 for task in tasks
        if task["due_date"]
        and task["due_date"] < today
        and task["status"] != "Completed"
    )

    return render_template(
        "dashboard.html",
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        overdue_tasks=overdue_tasks
    )


# =====================================
# 2. VIEW TASKS
# =====================================

@app.route("/tasks")
def tasks_page():

    tasks = tm.load_tasks()

    return render_template(
        "tasks.html",
        tasks=tasks
    )


# =====================================
# 3. ADD TASK
# =====================================

@app.route("/add", methods=["POST"])
def add_task():

    title = request.form.get("title", "").strip()
    category = request.form.get("category", "").strip().title()
    priority = request.form.get("priority", "").strip().title()
    due_date = request.form.get("due_date", "").strip()
    status = request.form.get("status", "Pending").strip().title()

    if not title:
        flash("Task title is required!", "danger")
        return redirect(url_for("tasks_page"))

    if category not in tm.CATEGORIES:
        flash("Invalid category!", "danger")
        return redirect(url_for("tasks_page"))

    if priority not in tm.PRIORITIES:
        flash("Invalid priority!", "danger")
        return redirect(url_for("tasks_page"))

    if status not in tm.STATUSES:
        flash("Invalid status!", "danger")
        return redirect(url_for("tasks_page"))

    if due_date and not tm.validate_date(due_date):
        flash("Invalid due date!", "danger")
        return redirect(url_for("tasks_page"))

    tasks = tm.load_tasks()

    task_id = tm.generate_task_id(tasks)

    completed_date = (
        datetime.now().strftime("%Y-%m-%d")
        if status == "Completed" else ""
    )

    new_task = {
        "task_id": task_id,
        "title": title,
        "description": "",
        "category": category,
        "priority": priority,
        "status": status,
        "created_date": datetime.now().strftime("%Y-%m-%d"),
        "due_date": due_date,
        "completed_date": completed_date
    }

    tasks.append(new_task)
    tm.save_tasks(tasks)

    flash("Task added successfully!", "success")

    return redirect(url_for("tasks_page"))


# =====================================
# 4. DELETE TASK
# =====================================

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    tasks = tm.load_tasks()

    updated_tasks = [
        task for task in tasks
        if int(task["task_id"]) != task_id
    ]

    if len(updated_tasks) == len(tasks):
        flash("Task not found!", "danger")
    else:
        tm.save_tasks(updated_tasks)
        flash("Task deleted successfully!", "success")

    return redirect(url_for("tasks_page"))


# =====================================
# 5. EDIT TASK
# =====================================

@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):

    tasks = tm.load_tasks()

    task = next(
        (t for t in tasks if int(t["task_id"]) == task_id),
        None
    )

    if task is None:
        flash("Task not found!", "danger")
        return redirect(url_for("tasks_page"))

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip().title()
        priority = request.form.get("priority", "").strip().title()
        status = request.form.get("status", "").strip().title()
        due_date = request.form.get("due_date", "").strip()

        if not title:
            flash("Task title is required!", "danger")
            return redirect(url_for("edit_task", task_id=task_id))

        if category not in tm.CATEGORIES:
            flash("Invalid category!", "danger")
            return redirect(url_for("edit_task", task_id=task_id))

        if priority not in tm.PRIORITIES:
            flash("Invalid priority!", "danger")
            return redirect(url_for("edit_task", task_id=task_id))

        if status not in tm.STATUSES:
            flash("Invalid status!", "danger")
            return redirect(url_for("edit_task", task_id=task_id))

        if due_date and not tm.validate_date(due_date):
            flash("Invalid due date!", "danger")
            return redirect(url_for("edit_task", task_id=task_id))

        task["title"] = title
        task["category"] = category
        task["priority"] = priority
        task["status"] = status
        task["due_date"] = due_date

        if status == "Completed" and not task.get("completed_date"):
            task["completed_date"] = datetime.now().strftime("%Y-%m-%d")
        elif status != "Completed":
            task["completed_date"] = ""

        tm.save_tasks(tasks)

        flash("Task updated successfully!", "success")
        return redirect(url_for("tasks_page"))

    return render_template("edit.html", task=task)

# =====================================
# 5. ANALYTICS
# =====================================

@app.route("/analytics")
def analytics():

    tasks = tm.load_tasks()

    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks
        if task["status"] == "Completed"
    )

    completion_rate = (
        round((completed_tasks / total_tasks) * 100, 2)
        if total_tasks > 0 else 0
    )

    status_data = {
        status: sum(
            1 for task in tasks
            if task["status"] == status
        )
        for status in tm.STATUSES
    }

    priority_data = {
        priority: sum(
            1 for task in tasks
            if task["priority"] == priority
        )
        for priority in tm.PRIORITIES
    }

    return render_template(
        "analytics.html",
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        completion_rate=completion_rate,
        status_data=status_data,
        priority_data=priority_data
    )


# =====================================
# 7. RUN APPLICATION
# =====================================

if __name__ == "__main__":
    app.run(debug=True)
