from claseMiembro import Miembro
import numpy as np
import csv
class GestorMiembros:
    __listamiembros:np.ndarray
    __cantidad: int
    __dimension: int
    __incremento: int
    def __init__(self) -> None:
        self.__cantidad=0
        self.__dimension=17
        self.__incremento=1
        self.__listamiembros=np.empty(self.__dimension, dtype=Miembro)
    def agregarmiembro(self,other):
        if self.__cantidad==self.__dimension:
            self.__dimension+=self.__incremento
            self.__listamiembros.resize(self.__dimension)
        self.__listamiembros[self.__cantidad]=other
        self.__cantidad+=1
    def cargar(self):
        bandera=False
        archivo=open("Miembros.csv",'r')
        reader=csv.reader(archivo,delimiter=';')
        for fila in reader:
            if bandera is False:
                bandera=True
            else:
                self.agregarmiembro(Miembro(int(fila[0]),str(fila[1]),str(fila[2])))
        archivo.close()

    def buscarcorreo(self, gv):
        buscar = str(input("Ingrese el correo electronico: "))
        i=0
        encontrado=False
        while i < len (self.__listamiembros) and encontrado== False:
            miembro=self.__listamiembros[i]
            if buscar == miembro.getCorreo():
                gv.obtenermin(miembro.getId())
            i+=1
    def buscarMiembroPorId(self, id):
        i = 0
        while i < len(self.__listamiembros) and self.__listamiembros[i].getId()!= id:
            i += 1
        if i < len(self.__listamiembros):
            return self.__listamiembros[i]
        return None
    