from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def menu():
    restaurante = Restaurante()

    while True:
        print("\n========================================")
        print("        SISTEMA DE RESTAURANTE")
        print("========================================")
        print("1. Registrar producto")
        print("2. Registrar bebida")
        print("3. Registrar cliente")
        print("----------------------------------------")
        print("4. Listar productos")
        print("5. Listar clientes")
        print("----------------------------------------")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                codigo = input("Código: ")
                nombre = input("Nombre: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: "))
                producto = Producto(codigo, nombre, categoria, precio)
                restaurante.registrar_producto(producto)
                print("✅ Producto registrado.")

            elif opcion == "2":
                codigo = input("Código: ")
                nombre = input("Nombre: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: "))
                tamaño = input("Tamaño (ej. 500ml): ")
                bebida = Bebida(codigo, nombre, categoria, precio, tamaño)
                restaurante.registrar_producto(bebida)
                print("✅ Bebida registrada.")

            elif opcion == "3":
                identificacion = input("Identificación: ")
                nombre = input("Nombre: ")
                correo = input("Correo: ")
                cliente = Cliente(identificacion, nombre, correo)
                restaurante.registrar_cliente(cliente)
                print("✅ Cliente registrado.")

            elif opcion == "4":
                print("\n--- Lista de productos ---")
                for p in restaurante.listar_productos():
                    print(p)

            elif opcion == "5":
                print("\n--- Lista de clientes ---")
                for c in restaurante.listar_clientes():
                    print(c)

            elif opcion == "6":
                print("👋 Saliendo del sistema...")
                break

            else:
                print("⚠️ Opción inválida, intente de nuevo.")

        except ValueError as e:
            print(e)

if __name__ == "__main__":
    menu()
