#utils.py
from notion_service import create_task

def insert_tasks(tasks):
    for task in tasks:
        try:
            create_task(task)
            print(f"✔ {task['nombre']}")
        except Exception as e:
            print(f"❌ Error: {e}")