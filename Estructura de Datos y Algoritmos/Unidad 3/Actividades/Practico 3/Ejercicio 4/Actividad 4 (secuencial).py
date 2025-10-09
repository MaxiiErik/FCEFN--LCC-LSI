import random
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
            

class Matriz:
    __fila: int
    __columna: int
    __matriz: list
    def __init__(self, fila) -> None:
        self.__fila = fila
        self.__columna = fila
        self.__matriz = [Lista(self.__columna) for _ in range(self.__fila)]
    def getFila(self, posi):
        return self.__matriz[posi]
    def insertar(self):
        for i in range(self.__fila):
            for j in range(1, self.__columna + 1):  # Ajustar índices basados en 1
                num = random.randint(1, 10)
                self.__matriz[i].insertar(num, j)
    def sumarMatrices(self, matri1, matri2):
        for i in range(self.__fila):
            fila1 = matri1.getFila(i)
            fila2 = matri2.getFila(i)
            for j in range(1, self.__columna + 1):  # Ajustar índices basados en 1
                suma = fila1.recuperar(j) + fila2.recuperar(j)
                self.__matriz[i].insertar(suma, j)
    def mostrar(self):
        for i in range(self.__fila):
            self.__matriz[i].recorrer()


if __name__ == "__main__":
    tamano = 4
    matri1 = Matriz(tamano)
    matri2 = Matriz(tamano)
    matri3 = Matriz(tamano)

    # Insertar valores aleatorios en las matrices 1 y 2
    matri1.insertar()
    matri2.insertar()

    print("Matriz 1:")
    matri1.mostrar()

    print("Matriz 2:")
    matri2.mostrar()

    # Sumar las dos matrices y guardar el resultado en matri3
    matri3.sumarMatrices(matri1, matri2)

    print("Matriz 3 (suma de Matriz 1 y Matriz 2):")
    matri3.mostrar()

            
