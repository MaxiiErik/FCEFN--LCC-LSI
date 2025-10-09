import csv
from claseTransacciones import Transacciones

class GestorTransacciones:
    __listatransacciones: list
    def __init__(self) -> None:
        self.__listatransacciones=[]
    def cargarArc(self):
        bandera=False
        archivo=open("transaccionesBilletera.csv",'r')
        reader=csv.reader(archivo,delimiter=',')
        for fila in reader:
            if not bandera:
                bandera=True
            else:
                self.__listatransacciones.append(Transacciones(int(fila[0]),int(fila[1]),float(fila[2]),str(fila[3])))
    def mostrar(self):   
        for transaccion in self.__listatransacciones:
            print(transaccion)
    def actualizarsaldo(self,cvu,saldo):
        for i in range(len(self.__listatransacciones)):
            if self.__listatransacciones[i].getCvu()==cvu:
                if self.__listatransacciones[i].getTipo()=='D':
                    saldo-=self.__listatransacciones[i].getImporte()
        print(f"El saldo actualizado es: ${saldo:.2f}")