from .producto import Producto

# Clase hija Bebida
class Bebida(Producto):
    def __init__(self, nombre: str, precio: float, volumen_ml: int, disponible: bool = True):
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml

    # Polimorfismo: sobrescribe mostrar_informacion
    def mostrar_informacion(self):
        return f"Bebida: {self.nombre}, Precio: ${self.obtener_precio()}, Volumen: {self.volumen_ml}ml, Disponible: {self.disponible}"
