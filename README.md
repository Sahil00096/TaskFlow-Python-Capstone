# TaskFlow – Smart Task Management and Productivity Analytics

## 1. Project Overview

TaskFlow is a Python-based task management and productivity analytics application developed as a BTech Python Capstone Project.

The application provides a web-based graphical interface that allows users to manage daily tasks, track their progress, organize priorities, and analyze productivity through visual charts.

## 2. Project Objectives

- Create, update, view, and delete tasks.
- Organize tasks using categories and priorities.
- Track task status and due dates.
- Store task information using CSV files.
- Analyze productivity and task completion.
- Display analytics through interactive charts.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML | Web page structure |
| CSS | Styling |
| Bootstrap | Responsive UI |
| JavaScript | Frontend functionality |
| Chart.js | Data visualization |
| Pandas | Data analysis |
| CSV | Data storage |
| Pytest | Software testing |

## 4. Main Features

### Task Management
- Add new tasks.
- View all tasks.
- Edit existing tasks.
- Delete tasks.
- Assign categories and priorities.
- Set due dates and task statuses.

### Dashboard
- Display total tasks.
- Display completed and pending tasks.
- Monitor overdue tasks.

### Productivity Analytics
- Calculate task completion percentage.
- Analyze task status distribution.
- Analyze priority distribution.
- Display graphical reports.

## 5. Project Structure

```text
TaskFlow/
│
├── app.py
├── main.py
├── task_manager.py
├── productivity.py
├── visualization.py
│
├── data/
│   └── tasks.csv
│
├── charts/
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── tasks.html
│   ├── analytics.html
│   └── edit.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
└── tests/
    └── test_taskflow.py
```

## 6. Installation and Execution

### Step 1: Install Python

Install Python 3 on your computer.

### Step 2: Install Dependencies

Open the terminal in the project folder and run:

```bash
pip install flask pandas matplotlib pytest
```

### Step 3: Run the Application

```bash
python app.py
```

### Step 4: Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

## 7. Testing

The project includes automated tests using Pytest.

Run the tests using:

```bash
pytest -v
```

The project has previously passed all 10 automated tests.

## 8. Expected Outcomes

TaskFlow provides a simple and organized platform for managing daily activities. It helps users monitor their work, understand task completion patterns, and improve productivity through data visualization.

## 9. Future Enhancements

- User authentication and account management.
- Advanced task search and filtering.
- Email and notification reminders.
- Database integration.
- Advanced productivity reports.

## 10. Conclusion

TaskFlow demonstrates the practical application of Python programming, web development, file handling, data analysis, visualization, and software testing in a real-world productivity management system.

**Project Name:** TaskFlow  
**Project Type:** Python Capstone Project  
**Domain:** Task Management and Productivity Analytics
