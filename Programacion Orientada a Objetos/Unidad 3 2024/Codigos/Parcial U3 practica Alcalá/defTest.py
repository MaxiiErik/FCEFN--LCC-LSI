from classGestorDeProductos import *
def test():
    Gp=GestorDeProductos()
    Gp.cargarProductos()
    bandera=False
    while bandera==False:
        print("""
                                    Menú De Opciones
                    -->[1] Agregar productos al gestor de productos.
                    -->[2] Dada una posición de la lista: Mostrar por pantalla qué tipo de producto se encuentra almacenado en dicha posición
                    -->[3] Mostrar la cantidad de productos de cada tipo.
                    -->[4] Recorrer  la  colección  y  mostrar  para  todos  los  productos:  Nombre,  país  de  origen  y temperatura de mantenimiento recomendada, e importe de venta..
                    -->[0] SALIR""")
        
        opcion=int(input("Ingresa la opcion: "))
        if opcion==1:
            Gp.cargaManual()
        if opcion==2:
            pos=int(input("Ingrese la posicion de la lista: "))
            Gp.mostrarPos(pos)
        if opcion==3:
            Gp.cantidad()
        if opcion==4:
            Gp.muestra()
        if opcion==0:
            print("Finalizó la ejecución del codigo, saludos!")
            bandera=True
            