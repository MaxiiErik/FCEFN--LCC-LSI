class Nodo:
    def __init__(self, dato=None):
        """
        Inicializa un nodo con un dato y un enlace al siguiente nodo.

        :param dato: Valor del nodo
        """
        self.dato = dato
        self.siguiente = None

    def get_dato(self):
        return self.dato

    def get_siguiente(self):
        return self.siguiente

    def set_siguiente(self, siguiente):
        self.siguiente = siguiente


class GrafoEncadenado:
    def __init__(self, vertices):
        """
        Inicializa un grafo utilizando listas de adyacencia.

        :param vertices: Número de vértices en el grafo
        """
        self.__num_vertices = vertices
        # Inicializa una lista de adyacencia
        self.__lista_adyacencia = [None] * vertices

    def agregar_arista(self, origen, destino, peso=1):
        """
        Agrega una arista entre los vértices 'origen' y 'destino'.

        :param origen: Índice del vértice de origen
        :param destino: Índice del vértice de destino
        :param peso: Peso de la arista (por defecto es 1)
        """
        if origen >= self.__num_vertices or destino >= self.__num_vertices:
            raise ValueError("Los vértices deben estar dentro del rango")

        # Agrega la arista a la lista de adyacencia para el vértice origen
        nuevo_nodo_origen = Nodo(destino)
        nuevo_nodo_origen.set_siguiente(self.__lista_adyacencia[origen])
        self.__lista_adyacencia[origen] = nuevo_nodo_origen

        # Agrega la arista a la lista de adyacencia para el vértice destino
        nuevo_nodo_destino = Nodo(origen)
        nuevo_nodo_destino.set_siguiente(self.__lista_adyacencia[destino])
        self.__lista_adyacencia[destino] = nuevo_nodo_destino

    def mostrar_lista(self):
        """Muestra la lista de adyacencia del grafo."""
        for i in range(self.__num_vertices):
            print(f"{i}: ", end="")
            nodo_actual = self.__lista_adyacencia[i]
            while nodo_actual is not None:
                print(f" -> {nodo_actual.get_dato()}", end="")
                nodo_actual = nodo_actual.get_siguiente()
            print()

    def nodos_adyacentes(self, nodo):
        """
        Muestra los nodos adyacentes al nodo dado.

        :param nodo: Índice del nodo para buscar nodos adyacentes
        :raises ValueError: Si el nodo está fuera de rango
        """
        if nodo >= self.__num_vertices:
            raise ValueError("El nodo debe estar dentro del rango")
        print("Los nodos adyacentes de", nodo, "son:", end=" ")
        nodo_actual = self.__lista_adyacencia[nodo]
        while nodo_actual is not None:
            print(f"{nodo_actual.get_dato()} -", end=" ")
            nodo_actual = nodo_actual.get_siguiente()
        print()

    def grado_nodo(self, nodo):
        """
        Muestra el grado del nodo dado.

        :param nodo: Índice del nodo para calcular el grado
        :raises ValueError: Si el nodo está fuera de rango
        """
        if nodo >= self.__num_vertices:
            raise ValueError("El nodo debe estar dentro del rango")

        grado = 0
        nodo_actual = self.__lista_adyacencia[nodo]
        while nodo_actual is not None:
            grado += 1
            nodo_actual = nodo_actual.get_siguiente()

        print("El grado del nodo", nodo, "es", grado)

    def camino(self, inicio, fin):
        """
        Busca un camino entre los nodos 'inicio' y 'fin' utilizando búsqueda en profundidad.

        :param inicio: Nodo de inicio
        :param fin: Nodo de destino
        :return: Una lista con el camino encontrado o None si no hay camino
        """
        visitados = [False] * self.__num_vertices
        pila = [(inicio, [inicio])]  # Pila que contiene tuplas (nodo_actual, camino_actual)

        while pila:
            nodo_actual, camino = pila.pop()
            if nodo_actual == fin:
                return camino

            if not visitados[nodo_actual]:
                visitados[nodo_actual] = True

                nodo_adjacente = self.__lista_adyacencia[nodo_actual]
                while nodo_adjacente is not None:
                    destino = nodo_adjacente.get_dato()
                    if not visitados[destino]:
                        pila.append((destino, camino + [destino]))
                    nodo_adjacente = nodo_adjacente.get_siguiente()

        return None  # No se encontró camino

    def es_conexo(self):
        """
        Determina si el grafo es conexo.

        :return: True si el grafo es conexo, False en caso contrario
        """
        visitados = [False] * self.__num_vertices
        pila = [0]  # Comienza desde el primer vértice

        while pila:
            vertice = pila.pop()
            if not visitados[vertice]:
                visitados[vertice] = True
                nodo_adjacente = self.__lista_adyacencia[vertice]
                while nodo_adjacente is not None:
                    destino = nodo_adjacente.get_dato()
                    if not visitados[destino]:
                        pila.append(destino)
                    nodo_adjacente = nodo_adjacente.get_siguiente()

        return all(visitados)  # Verifica si todos los nodos fueron visitados

    def es_aciclico(self):
        """
        Determina si el grafo es acíclico utilizando búsqueda en profundidad.

        :return: True si el grafo es acíclico, False en caso contrario
        """
        visitados = [False] * self.__num_vertices
        stack = [False] * self.__num_vertices  # Para marcar el camino actual

        def dfs(v):
            visitados[v] = True
            stack[v] = True

            nodo_adjacente = self.__lista_adyacencia[v]
            while nodo_adjacente is not None:
                if not visitados[nodo_adjacente.get_dato()]:
                    if dfs(nodo_adjacente.get_dato()):
                        return True
                elif stack[nodo_adjacente.get_dato()]:
                    return True
                nodo_adjacente = nodo_adjacente.get_siguiente()

            stack[v] = False
            return False

        for i in range(self.__num_vertices):
            if not visitados[i]:
                if dfs(i):
                    return False

        return True

    def BEA(self, inicio):
        """
        Realiza una búsqueda en anchura (BEA) desde el nodo 'inicio'.

        :param inicio: Nodo de inicio
        :return: Lista de nodos en el orden que se visitan
        """
        visitados = [False] * self.__num_vertices
        cola = [inicio]
        orden_visita = []

        while cola:
            nodo_actual = cola.pop(0)
            if not visitados[nodo_actual]:
                visitados[nodo_actual] = True
                orden_visita.append(nodo_actual)

                nodo_adjacente = self.__lista_adyacencia[nodo_actual]
                while nodo_adjacente is not None:
                    if not visitados[nodo_adjacente.get_dato()]:
                        cola.append(nodo_adjacente.get_dato())
                    nodo_adjacente = nodo_adjacente.get_siguiente()

        return orden_visita

    def BEP(self, inicio):
        """
        Realiza una búsqueda en profundidad (BEP) desde el nodo 'inicio'.

        :param inicio: Nodo de inicio
        :return: Lista de nodos en el orden que se visitan
        """
        visitados = [False] * self.__num_vertices
        pila = [inicio]
        orden_visita = []

        while pila:
            nodo_actual = pila.pop()
            if not visitados[nodo_actual]:
                visitados[nodo_actual] = True
                orden_visita.append(nodo_actual)

                nodo_adjacente = self.__lista_adyacencia[nodo_actual]
                while nodo_adjacente is not None:
                    if not visitados[nodo_adjacente.get_dato()]:
                        pila.append(nodo_adjacente.get_dato())
                    nodo_adjacente = nodo_adjacente.get_siguiente()

        return orden_visita

# Ejemplo de uso
if __name__ == "__main__":
    grafo_encadenado = GrafoEncadenado(5)  # Crea un grafo con 5 vértices
    # Agregar aristas
    grafo_encadenado.agregar_arista(1, 2)
    grafo_encadenado.agregar_arista(1, 3)
    grafo_encadenado.agregar_arista(2, 3)
    grafo_encadenado.agregar_arista(3, 4)

    # Mostrar la lista de adyacencia
    print("Lista de adyacencia:")
    grafo_encadenado.mostrar_lista()
    grafo_encadenado.nodos_adyacentes(1)
    grafo_encadenado.grado_nodo(1)
    print("Camino de 1 a 4:", grafo_encadenado.camino(1, 4))
    if grafo_encadenado.es_conexo():
        print("El grafo es conexo.")
    else:
        print("El grafo NO es conexo.")
    print("El grafo es acíclico." if grafo_encadenado.es_aciclico() else "El grafo NO es acíclico.")
    print("Orden de visita en BEA desde el nodo 1:", grafo_encadenado.BEA(1))
    print("Orden de visita en BEP desde el nodo 1:", grafo_encadenado.BEP(1))
