from database import inicializar_db, agregar_auto, consultar_todos

def ejecutar():
    inicializar_db()
    
    print("\n--- REGISTRO DE AUTOS ---")
    marca = input("Escribe la Marca: ")
    modelo = input("Escribe el Modelo: ")
    anio = input("Escribe el Año: ")
    
    # Guardar en la base de datos
    agregar_auto(marca, modelo, int(anio))
    print("\n¡Auto guardado con éxito!")
    
    # Mostrar todos los guardados
    print("\n--- LISTA TOTAL EN SQLITE ---")
    autos = consultar_todos()
    for a in autos:
        print(f"ID: {a[0]} | {a[1]} {a[2]} ({a[3]})")

if __name__ == "__main__":
    ejecutar()
