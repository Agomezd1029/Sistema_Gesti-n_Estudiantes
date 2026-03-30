
## 🐍 Código: `gestion_estudiantes.py`
import csv
import json

# -------------------------------
# Funciones auxiliares
# -------------------------------

def cargar_estudiantes_csv():
    estudiantes = []
    try:
        with open("estudiantes.csv", mode="r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                estudiantes.append(fila)
    except FileNotFoundError:
        pass  # Si no existe el archivo, se devuelve lista vacía
    return estudiantes

def guardar_estudiantes_csv(estudiantes):
    with open("estudiantes.csv", mode="w", newline="", encoding="utf-8") as archivo:
        campos = ["id", "nombre", "edad", "carrera"]
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(estudiantes)

def guardar_estudiantes_json(estudiantes):
    with open("estudiantes.json", mode="w", encoding="utf-8") as archivo:
        json.dump(estudiantes, archivo, indent=4, ensure_ascii=False)

# -------------------------------
# Funciones CRUD
# -------------------------------

def registrar_estudiante(estudiantes):
    id_est = input("Ingrese ID del estudiante: ")
    nombre = input("Ingrese nombre: ")
    edad = input("Ingrese edad: ")
    carrera = input("Ingrese carrera: ")

    estudiante = {"id": id_est, "nombre": nombre, "edad": edad, "carrera": carrera}
    estudiantes.append(estudiante)
    print("✅ Estudiante registrado con éxito.")

def consultar_estudiante(estudiantes):
    id_est = input("Ingrese ID a consultar: ")
    for est in estudiantes:
        if est["id"] == id_est:
            print(f"📌 Estudiante encontrado: {est}")
            return
    print("⚠️ Estudiante no encontrado.")

def modificar_estudiante(estudiantes):
    id_est = input("Ingrese ID a modificar: ")
    for est in estudiantes:
        if est["id"] == id_est:
            est["nombre"] = input("Nuevo nombre: ")
            est["edad"] = input("Nueva edad: ")
            est["carrera"] = input("Nueva carrera: ")
            print("✅ Estudiante modificado con éxito.")
            return
    print("⚠️ Estudiante no encontrado.")

def eliminar_estudiante(estudiantes):
    id_est = input("Ingrese ID a eliminar: ")
    for est in estudiantes:
        if est["id"] == id_est:
            estudiantes.remove(est)
            print("🗑️ Estudiante eliminado con éxito.")
            return
    print("⚠️ Estudiante no encontrado.")

# -------------------------------
# Menú principal
# -------------------------------

def menu():
    estudiantes = cargar_estudiantes_csv()

    while True:
        print("\n--- Sistema de Gestión de Estudiantes ---")
        print("1. Registrar estudiante")
        print("2. Consultar estudiante")
        print("3. Modificar estudiante")
        print("4. Eliminar estudiante")
        print("5. Guardar y salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_estudiante(estudiantes)
        elif opcion == "2":
            consultar_estudiante(estudiantes)
        elif opcion == "3":
            modificar_estudiante(estudiantes)
        elif opcion == "4":
            eliminar_estudiante(estudiantes)
        elif opcion == "5":
            guardar_estudiantes_csv(estudiantes)
            guardar_estudiantes_json(estudiantes)
            print("💾 Datos guardados en CSV y JSON. ¡Hasta luego!")
            break
        else:
            print("⚠️ Opción inválida, intente de nuevo.")

if __name__ == "__main__":
    menu()
