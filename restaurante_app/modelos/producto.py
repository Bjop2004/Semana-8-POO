# Clase padre Producto
class Producto:
    def __init__(self, nombre: str, categoria: str, precio: float, disponible: bool = True):
        self._nombre = nombre
        self._categoria = categoria
        self._precio = precio
        self._disponible = disponible

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if valor.strip() == "":
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre = valor

    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, valor):
        if valor.strip() == "":
            raise ValueError("La categoría no puede estar vacía.")
        self._categoria = valor

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self._precio = valor

    def mostrar_informacion(self):
        return f"Producto: {self.nombre} ({self.categoria}) - ${self.precio} | Disponible: {self._disponible}"
