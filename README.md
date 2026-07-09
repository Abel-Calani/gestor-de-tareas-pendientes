#  Gestor de Tareas Pendientes (To-Do List)

Un gestor de tareas interactivo ejecutado desde la terminal desarrollado en Python. Este proyecto introduce persistencia de datos local, permitiendo que las tareas se mantengan guardadas incluso después de cerrar la aplicación.

---

##  Características

- **Persistencia con JSON:** Guarda de forma automática los estados de tus tareas en un archivo local (`tareas.json`).
- **Operaciones CRUD Básicas:**
  - **Create:** Agregar nuevas tareas.
  - **Read:** Visualizar el listado con sus respectivos estados.
  - **Update:** Marcar tareas como completadas `[X]`.
  - **Delete:** Eliminar tareas del registro.
- **Robustez:** Control de entradas inválidas por parte del usuario y gestión de errores al leer archivos corruptos.

---

##  Tecnologías Utilizadas

- **Lenguaje:** Python 3.x
- **Formatos de Datos:** JSON (JavaScript Object Notation) para almacenamiento local.

---

##  Instalación y Ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/Abel-Calani/todo-list-python.git](https://github.com/Abel-Calani/todo-list-python.git)
2. **Ingresar al directorio
    ```bash
    cd todo-list-python
4. **Ejecutar la aplicación
    ```bash
    python gestor_tareas.py

## Ejemplo de interfaz
1. Ver tareas
2. Agregar tarea
3. Marcar tarea como completada
4. Eliminar tarea
5. Salir
Selecciona una opción (1-5): 1

📋 --- LISTA DE TAREAS ---
1. [ ] Estudiar programación estructurada
2. [X] Configurar el entorno de Python
