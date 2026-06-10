import sqlite3

class AlumnoDAO:
    def __init__(self):
        self.db_name = "concurso_dgetis.db"

    def insertar(self, matricula, nombre_alumno, plantel, nss, calificacion, idDisciplina):
       """recibe un objeto alumno y lo inserta en la base de datos"""
       with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
       try:
           cursor.execute("INSERT INTO alumnos (matricula, nombreAlumno, plantel, nss, calificacion, idDisciplina) VALUES (?, ?, ?, ?, ?, ?)",
                          (matricula, nombre_alumno, plantel, nss, calificacion, idDisciplina))
           """, (
               alumno.matricula,
               alumno.nombre_alumno,
               alumno.plantel,
               alumno.nss,
               alumno.calificacion,
               alumno.idDisciplina
           ))"""
           conexion.commit()
       except Exception as e:
            raise ValueError("La matricula ya se encuentra registrada en el sistema")
       
       def modificar(self, alumno_objeto):
        """modifica los datos de un alumno existente usando su matricula como referencia"""
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute("""UPDATE alumnos SET nombreAlumno = ?, plantel = ?, nss = ?, calificacion = ?, idDisciplina = ? 
                              WHERE matricula = ?""", (
                alumno_objeto.nombre_alumno,
                alumno_objeto.plantel,
                alumno_objeto.nss,
                alumno_objeto.calificacion,
                alumno_objeto.idDisciplina,
                alumno_objeto.matricula
            ))
            conexion.commit()

    def eliminar(self, matricula):
        """elimina un alumno de la base de datos usando su matricula como referencia"""
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM alumnos WHERE matricula = ?", (matricula,))
            conexion.commit()