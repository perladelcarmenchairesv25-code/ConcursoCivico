import sqlite3

class DisciplinasDAO:
    def __init__(self, db_name='concurso.db'):
        self.db_name = "concurso_dgetis.db"

    def insertar(self, nombre_disciplina):
       with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute("INSERT INTO disciplinas (nombre) VALUES (?)", (nombre_disciplina,))
            conexion.commit()

    def eliminar(self, id_disciplina):
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM disciplinas WHERE idDisciplina = ?", (id_disciplina,))
            conexion.commit()

    def modificar(self, id_disciplina, nuevo_nombre):
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            #usamos el ID para saber exactamente cual fila actualizar
            cursor.execute("UPDATE disciplinas SET nombre = ? WHERE idDisciplina = ?", (nuevo_nombre, id_disciplina))
            conexion.commit()

    def listar_todas(self):
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute("SELECT idDisciplina, nombre FROM disciplinas")
            return cursor.fetchall()