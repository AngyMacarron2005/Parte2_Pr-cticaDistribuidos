from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

# Inicializamos la aplicación FastAPI
app = FastAPI(title="API REST de Tareas (TODO List)")

# Modelo de validación de datos para cuando el cliente envíe un POST
class TareaCreate(BaseModel):
    titulo: str
    descripcion: str

# Base de datos en memoria (Diccionario)
# Estructura: { id_tarea: { "id": 1, "titulo": "...", "descripcion": "...", "estado": "..." } }
tareas_db: Dict[int, dict] = {}
contador_id = 1

@app.get("/tareas")
def obtener_tareas():
    """Retorna lista de todas las tareas en JSON."""
    # Retornamos solo los valores del diccionario como una lista
    return list(tareas_db.values())

@app.get("/tareas/{id}")
def obtener_tarea(id: int):
    """Retorna una tarea por ID, o 404 si no existe."""
    if id not in tareas_db:
        # FastAPI maneja automáticamente el retorno del JSON con el código de error
        raise HTTPException(status_code=404, detail=f"Error 404: La tarea con ID {id} no existe.")
    return tareas_db[id]

@app.post("/tareas", status_code=201)
def crear_tarea(tarea: TareaCreate):
    """Crea una nueva tarea recibiendo titulo y descripcion."""
    global contador_id
    nueva_tarea = {
        "id": contador_id,
        "titulo": tarea.titulo,
        "descripcion": tarea.descripcion,
        "estado": "pendiente" # Estado inicial por defecto
    }
    tareas_db[contador_id] = nueva_tarea
    contador_id += 1
    return nueva_tarea

@app.put("/tareas/{id}")
def completar_tarea(id: int):
    """Actualiza el estado de la tarea a 'completada'."""
    if id not in tareas_db:
        raise HTTPException(status_code=404, detail=f"Error 404: No se puede actualizar, la tarea con ID {id} no existe.")
    
    tareas_db[id]["estado"] = "completada"
    return tareas_db[id]

@app.delete("/tareas/{id}")
def eliminar_tarea(id: int):
    """Elimina una tarea por ID."""
    if id not in tareas_db:
        raise HTTPException(status_code=404, detail=f"Error 404: No se puede eliminar, la tarea con ID {id} no existe.")
    
    tarea_eliminada = tareas_db.pop(id)
    return {"mensaje": "Tarea eliminada con éxito", "tarea": tarea_eliminada}