from clasegestorCuentas import GestorCuentas
from clasegestorTransacciones import GestorTransacciones

def Test():
    gestorCuenta=GestorCuentas()
    gestorTransacciones=GestorTransacciones()
    gestorCuenta.cargarArc()
    gestorTransacciones.cargarArc()
    bandera=False
    while bandera==False:
        print("-----------------Menú de opciones-----------------------")
        print("Opción 1: Mostrar datos del cliente")
        print("Opción 2: Cargar nuevo porcentaje anual")
        print("Opción 3: Actualizar saldo")
        print("Opción 4: Leer numero de CVU")
        print("Opcion 5: Almacenar datos actualizados en .csv")
        print("Opción 6: Mostrar")
        print("Opción 7: SALIR")
        opcion=int(input("Ingrese la opción: "))
        if opcion==1:
            gestorCuenta.mostrardatos(gestorTransacciones)
        if opcion==2:
            gestorCuenta.actualizarporcentaje()
        if opcion==3:
            gestorCuenta.actualizarsaldo()
        if opcion==4:
            gestorCuenta.mostrardatos2(gestorTransacciones)
        if opcion==5:
            gestorCuenta.crearcsv()
        if opcion==6:
            print("")
            gestorCuenta.mostrar()
            print("")
            print("========================================")
            print("")
            gestorTransacciones.mostrar()
            print("")
        if opcion==7:
            print("Bai")
            bandera=True
    
