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



# Crear una instancia de la pila
pila = Pila()

# Caso 1: Pila vacía
print("Caso 1: Pila vacía")
print(pila.vacia())  # Debe imprimir True

# Caso 2: Insertar elementos
print("Caso 2: Insertar elementos")
pila.insertar(10)
pila.insertar(20)
pila.insertar(30)

# Caso 3: Mostrar elementos
print("Caso 3: Mostrar elementos")
pila.recorrer()  # Debe imprimir 30, 20, 10 (en ese orden)

# Caso 4: Suprimir elementos
print("Caso 4: Suprimir elementos")
print(pila.suprimir())  # Debe imprimir 30
print(pila.suprimir())  # Debe imprimir 20
print(pila.suprimir())

# Caso 5: Verificar si está vacía después de suprimir todos los elementos

print("Caso 5: Verificar si está vacía después de suprimir todos los elementos")
print(pila.vacia())  # Debe imprimir True

# Caso 6: Recorrer todos los elementos de la pila usando la politica LIFO
pila.insertar(10)
pila.insertar(20)
pila.insertar(30)
pila.recorrer()