from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def menu():
    restaurante = Restaurante("La Casa del Oso")

    while True:
        print("\n========================================")
        print("        SISTEMA DE RESTAURANTE")
        print("========================================")
        print("1. Registrar producto")
        print("2. Listar productos")
        print("3. Buscar producto")
        print("----------------------------------------")
        print("4. Registrar cliente")
        print("5. Listar clientes")
        print("6. Buscar cliente")
        print("----------------------------------------")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ")
            categoria = input("Categoría: ")
            precio = float(input("Precio: "))
            producto = Producto(nombre, categoria, precio)
            restaurante.registrar_producto(producto)
            print("✅ Producto registrado.")

        elif opcion == "2":
            print("\n--- Lista de productos ---")
            for p in restaurante.listar_productos():
                print(p)

        elif opcion == "3":
            nombre = input("Ingrese el nombre del producto: ")
            encontrados = restaurante.buscar_producto(nombre)
            if encontrados:
                for p in encontrados:
                    print(p.mostrar_informacion())
            else:
                print("❌ Producto no encontrado.")

        elif opcion == "4":
            id_cliente = int(input("ID del cliente: "))
            nombre = input("Nombre: ")
            correo = input("Correo: ")
            cliente = Cliente(id_cliente, nombre, correo)
            restaurante.registrar_cliente(cliente)
            print("✅ Cliente registrado.")

        elif opcion == "5":
            print("\n--- Lista de clientes ---")
            for c in restaurante.listar_clientes():
                print(c)

        elif opcion == "6":
            id_cliente = int(input("Ingrese el ID del cliente: "))
            cliente = restaurante.buscar_cliente(id_cliente)
            if cliente:
                print(cliente.mostrar_informacion())
            else:
                print("❌ Cliente no encontrado.")

        elif opcion == "7":
            print("👋 Saliendo del sistema...")
            break

        else:
            print("⚠️ Opción inválida, intente de nuevo.")

if __name__ == "__main__":
    menu()
