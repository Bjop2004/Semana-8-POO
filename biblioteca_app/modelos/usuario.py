class Usuario:
    """
    Representa un usuario general del sistema de biblioteca.

    Esta clase actúa como clase padre para demostrar el concepto
    de herencia en Programación Orientada a Objetos.
    """

    def __init__(self, nombre, correo):
        """
        Inicializa un nuevo usuario.

        Args:
            nombre (str): Nombre del usuario.
            correo (str): Correo electrónico del usuario.
        """
        self.nombre = nombre
        self.__correo = correo

    def obtener_correo(self):
        """
        Devuelve el correo del usuario.

        Returns:
            str: Correo electrónico.
        """
        return self.__correo

    def cambiar_correo(self, nuevo_correo):
        """
        Actualiza el correo del usuario.

        Args:
            nuevo_correo (str): Nuevo correo electrónico.
        """
        if nuevo_correo.strip():
            self.__correo = nuevo_correo
        else:
            print("Error: El correo no puede estar vacío.")

    def mostrar_informacion(self):
        """
        Muestra la información del usuario.
        Este método será sobrescrito por las clases hijas.
        """
        print("\n=== USUARIO ===")
        print(f"Nombre : {self.nombre}")
        print(f"Correo : {self.__correo}")