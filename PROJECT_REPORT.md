# TASKFLOW
## Smart Task Management and Productivity Analytics System

**BTech Python Capstone Project**

---

## 1. Introduction

TaskFlow is a Python-based web application designed to help users manage daily tasks and monitor their productivity.

The system provides a graphical web interface where users can create, update, delete and track tasks. It also provides productivity analytics through charts and statistical summaries.

## 2. Problem Statement

Managing multiple tasks manually can become difficult. Users may forget deadlines, struggle to prioritize activities and find it difficult to measure their productivity.

TaskFlow addresses these problems through a centralized task management system.

## 3. Objectives

1. Develop a user-friendly task management application.
2. Implement CRUD operations.
3. Organize tasks by category and priority.
4. Track task status and deadlines.
5. Store task records in CSV format.
6. Analyze task completion and productivity.
7. Display analytics using graphical visualizations.

## 4. Technology Stack

| Technology | Application |
|---|---|
| Python | Core programming |
| Flask | Backend web framework |
| HTML | Frontend structure |
| CSS | Interface styling |
| Bootstrap | Responsive design |
| JavaScript | Frontend functionality |
| Pandas | Data analysis |
| Matplotlib | Data visualization |
| Chart.js | Web charts |
| CSV | File storage |
| Pytest | Testing |

## 5. System Modules

### 5.1 Task Management Module

This module handles task creation, viewing, editing and deletion.

### 5.2 Dashboard Module

Displays task statistics, including total tasks, completed tasks, pending tasks and overdue tasks.

### 5.3 Productivity Analytics Module

Analyzes task information and calculates productivity indicators such as completion percentage and task distribution.

### 5.4 Visualization Module

Presents task statistics using graphical charts.

### 5.5 Storage Module

Stores task records in a CSV file for persistent data management.

## 6. Task Information

Each task contains the following fields:

- Task ID
- Title
- Description
- Category
- Priority
- Status
- Created Date
- Due Date
- Completed Date

## 7. System Architecture

The application follows a simple web-based architecture.

**User → Flask Web Application → Task Management Module → CSV Storage → Analytics and Visualization → Dashboard**

## 8. Testing

Automated testing is performed using Pytest.

The project has successfully passed 10 automated tests in the previous test run.

Additional manual validation has been performed for required task titles and task management operations.

## 9. Results

The application provides:

- A working web-based task management interface.
- Task creation, editing and deletion.
- Dashboard statistics.
- Productivity analytics.
- Status and priority charts.
- CSV-based task storage.

## 10. Limitations

- The current application does not include user authentication.
- Advanced search functionality is not included in the current GUI.
- The application uses local CSV storage.

## 11. Future Scope

- User login and registration.
- Advanced search and filtering.
- Email reminders.
- Database integration.
- Advanced productivity reports.
- Cloud deployment.

## 12. Conclusion

TaskFlow demonstrates how Python programming can be used to develop a practical productivity management application.

The project combines web development, file handling, data analysis, visualization and software testing to create a useful task management system.

---

**Project Name:** TaskFlow  
**Project Domain:** Python Application Development  
**Project Type:** BTech Capstone Project
