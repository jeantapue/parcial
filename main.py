class Robot:
    def __init__(self, nombre):
        self.nombre = nombre
        self.energia = 100
        self.estado = "activo"
        self.tareas_realizadas = 0

    def realizar_tarea(self):
        if self.energia >= 20 and self.estado == "activo":
            self.energia -= 20
            self.tareas_realizadas += 1
            print(f"{self.nombre} realizó una tarea. Energía restante: {self.energia}")
        else:
            print(f"{self.nombre} no puede realizar tareas. Necesita recuperar energía o salir de pausa.")

    def recuperar_energia(self):
        if self.energia < 100:
            self.energia += 30
            if self.energia > 100:
                self.energia = 100
            print(f"{self.nombre} recuperó energía. Nivel actual: {self.energia}")
        else:
            print(f"{self.nombre} ya está con energía máxima.")

    def pausar(self):
        self.estado = "en pausa"
        print(f"{self.nombre} está en pausa. Recuperando lentamente energía...")
        self.energia = min(100, self.energia + 10)

    def reactivar(self):
        self.estado = "activo"
        print(f"{self.nombre} ha vuelto a estar activo.")

    def mostrar_estado(self):
        print(f"Robot: {self.nombre}")
        print(f"Energía: {self.energia}")
        print(f"Estado: {self.estado}")
        print(f"Tareas realizadas: {self.tareas_realizadas}")


# Programa principal
def main():
    nombre = input("Asigna un nombre al robot: ")
    robot = Robot(nombre)

    while True:
        print("\n--- Menú ---")
        print("1. Realizar tarea")
        print("2. Recuperar energía")
        print("3. Pausar")
        print("4. Reactivar")
        print("5. Mostrar estado")
        print("6. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            robot.realizar_tarea()
        elif opcion == "2":
            robot.recuperar_energia()
        elif opcion == "3":
            robot.pausar()
        elif opcion == "4":
            robot.reactivar()
        elif opcion == "5":
            robot.mostrar_estado()
        elif opcion == "6":
            print("Finalizando interacción con el robot.")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
