from modelos.usuario import Usuario
from utils.archivos import cargar_datos, guardar_datos

RUTA_USUARIOS = "data/usuarios.json"

def registrar_usuario():
    usuarios = cargar_datos(RUTA_USUARIOS)

    id = len(usuarios) + 1
    nombre = input("Nombre del usuario: ")
    email = input("Email: ")

    nuevo_usuario = Usuario(id, nombre, email)
    usuarios.append(nuevo_usuario.to_dict())

    guardar_datos(RUTA_USUARIOS, usuarios)
    print(f"✅ Usuario '{nombre}' registrado correctamente.")

def listar_usuarios():
    usuarios = cargar_datos(RUTA_USUARIOS)
    if not usuarios:
        print("👤 No hay usuarios registrados.")
        return

    print("\n=== LISTADO DE USUARIOS ===")
    for usuario in usuarios:
        print(f"[{usuario['id']}] {usuario['nombre']} - {usuario['email']}")