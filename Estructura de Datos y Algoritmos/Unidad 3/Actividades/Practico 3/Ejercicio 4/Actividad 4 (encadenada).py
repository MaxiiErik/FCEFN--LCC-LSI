import random

class nodo:
    __dato: object
    __siguiente: int
    def __init__(self):
        self.__siguiente = -2
    def setDato(self, dato):
        self.__dato = dato
    def getDato(self):
        return self.__dato
    def setSiguiente(self, siguiente):
        self.__siguiente = siguiente
    def getSiguiente(self):
        return self.__siguiente

class Lista:
    __inicio: None
    __cantidad: int
    def __init__(self):
        self.__inicio = None
        self.__cantidad = 0

    def vacia(self):
        return self.__inicio is None

    def crear(self, obj):
        nuevo_nodo = nodo()
        nuevo_nodo.setDato(obj)
        nuevo_nodo.setSiguiente(None)
        if self.vacia():
            self.__inicio = nuevo_nodo
        else:
            actual = self.__inicio
            while actual.getSiguiente() is not None:
                actual = actual.getSiguiente()
            actual.setSiguiente(nuevo_nodo)
        self.__cantidad += 1

    def insertar(self, obj, pos):
        nuevo_nodo = nodo()
        nuevo_nodo.setDato(obj)
        nuevo_nodo.setSiguiente(None)
        if pos < 0 or pos > self.__cantidad:
            print("Posición no válida")
            return
        if pos == 0:
            nuevo_nodo.setSiguiente(self.__inicio)
            self.__inicio = nuevo_nodo
        else:
            actual = self.__inicio
            anterior = None
            i = 0
            while i < pos:
                anterior = actual
                actual = actual.getSiguiente()
                i += 1
            nuevo_nodo.setSiguiente(actual)
            anterior.setSiguiente(nuevo_nodo)
        self.__cantidad += 1


    def suprimir_posicion(self, pos):
        if self.vacia():
            print("La lista está vacía")
            return
        if pos < 0 or pos >= self.__cantidad:
            print("Posición no válida")
            return
        actual = self.__inicio
        anterior = None
        i = 0
        while i < pos:
            anterior = actual
            actual = actual.getSiguiente()
            i += 1
        if anterior is None:
            self.__inicio = actual.getSiguiente()
        else:
            anterior.setSiguiente(actual.getSiguiente())
        self.__cantidad -= 1
    
    def recuperar(self, pos):
        if self.vacia():
            print("La lista está vacía")
            return None
        if pos < 0 or pos >= self.__cantidad:
            print("Posición no válida")
            return None
        actual = self.__inicio
        i = 0
        while i < pos:
            actual = actual.getSiguiente()
            i += 1
        return actual.getDato()


    def buscar(self, obj):
        if self.vacia():
            print("La lista está vacía")
            return
        actual = self.__inicio
        pos = 0
        while actual is not None and actual.getDato() != obj:
            actual = actual.getSiguiente()
            pos += 1
        if actual is None:
            print("El elemento no se encontró")
        else:
            print(f"Elemento {obj} se encuentra en la posición: {pos}")

    def primer_elemento(self):
        if self.vacia():
            print("La lista está vacía")
        else:
            return self.__inicio.getDato()

    def ultimo_elemento(self):
        if self.vacia():
            print("La lista está vacía")
        else:
            actual = self.__inicio
            while actual.getSiguiente() is not None:
                actual = actual.getSiguiente()
            return actual.getDato()

    def siguiente(self, posicion):
        if posicion < 0 or posicion >= self.__cantidad:
            print("Posición no válida")
            return
        actual = self.__inicio
        i = 0
        while i < posicion:
            actual = actual.getSiguiente()
            i += 1
        if actual.getSiguiente() is None:
            print("Se encuentra en la última posición de la lista")
        else:
            print(f"El siguiente es: {actual.getSiguiente().getDato()}")

    def anterior(self, posicion):
        if posicion <= 0 or posicion >= self.__cantidad:
            print("Posición no válida")
            return
        actual = self.__inicio
        i = 0
        while i < posicion - 1:
            actual = actual.getSiguiente()
            i += 1
        print(f"El anterior es: {actual.getDato()}")

    def recorrer (self):
        if self.vacia():
            print("La lista está vacía")
        else:
            actual = self.__inicio
            pos = 0
            while actual is not None:
                print(f"Posición {pos}: {actual.getDato()}")
                actual = actual.getSiguiente()
                pos += 1


class matriz:
    __fila:int
    __columna:int
    __matriz:list
    def __init__(self,fila) -> None:
        self.__fila=fila
        self.__columna=fila
        self.__matriz=[]
        for i in range(self.__fila):
            lista=Lista()
            self.__matriz+=[lista]
    def getFila(self,posi):
        return self.__matriz[posi]
    def insertar(self):
        for i in range(self.__fila):
            for j in range(self.__columna):
                num=random.randint(1,10)
                self.__matriz[i].insertar(num,j)
    def sumarMatrices(self,matri1,matri2):
        for i in range(self.__fila):
            matriz1=matri1.getFila(i)
            matriz2=matri2.getFila(i)
            for j in range(self.__columna):
                suma=matriz1.recuperar(j)+matriz2.recuperar(j)
                self.__matriz[i].insertar(suma,j)
    def mostrar(self):
        for i in range(self.__fila):
            self.__matriz[i].recorrer()
if __name__ == "__main__":
    tamano=4
    matri1=matriz(tamano)
    matri2=matriz(tamano)
    matri3=matriz(tamano)
    matri1.insertar()
    matri2.insertar()
    print("matriz 1")
    matri1.mostrar()
    print("matriz 2")
    matri2.mostrar()
    matri3.sumarMatrices(matri1,matri2)
    print("matriz 3")
    matri3.mostrar()