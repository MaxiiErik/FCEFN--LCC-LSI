from classCongelados import *
from classRefrigerado import *
import csv

class GestorDeProductos:
    __listaproductos: list

    def __init__(self):
        self.__listaproductos = []

    def cargarProductos(self):
        bandera = False
        archivo = open(r"productos.csv", "r")
        reader = csv.reader(archivo, delimiter=";")

        for fila in reader:
            if bandera is False:
                bandera = True
            else:
                if fila[0] == "C":
                    fecha_env = datetime.datetime.strptime(fila[2], "%d/%m/%Y").date()
                    fecha_venc = datetime.datetime.strptime(fila[3], "%d/%m/%Y").date()
                    self.__listaproductos.append(Congelados(fila[1], fecha_env, fecha_venc, float(fila[4]), fila[5], fila[6], float(fila[7]), float(fila[8]),float(fila[9]), float(fila[10]), float(fila[11]),fila[12]))
                elif fila[0] == "R":
                    fecha_env = datetime.datetime.strptime(fila[2], "%d/%m/%Y").date()
                    fecha_venc = datetime.datetime.strptime(fila[3], "%d/%m/%Y").date()
                    self.__listaproductos.append(Refrigerado(fila[1], fecha_env, fecha_venc, float(fila[4]),fila[5],fila[6],float(fila[7]),fila[8]))
                else:
                    print("No se cargo correctamente")
                    
    def calcularCongelado(self):
        pass
    
    def muestra(self):
        for producto in self.__listaproductos:
            print(producto)
    
    def cargaManual(self):
        tipo=input("Ingrese el tipo de Producto (Congelado/Refigerado):").lower()
        nombre=input("Ingrese el nombre del producto: ")
        fechaEnvasadoa=input("Ingrese la fecha de envasado (xx/xx/xxxx): ")
        fechaVencimientoa= input("Ingrese la fecha de Vencimiento (xx/xx/xxxx):")        
        temperatura=float(input("Ingrese la temperatura de mantenimiento: "))
        pais=input("Ingrese el pais de origen: ")
        numeroLote=("Ingrese el numero de lote: ")
        costo=float(input("Ingrese el costo: $"))
        fechaEnvasado = datetime.datetime.strptime(fechaEnvasadoa, "%d/%m/%Y").date()
        fechaVencimiento = datetime.datetime.strptime(fechaVencimientoa, "%d/%m/%Y").date()

        if tipo=="congelado":
            nitro=float(input("Porcentaje de nitrogeno: %"))
            oxigeno=float(input("Porcentaje de oxigeno: %"))
            dioxido=float(input("Porcentaje de dioxido de carbono: %"))
            vapor=float(input("Porcentaje de vapor de agua: %"))
            metodo=input("Ingrese el metodo de congelacion: ")
            producto=Congelados(nombre,fechaEnvasado,fechaVencimiento,temperatura,pais,numeroLote,costo,nitro,oxigeno,dioxido,vapor,metodo)
            self.__listaproductos.append(producto)
        elif tipo=="refrigerado":
            organismo=input("Ingrese codigo organismo de supervision alimentaria: ")
            producto=Refrigerado(nombre,fechaEnvasado,fechaVencimiento,temperatura,pais,numeroLote,costo,organismo)
            self.__listaproductos.append(producto)
        else:
            print("Esta mal")
            

    def mostrarPos(self, pos):
        if isinstance(self.__listaproductos[pos-1], Congelados):
            print("El producto es un Congelado")
        elif isinstance(self.__listaproductos[pos-1], Refrigerado):
            print("El producto es un Refrigerado")
        else:
            print("El producto no es ni un Congelado ni un Refrigerado")
    
    def cantidad(self):
        cont1=0
        cont2=0
        for producto in self.__listaproductos:
            if isinstance(producto, Congelados):
                cont1+=1
            elif isinstance(producto,Refrigerado):
                cont2+=1
        print(f"Hay {cont2} productos refrigerados y {cont1} productos congelados")
        