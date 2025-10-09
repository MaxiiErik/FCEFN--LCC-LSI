from claseGestorVisualizaciones import GestorVisualizaciones
from claseGestorMiembros import GestorMiembros

def test():
    gm=GestorMiembros()
    gv=GestorVisualizaciones()
    gm.cargar()
    gv.cargar()
    bandera=False
    while bandera==False:
        print("-----------------Menú de opciones-----------------------")
        print("Opción 1: Buscar miembro por correo electronico")
        print("Opción 2: Datos visualizaciones simultanas")
        print("Opción 3: SALIR")
        opcion=int(input("Ingrese la opción: "))
        if opcion==1:
            gm.buscarcorreo(gv)
        if opcion==2:
            gv.visualSimul(gm)
        if opcion==3:
            print("Finalizacion de codigo")
            bandera=True