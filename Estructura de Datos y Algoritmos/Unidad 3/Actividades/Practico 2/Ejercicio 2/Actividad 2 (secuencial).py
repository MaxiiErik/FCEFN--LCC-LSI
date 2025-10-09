import numpy as np

class PilaNP:
    __items: object
    __tope: int
    __capacidad: int
    def __init__(self, capacidad):
        self.__items = np.empty(capacidad, dtype=object)  # Array de objetos 
        self.__tope = -1
        self.__capacidad = capacidad

    def vacia(self):
        return self.__tope == -1

    def insertar(self, elemento):
        if self.__tope < self.__capacidad - 1:
            self.__tope += 1
            self.__items[self.__tope] = elemento
            return elemento
        else:
            raise IndexError("Pila llena")

    def suprimir(self):
        if self.vacia():
            raise IndexError("Pila vacía")
        else:
            elemento = self.__items[self.__tope]
            self.__tope -= 1
            return elemento
    
    def recorrer(self):
        i=0
        while i<=self.__tope:
            print(self.__items[self.__tope-i])
            i+=1    


       
if __name__ == "__main__":
    pila=PilaNP(10)
    divisor=2
    dividendo=int(input("Ingrese el numero decimal: "))
    resto=0
    cadena=""
    while dividendo>=divisor:
        resto=dividendo%divisor
        pila.insertar(resto)
        dividendo=int(dividendo/divisor)
    pila.insertar(dividendo)
    while not pila.vacia():
        cadena+=str(pila.suprimir())
    print(cadena)
