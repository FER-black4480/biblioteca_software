from servicios.libros import registrar_libro
from servicios.usuarios import registrar_usuario
from servicios.prestamos import registrar_prestamo
from servicios.prestamos import registrar_devolucion
from servicios.libros import listar_libros
from servicios.usuarios import listar_usuarios
from servicios.prestamos import mostrar_historial_prestamos



def mostrar_menu():
    while True:
        print("\n=== SISTEMA DE BIBLIOTECA ===")
        print("1. Registrar libro")
        print("2. Registrar usuario")
        print("3. Registrar préstamo")
        print("4. Registrar devolución")
        print("5. Listar libros")
        print("6. Listar usuarios")
        print("7. Historial de préstamos")
        print("8. Salir")

        opcion = input("Seleccione una opción (1-8): ")

        if opcion == "1":
            registrar_libro()
        elif opcion == "2":
            registrar_usuario()
        elif opcion == "3":
            registrar_prestamo()
        elif opcion == "4":
            registrar_devolucion()
        elif opcion == "5":
            listar_libros()
        elif opcion == "6":
            listar_usuarios()
        elif opcion == "7":
            mostrar_historial_prestamos()
        elif opcion == "8":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")