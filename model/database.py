import sqlite3

def crear_tablas():
    conexion = sqlite3.connect('concurso.db')
    cursor = conexion.cursor()

    #tabla de diciplinas (El ID se genera solo)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS disciplinas (
    idDicsciplina INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL
    """)

#Tabla de alumnos
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alumnos (
        idAlumno INTEGER PRIMARY KEY AUTOINCREMENT,
        MATRICULA TEXT NOT NULL,
        nombre TEXT NOT NULL,
        nss TEXT NOT NULL,
        plantel TEXT NOT NULL,
        calificacion REAL NOT NULL,
        id_disciplina INTEGER 
        FOREIGN KEY (id_disciplina) REFERENCES disciplinas(idDicsciplina)
    )""")

    conexion.commit()
    conexion.close()      