from claseMovmiento import Movimiento
import numpy as np
import csv
class GestorMovimientos:
    __cantidad: int
    __dimension: int
    __incremento: int
    __listamovimientos: np.ndarray
    def __init__(self) -> None:
        self.__cantidad=0
        self.__dimension=21
        self.__incremento=5
        self.__listamovimientos = np.empty(self.__dimension,dtype=Movimiento)
    def agregarMovimiento(self,unmovimiento):
        if self.__cantidad==self.__dimension:
            self.__dimension+=self.__incremento
            self.__listamovimientos.resize(self.__dimension)
        self.__listamovimientos[self.__cantidad]=unmovimiento
        self.__cantidad+=1
            
    def cargarArchivo(self):
        bandera=False
        archivo=open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Practica Operativa 1 (Tema 2)\MovimientosAbril2024.csv")
        reader=csv.reader(archivo,delimiter=';')
        for fila in reader:
            if bandera is False:
                bandera=True
            else:
                self.agregarMovimiento(Movimiento(int(fila[0]),fila[1],fila[2],fila[3],float(fila[4])))
        archivo.close()
        
    def mostrar(self):#Printeo para verficar la correcta carga
        for movimiento in self.__listamovimientos:
            print(movimiento)
            
    def obtenerMovimiento (self,numC):
        existe=bool(False)
        i=int(0)
        while i<self.__cantidad and existe is False:
            if self.__listamovimientos[i].getNcuenta()==numC:
                existe=bool(True)
            else:
                i+=1
        return existe
    
    def ordenar (self):
        self.__listamovimientos=np.sort(self.__listamovimientos)
        print("Los movimientos fueron ordenados por numeros de cuenta.\n")
            