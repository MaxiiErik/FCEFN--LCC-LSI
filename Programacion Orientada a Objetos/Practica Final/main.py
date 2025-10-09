from claseColeccion import Coleccion
from claseClienteLocal import ClienteLocal
from claseClienteNacional import ClienteNacional
from defTest import Test

if __name__ == '__main__':
    lista = Coleccion()
    bandera=False
    while bandera==False:
        print("1. Agregar cliente")
        print("2. Agregar cliente manualmente")
        print("3. Mostrar clientes nacionales")
        print("4. Tipo de cliente en posición")
        print("5. Salir")
        opcion = input("Ingrese una opción: ")
        if opcion == "1":
            Test(lista)
            print("Carga de clientes completada\n")

        elif opcion== "2":
            nombre = input("Ingrese nombre: ")
            apellido = input("Ingrese apellido: ")
            email = input("Ingrese email: ")
            contraseña = input("Ingrese contraseña: ")
            direccionP = input("Ingrese dirección postal: ")
            telefono = int(input("Ingrese teléfono: "))
            tipo_cliente = input("Ingrese tipo de cliente (Nacional/Local): ").lower()
            if tipo_cliente== "nacional":
                provincia = input("Ingrese provincia: ")
                localidad = input("Ingrese localidad: ")
                codPostal = int(input("Ingrese código postal: "))
                cliente = ClienteNacional(nombre, apellido, email, contraseña, direccionP, telefono, provincia, localidad, codPostal)
            elif tipo_cliente== "local":
                cliente = ClienteLocal(nombre, apellido, email, contraseña, direccionP, telefono)
            else:
                print("No es un tipo de cliente admitido")
            lista.agregarCliente(cliente)
            print("Cliente cargado con exito")

        elif opcion == "3":
            lista.mostrarClientesNacionales()
            print()

        elif opcion == "4":
            posicion = int(input("Ingrese posición: "))
            print(lista.ClientexPos(posicion))
            print()

        elif opcion == "5":
            print("Programa Finalizado")
            bandera=True

        else:
            print("Opción inválida")
    


    

    