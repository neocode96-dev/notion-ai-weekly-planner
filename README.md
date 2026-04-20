# 🧠 PLANEADOR AUTOMATIZADO NOTION + PYTHON

Automatiza tu semana completa en segundos usando Python + Notion.

👉 Genera tareas automáticamente  
👉 Las organiza por días  
👉 Las inserta directo en Notion  
👉 Listo para ejecutar  

---

## ⚡ Demo

Imagina esto:

- Ejecutas un comando
- Tu Notion está vacío
- En segundos… tienes toda tu semana lista
bash python main.py
`

Boom. Productividad automática.

---

## 🚀 Instalación (Plug & Play)

### 1. Clonar repositorio
bash git clone https://github.com/neocode96-dev/notion-planner.git cd notion-planner
---

### 2. Crear entorno virtual (opcional pero recomendado)
bash python -m venv venv # Windows venv\Scripts\activate # Mac/Linux source venv/bin/activate
---

### 3. Instalar dependencias
bash pip install -r requirements.txt
---

### 4. Configurar variables de entorno
bash cp .env.example .env
Editar `.env`:
NOTION_API_KEY=tu_api_key NOTION_DATABASE_ID=tu_database_id NOTION_PAGE_ID=tu_page_id
---

## 🔑 Cómo obtener credenciales de Notion

1. Ve a [https://www.notion.so/my-integrations](https://www.notion.so/my-integrations)
2. Crea una integración
3. Copia tu API Key

---

## 🗂️ Crear la base de datos automáticamente
bash python scripts/create_db.py
Esto:

✅ Crea una base de datos en Notion
✅ Te devuelve el DATABASE_ID

Luego:

👉 Copia ese ID en tu `.env`

---

## ▶️ Ejecutar el proyecto
bash python main.py
Resultado:

✔ Tu semana generada automáticamente
✔ Tareas organizadas
✔ Lista para ejecutar

---

## ⭐ Si te sirve...

Dale una estrella ⭐ al repo
y sígueme para más proyectos de automatización + IA

---

## 📢 Nota

Este proyecto es una base lista para escalar.
Puedes adaptarlo a:

* Estudio
* Trabajo
* Hábitos
* Fitness
python main.py
