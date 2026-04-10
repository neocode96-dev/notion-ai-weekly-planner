#create_db.py
from notion_client import Client
import sys
import os
from dotenv import load_dotenv
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

load_dotenv()

NOTION_API_KEY = os.getenv("NOTION_API_KEY")
PARENT_PAGE_ID = os.getenv("NOTION_PAGE_ID")

notion = Client(auth=NOTION_API_KEY)


def create_database():
    response = notion.databases.create(
        parent={"type": "page_id", "page_id": PARENT_PAGE_ID},
        title=[
            {"type": "text", "text": {"content": "Plan Semanal Automatizado"}}
        ],
        properties={
            "Name": {"title": {}},

            "Fecha": {"date": {}},

            "Tipo": {
                "select": {
                    "options": [
                        {"name": "Entrenamiento"},
                        {"name": "Comida"}
                    ]
                }
            },

            "Dia": {  # 🔥 SIN TILDE
                "select": {
                    "options": [
                        {"name": "Lunes"},
                        {"name": "Martes"},
                        {"name": "Miercoles"},
                        {"name": "Jueves"},
                        {"name": "Viernes"},
                        {"name": "Sabado"},
                        {"name": "Domingo"}
                    ]
                }
            },

            "Completado": {"checkbox": {}},

            "Descripcion": {  # 🔥 SIN TILDE
                "rich_text": {}
            }
        }
    )

    print("✅ Database creada")
    print("📌 DATABASE_ID:", response["id"])

    return response


if __name__ == "__main__":
    create_database()