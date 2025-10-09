from claseGestorEdificio import GestorDeEdificios

def test():
    Ge=GestorDeEdificios()
    Ge.cargarEdificios()
    bandera=False
    while bandera==False:
        print("""
                                    Menú De Opciones
                    -->[1] Ingresa nombre de edificio para conocer propietarios de sus departamentos
                    -->[2] Conocer superficie total cubierta de un edificio
                    -->[3] Conocer superficie total de departamento/s de un propietario
                    -->[4] Ingresa numero de piso para conocer deptos con mas de un baño y 3 dormitorios
                    -->[0] SALIR""")
        opcion=int(input("Ingresa la opcion: "))
        if opcion==1:
            try:
                nombreOp1=input("Ingresa el nombre del edificio: ")
                Ge.mostrarPropietarios(nombreOp1)
            except AssertionError:
                print("Error. No existe un edificio con ese nombre")

        elif opcion==2:
            try:
                idOp2=int(input("Ingresa la ID del edificio: "))
                Ge.mostrarSuperficieTotalEdificio(idOp2)
            except ValueError:
                print("Error. Se esperaba un numero entero")
            except AssertionError:
                print("Error. No existe un edificio con esa ID")

        elif opcion==3:
            try:
                nombreOp3=input("Ingresa el nombre del propietario: ")
                Ge.mostrarSuperficieTotalDepartamento(nombreOp3)
            except AssertionError:
                print("Error. No existe un propietario con ese nombre")

        elif opcion==4:
            try:
                pisoOp4=int(input("Ingresa el numero de piso: "))
                Ge.mostrarDepartamentosConCondiciones(pisoOp4)
            except ValueError:
                print("Error. Se esperaba un numero entero")
            except AssertionError:
                print("Error. No existe ese numero de piso para ningun departamento")
        elif opcion==0:
                print("Hasta luego.")
                bandera=True
        else:
            print("Opcion Invalida!")
