import numpy as np

class Grafo:
    def __init__(self, vertices):
        """
        Inicializa un grafo con una matriz de adyacencia de tamaño vertices x vertices.

        :param vertices: Número de vértices en el grafo
        """
        self.__num_vertices = vertices
        # Inicializamos la matriz de adyacencia con ceros
        self.__matriz_adyacencia = np.zeros((vertices, vertices), dtype=int)

    def agregar_arista(self, origen, destino, peso=1):
        """
        Agrega una arista entre los vértices 'origen' y 'destino'.

        :param origen: Índice del vértice de origen
        :param destino: Índice del vértice de destino
        :param peso: Peso de la arista (por defecto es 1)
        :raises ValueError: Si los vértices están fuera de rango
        """
        if origen >= self.__num_vertices or destino >= self.__num_vertices:
            raise ValueError("Los vértices deben estar dentro del rango de la matriz")
        # Agrega la arista (dirigida) con su peso
        self.__matriz_adyacencia[origen][destino] = peso
        self.__matriz_adyacencia[destino][origen] = peso  # Si es no dirigido

    def mostrar_matriz(self):
        """Muestra la matriz de adyacencia del grafo."""
        print("Matriz de adyacencia:")
        for fila in self.__matriz_adyacencia:
            print(fila)

    def nodos_adyacentes(self, nodo):
        """
        Muestra los nodos adyacentes al nodo dado.

        :param nodo: Índice del nodo para buscar nodos adyacentes
        :raises ValueError: Si el nodo está fuera de rango
        """
        if nodo >= self.__num_vertices:
            raise ValueError("El nodo debe estar dentro del rango de la matriz")
        adyacentes = []
        for i in range(self.__num_vertices):
            if self.__matriz_adyacencia[nodo][i] != 0:  # Si hay conexión
                adyacentes.append(i)
        return adyacentes

    def grado_nodo(self, nodo):
        """
        Devuelve el grado del nodo dado.

        :param nodo: Índice del nodo para calcular el grado
        :raises ValueError: Si el nodo está fuera de rango
        """
        if nodo >= self.__num_vertices:
            raise ValueError("El nodo debe estar dentro del rango de la matriz")
        return int(np.sum(self.__matriz_adyacencia[nodo]))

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
                
                for vecino in range(self.__num_vertices):
                    if self.__matriz_adyacencia[nodo_actual][vecino] != 0 and not visitados[vecino]:
                        pila.append((vecino, camino + [vecino]))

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
                for i in range(self.__num_vertices):
                    if self.__matriz_adyacencia[vertice][i] != 0 and not visitados[i]:
                        pila.append(i)

        return all(visitados)  # Verifica si todos los nodos fueron visitados

    def es_aciclico(self):
        """
        Determina si el grafo es acíclico.

        :return: True si el grafo es acíclico, False en caso contrario
        """
        visitados = [False] * self.__num_vertices
        pila = [(0, -1)]  # Pila que contiene tuplas (nodo_actual, padre)

        while pila:
            nodo_actual, padre = pila.pop()
            if not visitados[nodo_actual]:
                visitados[nodo_actual] = True
                
                for vecino in range(self.__num_vertices):
                    if self.__matriz_adyacencia[nodo_actual][vecino] != 0:
                        if not visitados[vecino]:
                            pila.append((vecino, nodo_actual))  # Guardar padre
                        elif padre != vecino:  # Detectar un ciclo
                            return False
        return True  # No se detectó ciclo

    def bea(self):
        """
        Realiza un recorrido en amplitud (BFS) del grafo y retorna el orden de los nodos visitados.

        :return: Lista de nodos en el orden de visita
        """
        visitados = [False] * self.__num_vertices
        cola = []
        orden = []

        # Comenzar desde el primer vértice
        cola.append(0)
        visitados[0] = True

        while cola:
            vertice = cola.pop(0)  # Sacar el primer vértice de la cola
            orden.append(vertice)

            for i in range(self.__num_vertices):
                if self.__matriz_adyacencia[vertice][i] != 0 and not visitados[i]:
                    cola.append(i)
                    visitados[i] = True

        return orden

    def bep(self):
        """
        Realiza un recorrido en profundidad (DFS) del grafo y retorna el orden de los nodos visitados.

        :return: Lista de nodos en el orden de visita
        """
        visitados = [False] * self.__num_vertices
        orden = []

        def dfs(v):
            visitados[v] = True
            orden.append(v)

            for i in range(self.__num_vertices):
                if self.__matriz_adyacencia[v][i] != 0 and not visitados[i]:
                    dfs(i)

        # Comenzar desde el primer vértice
        dfs(0)
        return orden

# Ejemplo de uso
if __name__ == "__main__":
    grafo = Grafo(5)  # Crea un grafo con 5 vértices
    # Agregar aristas
    grafo.agregar_arista(0, 1)
    grafo.agregar_arista(0, 2)
    grafo.agregar_arista(1, 2)
    grafo.agregar_arista(1, 3)
    grafo.agregar_arista(2, 4)

    # Mostrar la matriz de adyacencia
    print("Matriz de adyacencia:")
    grafo.mostrar_matriz()

    print("Nodos adyacentes de 1:", grafo.nodos_adyacentes(1))
    print("Grado del nodo 1:", grafo.grado_nodo(1))
    print("Camino de 1 a 4:", grafo.camino(1, 4))
    
    if grafo.es_conexo():
        print("El grafo es conexo.")
    else:
        print("El grafo NO es conexo.")

    if grafo.es_aciclico():
        print("El grafo es acíclico.")
    else:
        print("El grafo NO es acíclico.")

    print("Recorrido en amplitud (BFS):", grafo.bea())
    print("Recorrido en profundidad (DFS):", grafo.bep())
