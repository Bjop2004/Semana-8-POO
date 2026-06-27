from modelos.usuario import Usuario


class Bibliotecario(Usuario):
    """
    Representa a un bibliotecario del sistema.

    Hereda los atributos y métodos de la clase Usuario e incorpora
    información propia del bibliotecario.
    """

    def __init__(self, nombre, correo, cargo):
        """
        Inicializa un nuevo bibliotecario.

        Args:
            nombre (str): Nombre del bibliotecario.
            correo (str): Correo electrónico.
            cargo (str): Cargo que desempeña en la biblioteca.
        """
        super().__init__(nombre, correo)
        self.cargo = cargo

    def mostrar_informacion(self):
        """
        Muestra la información del bibliotecario.

        Sobrescribe el método de la clase Usuario para demostrar
        el concepto de polimorfismo.
        """
        print("\n=== BIBLIOTECARIO ===")
        print(f"Nombre : {self.nombre}")
        print(f"Correo : {self.obtener_correo()}")
        print(f"Cargo  : {self.cargo}")