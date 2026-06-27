class Biblioteca:
    """
    Gestiona los libros y usuarios del sistema.

    Esta clase pertenece a la capa de servicios y se encarga de
    administrar la información almacenada en la biblioteca.
    """

    def __init__(self):
        """
        Inicializa las listas de libros y usuarios.
        """
        self.libros = []
        self.usuarios = []

    def registrar_libro(self, libro):
        """
        Registra un nuevo libro.

        Args:
            libro (Libro): Objeto de tipo Libro.
        """
        self.libros.append(libro)
        print("\nLibro registrado correctamente.")

    def registrar_estudiante(self, estudiante):
        """
        Registra un estudiante.

        Args:
            estudiante (Estudiante): Objeto de tipo Estudiante.
        """
        self.usuarios.append(estudiante)
        print("\nEstudiante registrado correctamente.")

    def registrar_bibliotecario(self, bibliotecario):
        """
        Registra un bibliotecario.

        Args:
            bibliotecario (Bibliotecario): Objeto de tipo Bibliotecario.
        """
        self.usuarios.append(bibliotecario)
        print("\nBibliotecario registrado correctamente.")

    def mostrar_libros(self):
        """
        Muestra todos los libros registrados.
        """
        print("\n========== LIBROS ==========")

        if not self.libros:
            print("No existen libros registrados.")
            return

        for libro in self.libros:
            libro.mostrar_informacion()

    def mostrar_usuarios(self):
        """
        Muestra todos los usuarios registrados.
        """
        print("\n========= USUARIOS =========")

        if not self.usuarios:
            print("No existen usuarios registrados.")
            return

        print("\nDemostración del polimorfismo:\n")
        for usuario in self.usuarios:
            usuario.mostrar_informacion()