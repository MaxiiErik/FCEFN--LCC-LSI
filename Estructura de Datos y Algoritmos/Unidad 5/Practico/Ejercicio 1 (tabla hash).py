import numpy as np
import random

# Definimos la clase tabla_hash
class tabla_hash:
    __lista: np.array
    def __init__(self, primoo, N=20):
        if primoo:
            self.__M = self.primo(int(N / 0.7))
        else:
            self.__M = int(N / 0.7)
        self.__lista = np.ndarray(self.__M, dtype=object)

    def hash(self, clave):
        return int(clave) % self.__M

    def insertar(self, clave):
        cont = 1
        direccion = self.hash(clave)
        while self.__lista[direccion] is not None and cont != self.__M:
            cont += 1
            direccion = (direccion + 1) % self.__M
        if cont != self.__M:
            self.__lista[direccion] = clave
            print(self.__lista[direccion])
            print(f"Comparaciones que ocupó: {cont}")
        else:
            print("Tabla llena")

    def buscar(self, clave):
        direccion = self.hash(clave)
        cont = 1
        band = False
        while self.__lista[direccion] is not None and cont != self.__M:
            if self.__lista[direccion] == clave:
                print(f"El valor: {self.__lista[direccion]} se encontró en {cont} comparaciones\n")
                cont = self.__M
                band = True
            else:
                direccion = (direccion + 1) % self.__M
                cont += 1
        if not band:
            print("No se encontró")

    def primo(self, x):
        i = 2
        while i < x and x % i != 0:
            i += 1
        if i == x:
            return x
        else:
            return self.primo(x + 1)


# Punto de entrada del programa
if __name__ == "__main__":
        # Prueba 1: hash con primo
    tabla = tabla_hash(True)
    tabla.insertar("46725519")
    # Insertando 19 claves aleatorias entre 46000000 y 46999999
    for _ in range(19):
        tabla.insertar(str(random.randint(46000000, 46999999)))
    print("---------------------------------------------------")
    # Prueba 2: hash sin primo
    tabla = tabla_hash(False)
    tabla.insertar("46725519")
    # Insertando 19 claves aleatorias
    for _ in range(19):
        tabla.insertar(str(random.randint(46000000, 46999999)))

    # Búsqueda de un valor
    tabla.buscar("46725519")
