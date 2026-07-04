# Clase padre Producto
class Producto:
    def __init__(self, nombre: str, precio: float, disponible: bool = True):
        self.nombre = nombre
        self.__precio = precio   # atributo encapsulado
        self.disponible = disponible

    # Métodos de acceso y modificación (encapsulación)
    def obtener_precio(self):
        return self.__precio

    def cambiar_precio(self, nuevo_precio: float):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("Error: el precio debe ser mayor a 0.")

    # Método genérico que será sobrescrito
    def mostrar_informacion(self):
        return f"Producto: {self.nombre}, Precio: ${self.__precio}, Disponible: {self.disponible}"
