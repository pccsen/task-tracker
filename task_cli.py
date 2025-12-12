import json
import sys
import os
from datetime import datetime

FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except:
        return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(description):
    tasks = load_tasks()
    new_id = tasks[-1]["id"] + 1 if tasks else 1
    now = datetime.now().isoformat()

    task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now,
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f"Task uspeshno dobavlen (ID: {new_id})")

def update_task(task_id, new_description):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = new_description
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print("Task obnavlen uspeshno")
            return
    print("error: task ne naiden")

def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print("error: task ne naiden")
        return
    save_tasks(new_tasks)
    print("Task uspeshno udalen")

def mark_status(task_id, status):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Task pomechan kak {status}")
            return
    print("error: task ne naiden")

def list_tasks(filter_status=None):
    tasks = load_tasks()
    if filter_status:
        tasks = [t for t in tasks if t["status"] == filter_status]

    if not tasks:
        print("task ne naiden")
        return

    for t in tasks:
        print(f"[{t['id']}] {t['description']} | {t['status']}")

def main():
    if len(sys.argv) < 2:
        print("usage: python task_cli.py <command> [args]")
        return

    command = sys.argv[1]

    if command == "add":
        add_task(" ".join(sys.argv[2:]))

    elif command == "update":
        update_task(int(sys.argv[2]), " ".join(sys.argv[3:]))

    elif command == "delete":
        delete_task(int(sys.argv[2]))

    elif command == "mark-in-progress":
        mark_status(int(sys.argv[2]), "in-progress")

    elif command == "mark-done":
        mark_status(int(sys.argv[2]), "done")

    elif command == "list":
        if len(sys.argv) == 2:
            list_tasks()
        else:
            list_tasks(sys.argv[2])

    else:
        print("idkt command")

if __name__ == "__main__":
    main()
