#notion_service
from notion_client import Client
from config import NOTION_API_KEY, NOTION_DATABASE_ID

# Inicializar cliente
notion = Client(auth=NOTION_API_KEY)


def create_task(task):
    """
    Crea una tarea en Notion con:
    - Propiedades (DB)
    - Icono dinámico
    - Checklist interno
    """

    return notion.pages.create(
        parent={"database_id": NOTION_DATABASE_ID},

        # 🔹 ICONO DINÁMICO
        icon={
            "type": "emoji",
            "emoji": "🏋️" if task["tipo"] == "Entrenamiento" else "🍽️"
        },

        # 🔹 PROPIEDADES DE LA DATABASE
        properties={
            "Name": {
                "title": [{"text": {"content": task["nombre"]}}]
            },
            "Fecha": {
                "date": {"start": task["fecha"]}
            },
            "Tipo": {
                "select": {"name": task["tipo"]}
            },
            "Dia": {
                "select": {"name": task["dia"]}
            },
            "Completado": {
                "checkbox": False
            },
            "Descripcion": {
                "rich_text": [{"text": {"content": task["descripcion"]}}]
            }
        },

        # 🔹 CONTENIDO INTERNO (CHECKLIST)
        children=[
            {
                "object": "block",
                "type": "to_do",
                "to_do": {
                    "rich_text": [
                        {"text": {"content": "Completar tarea"}}
                    ],
                    "checked": False
                }
            },
            {
                "object": "block",
                "type": "to_do",
                "to_do": {
                    "rich_text": [
                        {"text": {"content": "Registrar progreso"}}
                    ],
                    "checked": False
                }
            }
        ]
    )