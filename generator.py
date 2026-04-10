#generator.py
from datetime import datetime, timedelta

DAYS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]

def generate_plan():
    today = datetime.now()
    tasks = []

    for i in range(7):
        date = today + timedelta(days=i)
        day_name = DAYS[date.weekday()]

        # Entrenamiento
        tasks.append({
            "nombre": f"Entrenamiento {day_name}",
            "fecha": date.strftime("%Y-%m-%d"),
            "tipo": "Entrenamiento",
            "descripcion": "Rutina de fuerza + cardio 45 min",
            "dia": day_name
        })

        # Comida
        tasks.append({
            "nombre": f"Comida saludable {day_name}",
            "fecha": date.strftime("%Y-%m-%d"),
            "tipo": "Comida",
            "descripcion": "Proteína + carbohidratos + vegetales",
            "dia": day_name
        })

    return tasks