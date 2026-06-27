from modelos.usuario import Usuario


class Estudiante(Usuario):
    """
    Representa a un estudiante de la biblioteca.

    Hereda los atributos y métodos de la clase Usuario e incorpora
    información propia del estudiante.
    """

    def __init__(self, nombre, correo, carrera):
        """
        Inicializa un nuevo estudiante.

        Args:
            nombre (str): Nombre del estudiante.
            correo (str): Correo electrónico.
            carrera (str): Carrera del estudiante.
        """
        super().__init__(nombre, correo)
        self.carrera = carrera

    def mostrar_informacion(self):
        """
        Muestra la información del estudiante.

        Sobrescribe el método de la clase Usuario para demostrar
        el concepto de polimorfismo.
        """
        print("\n=== ESTUDIANTE ===")
        print(f"Nombre  : {self.nombre}")
        print(f"Correo  : {self.obtener_correo()}")
        print(f"Carrera : {self.carrera}")