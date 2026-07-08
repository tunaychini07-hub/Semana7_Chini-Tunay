from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def menu():
    sistema = Restaurante()
    
    while True:
        print("\n================================")
        print("    SISTEMA DE RESTAURANTE")
        print("================================")
        print("1. Registrar producto")
        print("2. Listar productos")
        print("3. Buscar producto")
        print("4. Registrar cliente")
        print("5. Listar clientes")
        print("6. Buscar cliente")
        print("7. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            nombre = input("Nombre: ")
            cat = input("Categoría: ")
            precio = float(input("Precio: "))
            sistema.registrar_producto(Producto(nombre, cat, precio))
        elif opcion == '2':
            for p in sistema.listar_productos():
                print(p.mostrar_informacion())
        elif opcion == '4':
            nombre = input("Nombre: ")
            correo = input("Correo: ")
            id_c = input("ID: ")
            sistema.registrar_cliente(Cliente(nombre, correo, id_c))
        elif opcion == '7':
            break

if __name__ == "__main__":
    menu()