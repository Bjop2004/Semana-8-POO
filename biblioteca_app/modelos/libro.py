class Libro:
    """
    Representa un libro dentro del sistema de biblioteca.

    Esta clase demuestra el uso de atributos, constructor,
    encapsulación mediante getter y setter, y métodos.
    """

    def __init__(self, titulo, autor, paginas):
        """
        Inicializa un nuevo libro.

        Args:
            titulo (str): Título del libro.
            autor (str): Autor del libro.
            paginas (int): Número de páginas.
        """
        self.titulo = titulo
        self.autor = autor
        self.__paginas = paginas

    def obtener_paginas(self):
        """
        Devuelve el número de páginas del libro.

        Returns:
            int: Número de páginas.
        """
        return self.__paginas

    def cambiar_paginas(self, paginas):
        """
        Actualiza el número de páginas del libro.

        Args:
            paginas (int): Nuevo número de páginas.
        """
        if paginas > 0:
            self.__paginas = paginas
        else:
            print("Error: El número de páginas debe ser mayor que cero.")

    def mostrar_informacion(self):
        """
        Muestra la información del libro.
        """
        print("\n=== LIBRO ===")
        print(f"Título  : {self.titulo}")
        print(f"Autor   : {self.autor}")
        print(f"Páginas : {self.__paginas}")