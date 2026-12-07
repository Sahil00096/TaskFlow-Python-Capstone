
# TASKFLOW - PROJECT DESIGN

## 1. Project Title
TaskFlow - Python-Based Productivity Management System

## 2. Problem Statement
Students and individuals often struggle to
manage daily tasks, track deadlines,
prioritize activities and measure their
productivity.

TaskFlow aims to solve this problem by
providing a Python-based system that
organizes tasks, tracks progress and
analyzes productivity.

## 3. Project Objectives
1. To develop a Python-based task management system.
2. To organize tasks according to category and priority.
3. To track task completion and deadlines.
4. To analyze productivity using Pandas.
5. To generate meaningful charts using Matplotlib.

## 4. Target Users
- College students
- Working professionals
- Individuals managing daily activities
- Anyone interested in improving productivity

## 5. Main Features
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Search Task
6. Productivity Analysis
7. Generate Charts

## 6. Task Categories
- Education
- Personal
- Work
- Health
- Other

## 7. Priority Levels
- Low
- Medium
- High

## 8. Task Status
- Pending
- In Progress
- Completed

## 9. Storage Method
CSV File

## 10. Expected Outputs
- Successfully added and stored task records.
- Updated task information.
- Search and filter results.
- Pending and completed task summaries.
- Productivity percentage.
- Category-wise productivity analysis.
- Graphs and charts showing task trends.


## 11. Task Data Structure

| Field | Data Type |
|---|---|
| task_id | Integer |
| title | String |
| description | String |
| category | String |
| priority | String |
| status | String |
| created_date | Date |
| due_date | Date |
| completed_date | Date/Empty |

## 12. Business Rules

1. Every task must have a unique ID.
2. Task title cannot be empty.
3. Priority must be Low, Medium or High.
4. Category must be predefined.
5. Status must be Pending, In Progress or Completed.
6. Dates must follow YYYY-MM-DD format.
7. Completed tasks must have a completion date.
8. Invalid input must not be saved.

## 13. Productivity Metrics

1. Total Tasks
2. Completed Tasks
3. Pending Tasks
4. Overdue Tasks
5. Task Completion Rate
6. Category-wise Productivity
7. Priority-wise Task Distribution
