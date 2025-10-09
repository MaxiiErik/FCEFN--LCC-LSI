from claseGestorCliente import GestorClientes
from claseGestorMovimiento import GestorMovimientos
             
if __name__=='__main__':
    bandera=True
    a=GestorClientes()
    b=GestorMovimientos()
    a.cargarArchivo()
    b.cargarArchivo()
    
    while bandera==True:
        print("----MENÚ DE OPCIONES----")
        print("Opción 1: \"Busca movimientos y saldo\"")
        print("Opción 2: \"Mostrar\"") #opcion extra para validar la correcta carga
        print("Opción 3: \"Movimientos mes de abril\"")
        print("Opción 4: \"Ordenar gestor moviento\"")
        print("Opción 5: \"Salir\"")
        opcion=int(input("Ingrese la opción correspondiente: "))
        if opcion==1:
            print("Seleccionó opción 1")
            a.Actualizarsaldo(b)
        if opcion==2:
            print("Seleccionó la opción 2")
            a.mostrar()
            print("")
            print("==========================================================================")
            print("")
            b.mostrar()
        if opcion==3:
            print("Seleccionó la opción 3")
            a.mostrardatossinmov(b)
        if opcion==4:
            print("Seleccionó la opción 4")
            b.ordenar()
        if opcion==5:
            print("Seleccionó la opción 5")
            print("Nos vemos muchacho :)")
            bandera=False
        
    