#main.py
from generator import generate_plan
from utils import insert_tasks

def main():
    print("🧠 Notion AI Planner iniciado...")

    tasks = generate_plan()

    print("📤 Enviando a Notion...")
    insert_tasks(tasks)

    print("🚀 Semana generada automáticamente en Notion✅")

if __name__ == "__main__":
    main()