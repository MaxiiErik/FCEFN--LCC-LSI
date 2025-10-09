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
            

# Crear una instancia de la pila
pila = PilaNP(5)  # Capacidad máxima de 5 elementos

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
pila.mostrar()  # Debe imprimir [30 20 10]

# Caso 4: Suprimir elementos
print("Caso 4: Suprimir elementos")
print(pila.suprimir())  # Debe imprimir 30
print(pila.suprimir())  # Debe imprimir 20

# Caso 5: Verificar si está vacía después de suprimir todos los elementos
print("Caso 5: Verificar si está vacía después de suprimir todos los elementos")
print(pila.vacia())  # Debe imprimir False (ya que quedan 4 espacios libres)

# Caso 6: Llenar la pila y luego intentar insertar (debe lanzar una excepción)
print("Caso 6: Llenar la pila y luego intentar insertar")
pila.insertar(20)
pila.insertar(30)
pila.insertar(40)
pila.insertar(50)
try:
    pila.insertar(60)
except IndexError as e:
    print(f"Excepción capturada: {e}")


# Caso 7: Insertar diferentes tipos de datos (hay que eliminar los datos anterirores porque la pila esta llena)
pila.recorrer()