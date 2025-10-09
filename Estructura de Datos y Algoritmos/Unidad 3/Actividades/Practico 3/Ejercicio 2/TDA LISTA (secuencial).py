import numpy as np

class Lista:
    __lista: np.ndarray
    __dimension: int
    __ultimo: int
    __cantidad: int

    def __init__(self, dim=6):
        self.__dimension = dim
        self.__ultimo = -1
        self.__cantidad = 0
        self.__lista = np.empty(self.__dimension, dtype=object)

    def vacia(self):
        return self.__cantidad == 0

    def insertar(self, obj, posi):
        if self.__cantidad < self.__dimension: 
            if posi >= 0 and posi <= self.__cantidad:  
                i = self.__cantidad
                while i > posi:
                    self.__lista[i] = self.__lista[i - 1]  
                    i -= 1
                self.__lista[posi] = obj 
                self.__cantidad += 1 
                self.__ultimo += 1  
            else:
                print("La posición no es válida")
        else:
            print("La lista está llena")

    def suprimirPosicion(self, posi):
        if not self.vacia():
            if posi >= 0 and posi <= self.__ultimo:
                if posi <= self.__ultimo:
                    for j in range(posi, self.__ultimo):
                        self.__lista[j] = self.__lista[j + 1]
                    self.__ultimo -= 1
                    self.__cantidad -= 1
            else:
                print("La posición no es válida")
        else:
            print("La lista está vacía")

    def buscar(self, obj):
        if not self.vacia():
            i = 0
            while i <= self.__ultimo and self.__lista[i] != obj:
                i += 1
            if i <= self.__ultimo:
                print(f"Elemento {obj} se encuentra en la posición: {i}")
            else:
                print("Elemento no encontrado")
        else:
            print("La lista está vacía")

    def primerElemento(self):
        if not self.vacia():
            return self.__lista[0]
        else:
            print("La lista está vacía")

    def ultimoElemento(self):
        if not self.vacia():
            return self.__lista[self.__ultimo]
        else:
            print("La lista está vacía")

    def siguiente(self, posicion):
        if not self.vacia():
            if posicion == self.__ultimo:
                print("Se encuentra en la última posición de la lista")
            else:
                if posicion >= 0 and posicion < self.__ultimo:
                    print(f"El siguiente es: {self.__lista[posicion + 1]}")
        else:
            print("La lista está vacía")

    def anterior(self, posicion):
        if not self.vacia():
            if posicion == 0:
                print("Se encuentra en el primer elemento de la lista")
            else:
                if posicion > 0 and posicion <= self.__ultimo:
                    print(f"El anterior es: {self.__lista[posicion - 1]}")
        else:
            print("La lista está vacía")

    def recorrer(self):
        if self.vacia():
            print("La lista está vacía")
        else:
            i = 0
            while i <= self.__ultimo:
                print(f"Posición {i}: {self.__lista[i]}")
                i += 1

                
                
# Crear la lista
mi_lista = Lista()

# Prueba de inserción
print("Inserción de elementos:")
mi_lista.insertar(10, 0)
mi_lista.insertar(20, 1)
mi_lista.insertar(5, 0)
mi_lista.insertar(15, 2)

# Mostrar la lista
mi_lista.recorrer()

# Recuperar primer y último elemento
print(f"\nPrimer elemento: {mi_lista.primerElemento()}")
print(f"Último elemento: {mi_lista.ultimoElemento()}")

# Buscar un elemento
mi_lista.buscar(15)  # Debería encontrar el elemento en la posición correspondiente
mi_lista.buscar(25)  # Debería indicar que no se encontró

# Eliminar un elemento por posición
mi_lista.suprimirPosicion(1)
print("\nDespués de eliminar el elemento en la posición 1:")
mi_lista.recorrer()

# Ver siguiente y anterior en una posición
print("\nSiguiente y anterior:")
mi_lista.siguiente(0)
mi_lista.anterior(1)
