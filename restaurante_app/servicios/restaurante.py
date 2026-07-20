from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto):
        if any(p.codigo == producto.codigo for p in self.productos):
            raise ValueError("⚠️ Código de producto ya registrado.")
        self.productos.append(producto)

    def listar_productos(self):
        return [p.mostrar_informacion() for p in self.productos]

    def registrar_cliente(self, cliente: Cliente):
        if any(c.identificacion == cliente.identificacion for c in self.clientes):
            raise ValueError("⚠️ Identificación de cliente ya registrada.")
        self.clientes.append(cliente)

    def listar_clientes(self):
        return [c.mostrar_informacion() for c in self.clientes]
