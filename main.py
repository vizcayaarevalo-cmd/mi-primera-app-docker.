import sqlite3

# 1. Función para mostrar la lista
def mostrar_todos():
    conexion = sqlite3.connect('concesionaria.db')
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM autos")
    autos = cursor.fetchall()
    print("\n--- LISTA TOTAL EN SQLITE ---")
    for a in autos:
        print(f"ID: {a[0]} | {a[1]} {a[2]} ({a[3]})")
    conexion.close()

# 2. Función para registrar uno nuevo
def registrar_auto():
    marca = input("Escribe la Marca: ")
    modelo = input("Escribe el Modelo: ")
    anio = input("Escribe el Año: ")
    conexion = sqlite3.connect('concesionaria.db')
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO autos (marca, modelo, anio) VALUES (?, ?, ?)", (marca, modelo, anio))
    conexion.commit()
    print("\n¡Auto guardado con éxito!")
    conexion.close()

# 3. Función para eliminar
def eliminar_auto():
    id_auto = input("\nIntroduce el ID del auto a eliminar: ")
    conexion = sqlite3.connect('concesionaria.db')
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM autos WHERE id = ?", (id_auto,))
    conexion.commit()
    print(f"¡Registro {id_auto} eliminado!")
    conexion.close()

# 4. EL MENÚ (Esto es lo que te faltaba para que no se trabe)
def menu():
    while True:
        print("\n--- SISTEMA DE GESTIÓN DE AUTOS ---")
        print("1. Registrar nuevo auto")
        print("2. Ver inventario completo")
        print("3. Eliminar un auto (por ID)")
        print("4. Salir")
        
        opcion = input("\nSelecciona una opción: ")

        if opcion == "1":
            registrar_auto()
        elif opcion == "2":
            mostrar_todos()
        elif opcion == "3":
            eliminar_auto()
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()
