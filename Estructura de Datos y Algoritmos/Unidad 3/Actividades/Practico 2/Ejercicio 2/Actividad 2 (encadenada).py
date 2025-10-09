class Nodo:
    __dato: None
    __siguiente: None

    def __init__(self, dato):
        self.__dato = dato
        self.__siguiente = None

    def set_siguiente(self, sig):
        self.__siguiente = sig

    def get_siguiente(self):
        return self.__siguiente

    def get_dato(self):
        return self.__dato


class Pila:
    __tope: object
    __tamaño: int

    def __init__(self):
        self.__tope = None
        self.__tamaño = 0

    def vacia(self):
        return self.__tope is None

    def insertar(self, item):
        nuevo_nodo = Nodo(item)
        nuevo_nodo.set_siguiente(self.__tope)
        self.__tope = nuevo_nodo
        self.__tamaño += 1

    def suprimir(self):
        if self.vacia():
            print("Pila vacía")
            return None
        else:
            item = self.__tope.get_dato()
            self.__tope = self.__tope.get_siguiente()
            self.__tamaño -= 1
            return item

    def recorrer(self):
        actual = self.__tope
        while actual:
            print(actual.get_dato())
            actual = actual.get_siguiente()

            
            
if __name__ == "__main__":
    pila=Pila()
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

