# 🤖 Robots Asistentes

## 📌 Propósito del juego
Este proyecto experimental simula la interacción entre un operador humano y un robot asistente dentro de un laboratorio de ingeniería.  
El objetivo es crear un prototipo capaz de realizar tareas básicas, evolucionar con el tiempo y responder de manera lógica según su estado interno.  
El reto busca que el estudiante practique conceptos de programación orientada a objetos, manejo de estados y diseño de sistemas interactivos en consola.

---

## 🎮 Instrucciones de uso
1. Al iniciar el programa, el operador debe **asignar un nombre al robot**.  
2. Se mostrará un **menú interactivo** con las siguientes opciones:
   - **1. Realizar tarea** → el robot ejecuta una acción, consume energía y mantenimiento, y gana experiencia.  
   - **2. Recargar energía** → aumenta el nivel de energía hasta un máximo de 100.  
   - **3. Pausar** → el robot descansa, recupera energía y mantenimiento, y cambia su estado a "en pausa".  
   - **4. Reactivar** → devuelve al robot al estado "activo".  
   - **5. Mostrar estado** → imprime en pantalla los valores actuales del robot (energía, mantenimiento, experiencia, estado).  
   - **6. Salir** → finaliza la simulación.  
3. El operador puede repetir acciones tantas veces como desee hasta decidir salir.  
4. El robot **analiza su estado antes de ejecutar cada acción**:
   - No puede realizar tareas si está agotado o en pausa.  
   - No puede trabajar si su energía o mantenimiento son demasiado bajos.  
   - Evoluciona al acumular experiencia, mejorando su desempeño.  

---

## 🛠️ Estructura del programa

### Clases principales
- **`Robot`**
  - **Atributos:**
    - `nombre` → identidad única del robot.  
    - `energia` → nivel de energía (0–100).  
    - `mantenimiento` → nivel de desgaste/soporte (0–100).  
    - `experiencia` → puntos acumulados que permiten evolución.  
    - `estado` → indica si está activo, en pausa o agotado.  
  - **Métodos:**
    - `realizarTarea()` → ejecuta una tarea, consume recursos y aumenta experiencia.  
    - `recargar()` → recupera energía.  
    - `pausar()` → descansa y recupera mantenimiento.  
    - `reactivar()` → vuelve al estado activo.  
    - `mostrarEstado()` → imprime los atributos actuales.  

- **`ProgramaMain`**
  - Contiene el menú en consola.  
  - Permite al operador interactuar con el robot.  
  - Controla el flujo de ejecución hasta que el usuario decida salir.  

