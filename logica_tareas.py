tareas = []
contador_id = 1

def agregar_tarea(descripcion, categoria, prioridad):
    global contador_id
    
    
    nueva_tarea = {
        "id": contador_id,
        "descripcion": descripcion,
        "categoria": categoria,
        "prioridad": prioridad,
        "completada": False
    }
    
    tareas.append(nueva_tarea)
    contador_id += 1 

def obtener_todas_las_tareas():
    return tareas

def filtrar_tareas(criterio, valor):
    tareas_filtradas = []
    
    
    for tarea in tareas:
        if tarea[criterio] == valor:
            tareas_filtradas.append(tarea)
            
    return tareas_filtradas

def marcar_completada(id_tarea):
    
    for tarea in tareas:
        if tarea["id"] == id_tarea:
            tarea["completada"] = True
            return True 
    return False 

def eliminar_tarea(id_tarea):
   
    for tarea in tareas:
        if tarea["id"] == id_tarea:
            tareas.remove(tarea)
            return True 
    return False 