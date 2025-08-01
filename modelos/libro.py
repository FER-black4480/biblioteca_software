class Libro:
    def __init__(self, id, titulo, autor, anio, disponible=True):
        self.id = id
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = disponible

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "anio": self.anio,
            "disponible": self.disponible
        }