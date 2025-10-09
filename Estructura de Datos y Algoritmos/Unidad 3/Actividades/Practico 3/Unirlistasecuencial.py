import numpy as np

class Lista:
    __lista: np.ndarray
    __dimension: int
    __ultimo: int
    
    def __init__(self, dim=10):
        self.__dimension = dim
        self.__ultimo = -1
        self.__lista = np.empty(self.__dimension, dtype=object)
    
    def vacia(self):
        return self.__ultimo == -1
        
    def insertar(self, x, p):
        if 1 <= p <= self.__ultimo + 2 and self.__ultimo + 1 < self.__dimension:
            for i in range(self.__ultimo + 1, p - 1, -1):
                self.__lista[i] = self.__lista[i - 1]
            self.__lista[p - 1] = x
            self.__ultimo += 1
        else:
            print("Posición no válida o lista llena.")

    def suprimir(self, p):
        if 1 <= p <= self.__ultimo + 1:
            x = self.__lista[p - 1]
            for i in range(p - 1, self.__ultimo):
                self.__lista[i] = self.__lista[i + 1]
            self.__ultimo -= 1
            return x
        else:
            print("Posición no válida.")
            return None

    def recuperar(self, p):
        if 1 <= p <= self.__ultimo + 1:
            return self.__lista[p - 1]
        else:
            print("Posición no válida.")
            return None

    def buscar(self, x):
        for i in range(self.__ultimo + 1):
            if self.__lista[i] == x:
                return i + 1
        print("Elemento no encontrado.")
        return None

    def primerElemento(self):
        if self.__ultimo >= 0:
            return self.__lista[0]
        else:
            print("La lista está vacía.")
            return None

    def ultimoElemento(self):
        if self.__ultimo >= 0:
            return self.__lista[self.__ultimo]
        else:
            print("La lista está vacía.")
            return None

    def siguiente(self, p):
        if 1 <= p < self.__ultimo + 1:
            return p + 1
        else:
            print("No hay posición siguiente válida.")
            return None

    def anterior(self, p):
        if 1 < p <= self.__ultimo + 1:
            return p - 1
        else:
            print("No hay posición anterior válida.")
            return None

    def recorrer(self):
        if self.__ultimo >= 0:
            for i in range(self.__ultimo + 1):
                print(f"Posición {i + 1}: {self.__lista[i]}")
        else:
            print("La lista está vacía.")
            
            
def unir(lista1, lista2):
    for i in range(1, lista2._Lista__ultimo + 2):  # Recorrer todos los elementos de lista2
        if lista1._Lista__ultimo + 1 < lista1._Lista__dimension:  # Verificar si hay espacio en lista1
            lista1._Lista__ultimo += 1
            lista1._Lista__lista[lista1._Lista__ultimo] = lista2.recuperar(i)
        else:
            print("La lista 1 está llena. No se pueden agregar más elementos.")
            return
            


if __name__ == "__main__":
    lista1= Lista(5)
    lista2= Lista(10)
    
    # Insertar elementos en las listas
    lista1.insertar("h", 1)
    lista1.insertar("o", 2)
    lista1.insertar("l", 3)
    lista1.insertar("a", 4)
    lista2.insertar("m", 1)
    lista2.insertar("u", 2)
    lista2.insertar("n", 3)
    lista2.insertar("d", 4)
    lista2.insertar("o", 5)
    
    # Unir las dos listas
    unir(lista1, lista2)
    lista1.recorrer()