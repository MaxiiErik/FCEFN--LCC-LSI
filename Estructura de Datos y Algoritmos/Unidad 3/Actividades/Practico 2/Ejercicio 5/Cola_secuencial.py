import numpy as np
class Cola:
    __maximo: int
    __primero: int
    __cantidad: int
    __ultimo: int
    __items: np.ndarray
    def __init__(self, maximo=0):
        self.__maximo = maximo
        self.__primero = 0
        self.__ultimo = 0
        self.__cantidad = 0
        self.__items = np.empty(self.__maximo, dtype=object)

    def vacia(self):
        return self.__cantidad == 0

    def insertar(self, x):
        if self.__cantidad < self.__maximo:
            self.__items[self.__ultimo] = x
            self.__ultimo = (self.__ultimo + 1) % self.__maximo
            self.__cantidad += 1
            return x
        else:
            return print("La cola está llena.")

    def suprimir(self):
        if self.vacia():
            return print("Pila vacía")
        else:
            x = self.__items[self.__primero]
            self.__primero = (self.__primero + 1) % self.__maximo
            self.__cantidad -= 1
            return x

    def recorrer(self):
        if not self.vacia():
            i = self.__primero
            for _ in range(self.__cantidad):
                print(self.__items[i])
                i = (i + 1) % self.__maximo
                

# Crear una cola con capacidad para 5 elementos
cola = Cola(5)
#Se insertan 6 elementos, para asi superar la capacidad de la cola
cola.insertar(10)
cola.insertar(20)
cola.insertar(30)
cola.insertar(40)
cola.insertar(50)
cola.insertar(60)
#Deberia lanzar un mensaje de "Cola llena" y posteriormente mostrar los elementos cargados
cola.recorrer()
#Este metodo elimina el primer elemento cargado, en este caso "10"
cola.suprimir()
#Verificamos la eliminacion de dicho elemento
print("-----------------------")
cola.recorrer()




