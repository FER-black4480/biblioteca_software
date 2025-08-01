from datetime import datetime

class Prestamo:
    def __init__(self, id, id_usuario, id_libro, fecha_prestamo, fecha_devolucion=None):
        self.id = id
        self.id_usuario = id_usuario
        self.id_libro = id_libro
        self.fecha_prestamo = fecha_prestamo
        self.fecha_devolucion = fecha_devolucion

    def to_dict(self):
        return {
            "id": self.id,
            "id_usuario": self.id_usuario,
            "id_libro": self.id_libro,
            "fecha_prestamo": self.fecha_prestamo,
            "fecha_devolucion": self.fecha_devolucion
        }