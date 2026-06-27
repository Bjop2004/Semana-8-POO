from modelos.libro import Libro
from modelos.estudiante import Estudiante
from modelos.bibliotecario import Bibliotecario
from servicios.biblioteca import Biblioteca


def mostrar_menu():
    """
    Muestra el menú principal del sistema.
    """

    print("\n========================================")
    print("      SISTEMA DE GESTIÓN DE BIBLIOTECA")
    print("========================================")
    print("1. Registrar libro")
    print("2. Registrar estudiante")
    print("3. Registrar bibliotecario")
    print("4. Mostrar libros")
    print("5. Mostrar usuarios")
    print("6. Salir")
    print("========================================")


def registrar_libro(biblioteca):
    """
    Solicita los datos de un libro y lo registra.
    """

    print("\n=== REGISTRAR LIBRO ===")

    titulo = input("Título: ")
    autor = input("Autor: ")

    try:
        paginas = int(input("Número de páginas: "))

        libro = Libro(
            titulo,
            autor,
            paginas
        )

        biblioteca.registrar_libro(libro)

    except ValueError:
        print("\nError: Las páginas deben ser un número entero.")


def registrar_estudiante(biblioteca):
    """
    Solicita los datos de un estudiante y lo registra.
    """

    print("\n=== REGISTRAR ESTUDIANTE ===")

    nombre = input("Nombre: ")
    correo = input("Correo: ")
    carrera = input("Carrera: ")

    estudiante = Estudiante(
        nombre,
        correo,
        carrera
    )

    biblioteca.registrar_estudiante(estudiante)


def registrar_bibliotecario(biblioteca):
    """
    Solicita los datos de un bibliotecario y lo registra.
    """

    print("\n=== REGISTRAR BIBLIOTECARIO ===")

    nombre = input("Nombre: ")
    correo = input("Correo: ")
    cargo = input("Cargo: ")

    bibliotecario = Bibliotecario(
        nombre,
        correo,
        cargo
    )

    biblioteca.registrar_bibliotecario(bibliotecario)


def main():
    """
    Punto de entrada del sistema.
    """

    biblioteca = Biblioteca()

    while True:

        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            registrar_libro(biblioteca)

        elif opcion == "2":

            registrar_estudiante(biblioteca)

        elif opcion == "3":

            registrar_bibliotecario(biblioteca)

        elif opcion == "4":

            biblioteca.mostrar_libros()

        elif opcion == "5":

            biblioteca.mostrar_usuarios()

        elif opcion == "6":

            print("\nGracias por utilizar el sistema.")
            break

        else:

            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()