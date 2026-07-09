import json
import os

ARCHIVO_TAREAS = "tareas.json"

def cargar_tareas():
    """Carga las tareas desde el archivo JSON si existe."""
    if os.path.exists(ARCHIVO_TAREAS):
        try:
            with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("⚠️ Archivo de datos corrupto. Iniciando con lista vacía.")
            return []
    return []

def guardar_tareas(tareas):
    """Guarda la lista de tareas en el archivo JSON."""
    with open(ARCHIVO_TAREAS, "w", encoding="utf-8") as f:
        json.dump(tareas, f, indent=4, ensure_ascii=False)

def agregar_tarea(tareas):
    titulo = input("\nIntroduce el nombre de la tarea: ").strip()
    if titulo:
        nueva_tarea = {"id": len(tareas) + 1, "titulo": titulo, "completada": False}
        tareas.append(nueva_tarea)
        guardar_tareas(tareas)
        print(f"✅ Tarea '{titulo}' agregada con éxito.")
    else:
        print("❌ El título no puede estar vacío.")

def listar_tareas(tareas):
    if not tareas:
        print("\n📭 No hay tareas pendientes.")
        return False
    
    print("\n📋 --- LISTA DE TAREAS ---")
    for i, tarea in enumerate(tareas, start=1):
        # Actualizamos el ID interno para mantener correlación si se borran elementos
        tarea['id'] = i 
        estado = "[X]" if tarea["completada"] else "[ ]"
        print(f"{i}. {estado} {tarea['titulo']}")
    guardar_tareas(tareas)
    return True

def marcar_completada(tareas):
    if not listar_tareas(tareas):
        return
    try:
        idx = int(input("\nIntroduce el número de la tarea completada: ")) - 1
        if 0 <= idx < len(tareas):
            tareas[idx]["completada"] = True
            guardar_tareas(tareas)
            print(f"🎉 ¡Tarea '{tareas[idx]['titulo']}' marcada como completada!")
        else:
            print("❌ Número de tarea no válido.")
    except ValueError:
        print("❌ Por favor, introduce un número válido.")

def eliminar_tarea(tareas):
    if not listar_tareas(tareas):
        return
    try:
        idx = int(input("\nIntroduce el número de la tarea a eliminar: ")) - 1
        if 0 <= idx < len(tareas):
            eliminada = tareas.pop(idx)
            guardar_tareas(tareas)
            print(f"🗑️ Tarea '{eliminada['titulo']}' eliminada correctamente.")
        else:
            print("❌ Número de tarea no válido.")
    except ValueError:
        print("❌ Por favor, introduce un número válido.")

def menu():
    tareas = cargar_tareas()
    
    while True:
        print("\n=== GESTOR DE TAREAS ===")
        print("1. Ver tareas")
        print("2. Agregar tarea")
        print("3. Marcar tarea como completada")
        print("4. Eliminar tarea")
        print("5. Salir")
        
        opcion = input("Selecciona una opción (1-5): ").strip()
        
        if opcion == "1":
            listar_tareas(tareas)
        elif opcion == "2":
            agregar_tarea(tareas)
        elif opcion == "3":
            marcar_completada(tareas)
        elif opcion == "4":
            eliminar_tarea(tareas)
        elif opcion == "5":
            print("¡Hasta luego! Tus datos han sido guardados.")
            break
        else:
            print("❌ Opción no válida. Inténtalo de nuevo.")

if __name__ == "__main__":
    menu()