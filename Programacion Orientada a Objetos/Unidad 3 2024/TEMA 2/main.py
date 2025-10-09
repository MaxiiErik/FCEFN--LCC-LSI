from gestor import GestorPlanes
from PLAN import Plan
def main():
    gestor_planes = GestorPlanes()
    gestor_planes.leer_archivo_csv()
    bandera = False
    while not bandera:
        print("Menú de opciones:")
        print("1. Mostrar tipo de plan en una posición")
        print("2. Buscar planes por cobertura geográfica")
        print("3. Mostrar compañías por canales internacionales")
        print("4. Mostrar detalle de todos los planes")
        print("5. Salir")
        opcion = input("Ingrese una opción: ")

        if opcion == "1":
            posicion = int(input("Ingrese la posición del plan: "))
            gestor_planes.posicion(posicion)
        elif opcion == '2':
            c=input("Ingrese el tipo de cobertura: ")
            gestor_planes.cantCobertura(c)
        elif opcion == '3':
            buscado = int(input("Ingrese la cantidad de canales internacionales: "))
            gestor_planes.mostrar_companias_por_canales(buscado)
        elif opcion == '4':
            gestor_planes.mostrar_detalle_planes()
        elif opcion == '5':
            bandera = True
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == '__main__':
    main()
    
