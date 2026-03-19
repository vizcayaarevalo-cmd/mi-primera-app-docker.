import sqlite3
def conectar():
    return sqlite3.connect('concesionaria.db')
def inicializar_db():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute('CREATE TABLE IF NOT EXISTS autos (id INTEGER PRIMARY KEY AUTOINCREMENT, marca TEXT, modelo TEXT, anio INTEGER)')
def agregar_auto(marca, modelo, anio):
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO autos (marca, modelo, anio) VALUES (?, ?, ?)', (marca, modelo, anio))
def consultar_todos():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM autos')
        return cursor.fetchall()
