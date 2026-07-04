from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def main():
    # Crear restaurante
    mi_restaurante = Restaurante("La casa del Oso")

    # Crear productos
    platillo1 = Platillo("Encebollado", 3.50, 450)
    platillo2 = Platillo("Seco de Pollo", 4.00, 600)
    bebida1 = Bebida("Jugo de Naranja", 1.50, 300)
    bebida2 = Bebida("Cola", 1.00, 500)

    # Agregar productos al restaurante
    mi_restaurante.agregar_producto(platillo1)
    mi_restaurante.agregar_producto(platillo2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_producto(bebida2)

    # Mostrar menú
    mi_restaurante.mostrar_menu()

if __name__ == "__main__":
    main()
