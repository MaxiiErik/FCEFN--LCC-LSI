class Nodo:
    def __init__(self, destino, peso):
        self.destino = destino  # Nodo destino
        self.peso = peso  # Peso de la arista
        self.siguiente = None  # Puntero al siguiente nodo

class Digrafo:
    def __init__(self, vertices):
        """
        Inicializa un digrafo con una lista de adyacencia de tamaño vertices.

        :param vertices: Número de vértices en el digrafo
        """
        self.__num_vertices = vertices
        self.__lista_adyacencia = [None] * vertices  # Lista de adyacencia

    def agregar_arista(self, origen, destino, peso=1):
        """
        Agrega una arista dirigida entre los vértices 'origen' y 'destino'.

        :param origen: Índice del vértice de origen
        :param destino: Índice del vértice de destino
        :param peso: Peso de la arista (por defecto es 1)
        :raises ValueError: Si los vértices están fuera de rango
        """
        if origen >= self.__num_vertices or destino >= self.__num_vertices:
            raise ValueError("Los vértices deben estar dentro del rango de la lista")
        
        nuevo_nodo = Nodo(destino, peso)
        nuevo_nodo.siguiente = self.__lista_adyacencia[origen]  # Enlazar nuevo nodo
        self.__lista_adyacencia[origen] = nuevo_nodo  # Actualizar la lista de adyacencia

    def mostrar_lista_adyacencia(self):
        """Muestra la lista de adyacencia del digrafo."""
        for i in range(self.__num_vertices):
            print(f"Vértice {i}: ", end="")
            actual = self.__lista_adyacencia[i]
            while actual:
                print(f" -> {actual.destino} (Peso: {actual.peso})", end="")
                actual = actual.siguiente
            print()

    def nodos_adyacentes(self, nodo):
        """
        Muestra los nodos adyacentes al nodo dado (nodos a los que se puede llegar desde el nodo).

        :param nodo: Índice del nodo para buscar nodos adyacentes
        :raises ValueError: Si el nodo está fuera de rango
        """
        if nodo >= self.__num_vertices:
            raise ValueError("El nodo debe estar dentro del rango de la lista")
        
        adyacentes = []
        actual = self.__lista_adyacencia[nodo]
        while actual:
            adyacentes.append(actual.destino)
            actual = actual.siguiente
        return adyacentes  # Retornar lista de adyacentes

    def grado_salida(self, nodo):
        """
        Muestra el grado de salida del nodo dado.

        :param nodo: Índice del nodo para calcular el grado de salida
        :raises ValueError: Si el nodo está fuera de rango
        """
        if nodo >= self.__num_vertices:
            raise ValueError("El nodo debe estar dentro del rango de la lista")

        grado = 0
        actual = self.__lista_adyacencia[nodo]
        while actual:
            grado += 1
            actual = actual.siguiente
        return grado  # Retornar el grado de salida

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
                
                actual = self.__lista_adyacencia[nodo_actual]
                while actual:
                    if not visitados[actual.destino]:
                        pila.append((actual.destino, camino + [actual.destino]))
                    actual = actual.siguiente

        return None  # No se encontró camino

    def es_conexo(self):
        """
        Determina si el digrafo es conexo (todas las aristas son accesibles).

        :return: True si el digrafo es conexo, False en caso contrario
        """
        visitados = [False] * self.__num_vertices
        pila = [0]  # Comienza desde el primer vértice

        while pila:
            vertice = pila.pop()
            if not visitados[vertice]:
                visitados[vertice] = True
                actual = self.__lista_adyacencia[vertice]
                while actual:
                    if not visitados[actual.destino]:
                        pila.append(actual.destino)
                    actual = actual.siguiente

        return all(visitados)  # Verifica si todos los nodos fueron visitados

    def es_aciclico(self):
        """
        Determina si el digrafo es acíclico utilizando búsqueda en profundidad.

        :return: True si el digrafo es acíclico, False en caso contrario
        """
        visitados = [False] * self.__num_vertices
        en_pila = [False] * self.__num_vertices
        
        def dfs(nodo):
            visitados[nodo] = True
            en_pila[nodo] = True
            
            actual = self.__lista_adyacencia[nodo]
            while actual:
                if not visitados[actual.destino]:
                    if dfs(actual.destino):
                        return True
                elif en_pila[actual.destino]:  # Encontramos un ciclo
                    return True
                actual = actual.siguiente
            
            en_pila[nodo] = False
            return False
        
        for i in range(self.__num_vertices):
            if not visitados[i]:
                if dfs(i):
                    return False  # Hay un ciclo
        return True  # No hay ciclos

    def bea(self, inicio):
        """
        Busca el recorrido en amplitud desde un nodo de inicio.

        :param inicio: Nodo de inicio
        :return: Lista de nodos visitados en orden
        """
        visitados = [False] * self.__num_vertices
        cola = [inicio]
        orden = []

        while cola:
            nodo_actual = cola.pop(0)
            if not visitados[nodo_actual]:
                visitados[nodo_actual] = True
                orden.append(nodo_actual)

                actual = self.__lista_adyacencia[nodo_actual]
                while actual:
                    if not visitados[actual.destino]:
                        cola.append(actual.destino)
                    actual = actual.siguiente
        
        return orden

    def bep(self, inicio):
        """
        Busca el recorrido en profundidad desde un nodo de inicio.

        :param inicio: Nodo de inicio
        :return: Lista de nodos visitados en orden
        """
        visitados = [False] * self.__num_vertices
        orden = []

        def dfs(nodo):
            visitados[nodo] = True
            orden.append(nodo)

            actual = self.__lista_adyacencia[nodo]
            while actual:
                if not visitados[actual.destino]:
                    dfs(actual.destino)
                actual = actual.siguiente
        
        dfs(inicio)
        return orden

# Ejemplo de uso
if __name__ == "__main__":
    digrafo = Digrafo(5)  # Crea un digrafo con 5 vértices
    # Agregar aristas
    digrafo.agregar_arista(0, 1)
    digrafo.agregar_arista(0, 2)
    digrafo.agregar_arista(1, 3)
    digrafo.agregar_arista(2, 3)
    digrafo.agregar_arista(3, 4)

    # Mostrar la lista de adyacencia
    print("Lista de adyacencia:")
    digrafo.mostrar_lista_adyacencia()
    
    # Consultar nodos adyacentes
    adyacentes = digrafo.nodos_adyacentes(0)
    print("Los nodos adyacentes de 0 son:", adyacentes)
    
    # Consultar grado de salida
    grado_salida = digrafo.grado_salida(0)
    print("El grado de salida del nodo 0 es:", grado_salida)
    
    # Buscar un camino
    camino = digrafo.camino(0, 4)
    print("Camino de 0 a 4:", camino)
    
    # Verificar si es conexo
    if digrafo.es_conexo():
        print("El digrafo es conexo.")
    else:
        print("El digrafo NO es conexo.")
    
    # Verificar si es acíclico
    if digrafo.es_aciclico():
        print("El digrafo es acíclico.")
    else:
        print("El digrafo NO es acíclico.")
    
    # Recorrido en amplitud
    recorrido_bea = digrafo.bea(0)
    print("Recorrido en amplitud desde el nodo 0:", recorrido_bea)

    # Recorrido en profundidad
    recorrido_bep = digrafo.bep(0)
    print("Recorrido en profundidad desde el nodo 0:", recorrido_bep)
