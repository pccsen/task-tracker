# 📝 Task Tracker CLI

A simple command-line Task Tracker application that lets you manage your tasks directly from the terminal.  
You can add, update, delete tasks, and change their status.  
All data is stored locally in `tasks.json`.

This project is built as part of the **roadmap.sh Task Tracker Project**:  
https://roadmap.sh/projects/task-tracker

---

## 🚀 Features

- Add new tasks  
- Update task description  
- Delete tasks  
- Mark tasks as:
  - `todo`
  - `in-progress`
  - `done`
- List all tasks  
- Filter tasks by status  

---

## 📦 Project Structure

task-tracker/
│
├── task_cli.py # Main CLI script
├── tasks.json # Auto-generated storage file
└── README.md


---

## 🔧 Installation & Usage

### 1. Clone the repository

```bash
git clone https://github.com/pccsen/task-tracker.git
cd task-tracker-cli
```

Example: adding a new task:
```bash
python task_cli.py add "skinut senu 5000 na kaspi"
```


