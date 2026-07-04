from .producto import Producto

# Clase hija Platillo
class Platillo(Producto):
    def __init__(self, nombre: str, precio: float, calorias: int, disponible: bool = True):
        super().__init__(nombre, precio, disponible)
        self.calorias = calorias

    # Polimorfismo: sobrescribe mostrar_informacion
    def mostrar_informacion(self):
        return f"Platillo: {self.nombre}, Precio: ${self.obtener_precio()}, Calorías: {self.calorias}, Disponible: {self.disponible}"
