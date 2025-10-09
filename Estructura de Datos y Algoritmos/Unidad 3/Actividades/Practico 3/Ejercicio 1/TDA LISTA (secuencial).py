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

                
def prueba_lista():
    print("=== PRUEBA DE LA CLASE LISTA ===")
    
    # Crear una lista con capacidad para 5 elementos
    lista = Lista(dim=5)
    print("¿La lista está vacía?", lista.vacia())  # True

    # Insertar elementos en la lista
    print("\nInsertar elementos:")
    lista.insertar("A", 1)  # Lista: ["A"]
    lista.insertar("B", 2)  # Lista: ["A", "B"]
    lista.insertar("C", 2)  # Lista: ["A", "C", "B"]
    lista.recorrer()        # Debería mostrar: A, C, B

    # Recuperar elementos por posición
    print("\nRecuperar elementos:")
    print("Elemento en posición 1:", lista.recuperar(1))  # A
    print("Elemento en posición 2:", lista.recuperar(2))  # C
    print("Elemento en posición 3:", lista.recuperar(3))  # B

    # Buscar elementos
    print("\nBuscar elementos:")
    print("Posición de 'A':", lista.buscar("A"))  # 1
    print("Posición de 'C':", lista.buscar("C"))  # 2
    print("Posición de 'Z':", lista.buscar("Z"))  # None

    # Obtener primer y último elemento
    print("\nPrimer y último elemento:")
    print("Primer elemento:", lista.primerElemento())  # A
    print("Último elemento:", lista.ultimoElemento())  # B

    # Obtener siguiente y anterior posición
    print("\nSiguiente y anterior posición:")
    print("Siguiente a posición 1:", lista.siguiente(1))  # 2
    print("Anterior a posición 2:", lista.anterior(2))    # 1
    print("Siguiente a posición 3:", lista.siguiente(3))  # None
    print("Anterior a posición 1:", lista.anterior(1))    # None

    # Suprimir elementos por posición
    print("\nSuprimir elementos:")
    print("Eliminar elemento en posición 2 (C):", lista.suprimir(2))  # Elimina "C"
    lista.recorrer()  # Debería mostrar: A, B
    print("Eliminar elemento en posición 1 (A):", lista.suprimir(1))  # Elimina "A"
    lista.recorrer()  # Debería mostrar: B

    # Probar si la lista está vacía
    print("\nProbar si la lista está vacía:")
    lista.suprimir(1)  # Elimina "B", lista queda vacía
    lista.recorrer()   # Debería mostrar: "La lista está vacía."
    print("¿La lista está vacía?", lista.vacia())  # True

    # Intentar operaciones en una lista vacía
    print("\nOperaciones en lista vacía:")
    print("Primer elemento:", lista.primerElemento())  # None
    print("Último elemento:", lista.ultimoElemento())  # None
    print("Siguiente a posición 1:", lista.siguiente(1))  # None
    print("Anterior a posición 1:", lista.anterior(1))    # None
    print("Recuperar posición 1:", lista.recuperar(1))    # None
    print("Eliminar posición 1:", lista.suprimir(1))      # None

    print("\n=== PRUEBA COMPLETADA ===")

# Llamar a la prueba
prueba_lista()
