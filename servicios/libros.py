from modelos.libro import Libro
from utils.archivos import cargar_datos, guardar_datos

RUTA_LIBROS = "data/libros.json"

def registrar_libro():
    libros = cargar_datos(RUTA_LIBROS)

    id = len(libros) + 1
    titulo = input("Título del libro: ")
    autor = input("Autor: ")
    anio = input("Año de publicación: ")

    nuevo_libro = Libro(id, titulo, autor, anio)
    libros.append(nuevo_libro.to_dict())

    guardar_datos(RUTA_LIBROS, libros)
    print(f"✅ Libro '{titulo}' registrado correctamente.")

def listar_libros():
    libros = cargar_datos(RUTA_LIBROS)
    if not libros:
        print("📚 No hay libros registrados.")
        return

    print("\n=== LISTADO DE LIBROS ===")
    for libro in libros:
        estado = "✅ Disponible" if libro["disponible"] else "❌ Prestado"
        print(f"[{libro['id']}] {libro['titulo']} - {libro['autor']} ({libro['anio']}) - {estado}")