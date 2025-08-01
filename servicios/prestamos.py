from modelos.prestamo import Prestamo
from utils.archivos import cargar_datos, guardar_datos
from datetime import datetime

RUTA_PRESTAMOS = "data/prestamos.json"
RUTA_LIBROS = "data/libros.json"
RUTA_USUARIOS = "data/usuarios.json"

def registrar_prestamo():
    prestamos = cargar_datos(RUTA_PRESTAMOS)
    libros = cargar_datos(RUTA_LIBROS)
    usuarios = cargar_datos(RUTA_USUARIOS)

    if not libros:
        print("⚠️ No hay libros registrados.")
        return
    if not usuarios:
        print("⚠️ No hay usuarios registrados.")
        return

    try:
        id_usuario = int(input("ID del usuario: "))
        id_libro = int(input("ID del libro: "))
    except ValueError:
        print("❌ IDs inválidos.")
        return

    usuario = next((u for u in usuarios if u["id"] == id_usuario), None)
    libro = next((l for l in libros if l["id"] == id_libro), None)

    if not usuario:
        print("❌ Usuario no encontrado.")
        return
    if not libro:
        print("❌ Libro no encontrado.")
        return
    if not libro["disponible"]:
        print("📚 Libro no disponible actualmente.")
        return

    # Crear préstamo
    id_prestamo = len(prestamos) + 1
    fecha_prestamo = datetime.now().strftime("%Y-%m-%d")

    nuevo_prestamo = Prestamo(id_prestamo, id_usuario, id_libro, fecha_prestamo)
    prestamos.append(nuevo_prestamo.to_dict())

    # Actualizar disponibilidad del libro
    for l in libros:
        if l["id"] == id_libro:
            l["disponible"] = False
            break

    guardar_datos(RUTA_PRESTAMOS, prestamos)
    guardar_datos(RUTA_LIBROS, libros)

    print(f"✅ Préstamo registrado: libro '{libro['titulo']}' prestado a '{usuario['nombre']}'.")

def registrar_devolucion():
        prestamos = cargar_datos(RUTA_PRESTAMOS)
        libros = cargar_datos(RUTA_LIBROS)

        if not prestamos:
            print("⚠️ No hay préstamos registrados.")
            return

        try:
            id_prestamo = int(input("ID del préstamo a devolver: "))
        except ValueError:
            print("❌ ID inválido.")
            return

        prestamo = next((p for p in prestamos if p["id"] == id_prestamo), None)
        if not prestamo:
            print("❌ Préstamo no encontrado.")
            return
        if prestamo["fecha_devolucion"]:
            print("⚠️ Este préstamo ya fue devuelto.")
            return

        # Registrar fecha de devolución
        fecha_dev = datetime.now().strftime("%Y-%m-%d")
        prestamo["fecha_devolucion"] = fecha_dev

        # Actualizar disponibilidad del libro
        for l in libros:
            if l["id"] == prestamo["id_libro"]:
                l["disponible"] = True
                break

        guardar_datos(RUTA_PRESTAMOS, prestamos)
        guardar_datos(RUTA_LIBROS, libros)

        print(f"✅ Libro devuelto correctamente el {fecha_dev}.")

def mostrar_historial_prestamos():
    prestamos = cargar_datos(RUTA_PRESTAMOS)
    usuarios = cargar_datos(RUTA_USUARIOS)
    libros = cargar_datos(RUTA_LIBROS)

    if not prestamos:
        print("📄 No hay préstamos registrados.")
        return

    print("\n=== HISTORIAL DE PRÉSTAMOS ===")
    for p in prestamos:
        usuario = next((u["nombre"] for u in usuarios if u["id"] == p["id_usuario"]), "Desconocido")
        libro = next((l["titulo"] for l in libros if l["id"] == p["id_libro"]), "Desconocido")

        devuelto = p["fecha_devolucion"] if p["fecha_devolucion"] else "⏳ No devuelto"
        print(f"[{p['id']}] {libro} → {usuario} | Préstamo: {p['fecha_prestamo']} | Devolución: {devuelto}")