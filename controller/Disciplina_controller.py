# controllers/disciplina_controller.py
from model.Disciplinas_dao import DisciplinasDAO   

class DisciplinaController:
    def __init__(self, vista):
        #guardamos una referncia a la vista para poder enviarle respuestas (mensaje de exito o error)
        self.vista = vista
        #creamos una instancia de nuestro  DAO para comunicarnos con la base de datos
        self.dao = DisciplinasDAO()

    def registrar_disciplina(self, nombre):
        """logica de negocio y control para dar de alta una disciplina"""
        #validacion simple de logica de negocios: !que el nombre no este vacio o lleno de espacios!
        if not nombre or  nombre.strip():
            self.vista.mostrar_mensaje("error: El nombre de la disciplina no puede estar vacio o lleno de espacios")
            return
        try:
            #si todo esta bien llamamos al modelo para insertar
            self.dao.insertar(nombre.strip())
            self.vista.mostrar_mensaje("Disciplina registrada exitosamente")
            self.vista.limpiar_campos() #limpiamos los campos de la vista despues de registrar
        except Exception as e:
            self.vista.mostrar_mensaje(f"Error al registrar disciplina: {e}")


#funcion para registrar una discisplina, recibe el id de la disciplina a modificar y el nuevo nombre que el usuario ingreso
    def modificar_disciplina(self, id_disciplina, nuevo_nombre):
        """logica para actualizar el nombre de una disciplina"""
        if not nuevo_nombre or nuevo_nombre.strip():
            self.vista.mostrar_mensaje("error: El nuevo nombre de la disciplina no puede estar vacio o lleno de espacios")
            return
        try:
            self.dao.modificar(id_disciplina, nuevo_nombre.strip())
            self.vista.mostrar_mensaje("Disciplina modificada exitosamente")
            self.vista.limpiar_campos() #limpiamos los campos de la vista despues de modificar
        except Exception as e:
            self.vista.mostrar_mensaje(f"Error al modificar disciplina: {e}")

#funcion para eliminar una disciplina, recibe el id de la disciplina a eliminar
    def eliminar_disciplina(self, id_disciplina):
        """logica para eliminar una disciplina por su id"""
        try:
            self.dao.eliminar(id_disciplina)
            self.vista.mostrar_mensaje("Disciplina eliminada exitosamente")
            self.vista.actualizar_lista_de_disciplinas() 
        except Exception as e:
            self.vista.mostrar_mensaje(f"Error al eliminar disciplina: {e}")
       