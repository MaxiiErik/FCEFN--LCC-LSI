import csv
from clase_beca import Beca

class ManejadorBecas:
    __listaBecas=[]
    def __init__(self) -> None:
        self.__listaBecas=[]
    def cargar (self):
        with open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Actividad 4\Actividad de repaso\becas.csv",'r')as archivo:
            lector=csv.reader(archivo,delimiter=';')
            next(lector)
            for fila in lector:
                a,b,c=fila
                becas=Beca(int(a),str(b),float(c))
                self.__listaBecas.append(becas)
        archivo.close()
        
    def mostrar(self):    
        for i in range(len(self.__listaBecas)):
            print(self.__listaBecas[i])
            
    def get_listaaBecas(self):
        return self.__listaBecas
            