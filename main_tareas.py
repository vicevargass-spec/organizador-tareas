import logica_tareas

while True:
    print("\n--- MENU ---")
    print("1. Agregar tarea")
    print("2. Ver todas las tareas")
    print("3. Filtrar por categoria")
    print("4. Completar tarea")
    print("5. Eliminar tarea")
    print("6. Salir")
    
    opcion = input("Elija una opcion: ")
    
    if opcion == "1":
        desc = input("Descripcion: ")
        cat = input("Categoría: ")
        prio = input("Prioridad: ")
        
       
        logica_tareas.agregar_tarea(desc, cat, prio)
        print("¡Tarea agregada!")
        
    elif opcion == "2":
        print("\n--- LISTA DE TAREAS ---")
        lista = logica_tareas.obtener_todas_las_tareas()
        
       
        for t in lista:
           
            if t["completada"] == True:
                estado = "Completada"
            else:
                estado = "Pendiente"
                
            print("ID:", t["id"], "|", t["descripcion"], "| Cat:", t["categoria"], "| Estado:", estado)
            
    elif opcion == "3":
        valor = input("¿Que categoria quiere buscar?: ")
        
        resultado = logica_tareas.filtrar_tareas("categoria", valor)
        
        print("\n--- TAREAS ENCONTRADAS ---")
        for t in resultado:
            print("ID:", t["id"], "|", t["descripcion"])
            
    elif opcion == "4":
        id_buscar = int(input("Ingrese el ID de la tarea a completar: "))
        encontrado = logica_tareas.marcar_completada(id_buscar)
        
        if encontrado == True:
            print("¡Tarea completada!")
        else:
            print("No se encontro ese ID.")
            
    elif opcion == "5":
        id_buscar = int(input("Ingrese el ID de la tarea a eliminar: "))
        encontrado = logica_tareas.eliminar_tarea(id_buscar)
        
        if encontrado == True:
            print("¡Tarea eliminada!")
        else:
            print("No se encontró ese ID.")
            
    elif opcion == "6":
        print("Saliendo del programa...")
        break 
        
    else:
        print("Opcion incorrecta")