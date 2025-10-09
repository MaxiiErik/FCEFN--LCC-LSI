from nodo import Nodo

class ArbolBinarioBusqueda:
    def __init__(self):
        self.raiz = None
    
    def crear(self):
        self.raiz = None
    
    def insertar(self, X):
        nuevo_nodo = Nodo(X)
        if self.raiz is None:
            self.raiz = nuevo_nodo
        else:
            actual = self.raiz
            while actual is not None:
                if X < actual.getDato():
                    if actual.getIzquierdo() is None:
                        actual.setIzquierdo(nuevo_nodo)
                        actual = None  # Detenemos el bucle asignando None a `actual`
                    else:
                        actual = actual.getIzquierdo()
                elif X > actual.getDato():
                    if actual.getDerecho() is None:
                        actual.setDerecho(nuevo_nodo)
                        actual = None  # Detenemos el bucle asignando None a `actual`
                    else:
                        actual = actual.getDerecho()
                else:
                    print("Error: El elemento ya existe en el árbol.")
                    actual = None  # Salir del bucle

    def suprimir(self, X):
        actual = self.raiz
        padre = None
        while actual is not None and actual.getDato() != X:
            padre = actual
            if X < actual.getDato():
                actual = actual.getIzquierdo()
            else:
                actual = actual.getDerecho()

        if actual is None:
            print(f"Error: El elemento {X} no se encuentra en el árbol.")
            return

        # Caso 1: Nodo a eliminar no tiene hijos
        if actual.getIzquierdo() is None and actual.getDerecho() is None:
            if actual == self.raiz:
                self.raiz = None
            elif actual == padre.getIzquierdo():
                padre.setIzquierdo(None)
            else:
                padre.setDerecho(None)

        # Caso 2: Nodo a eliminar tiene un solo hijo
        elif actual.getIzquierdo() is None or actual.getDerecho() is None:
            hijo = actual.getIzquierdo() if actual.getIzquierdo() is not None else actual.getDerecho()
            if actual == self.raiz:
                self.raiz = hijo
            elif actual == padre.getIzquierdo():
                padre.setIzquierdo(hijo)
            else:
                padre.setDerecho(hijo)

        # Caso 3: Nodo a eliminar tiene dos hijos
        else:
            sucesor_padre = actual
            sucesor = actual.getDerecho()

            # Encontrar el sucesor (el nodo más a la izquierda en el subárbol derecho)
            while sucesor.getIzquierdo() is not None:
                sucesor_padre = sucesor
                sucesor = sucesor.getIzquierdo()

            # Reemplazar el valor del nodo actual con el valor del sucesor
            actual.setDato(sucesor.getDato())

            # Suprimir el sucesor, que no tendrá más de un hijo
            if sucesor_padre.getIzquierdo() == sucesor:
                sucesor_padre.setIzquierdo(sucesor.getDerecho())
            else:
                sucesor_padre.setDerecho(sucesor.getDerecho())

    def buscar(self, X):
        actual = self.raiz
        while actual is not None:
            if X == actual.getDato():
                return f"Nodo con clave {X} encontrado."
            elif X < actual.getDato():
                actual = actual.getIzquierdo()
            else:
                actual = actual.getDerecho()
        return f"Error: El elemento {X} no se encuentra en el árbol."

    def nivel(self, X):
        actual = self.raiz
        nivel = 0
        while actual is not None:
            if X == actual.getDato():
                return f"Nivel del nodo con clave {X} es {nivel}."
            elif X < actual.getDato():
                actual = actual.getIzquierdo()
            else:
                actual = actual.getDerecho()
            nivel += 1
        return f"Error: El nodo con clave {X} no se encuentra en el árbol."
    
    def hoja(self, X):
        actual = self.raiz
        while actual is not None:
            if X == actual.getDato():
                if actual.getIzquierdo() is None and actual.getDerecho() is None:
                    return f"Verdadero: El nodo con clave {X} es una hoja."
                else:
                    return f"Falso: El nodo con clave {X} no es una hoja."
            elif X < actual.getDato():
                actual = actual.getIzquierdo()
            else:
                actual = actual.getDerecho()
        return f"Error: El nodo con clave {X} no se encuentra en el árbol."

    def hijo(self, X, Z):
        actual = self.raiz
        while actual is not None:
            if Z == actual.getDato():
                if actual.getIzquierdo() and actual.getIzquierdo().getDato() == X:
                    return f"Verdadero: {X} es hijo izquierdo de {Z}."
                elif actual.getDerecho() and actual.getDerecho().getDato() == X:
                    return f"Verdadero: {X} es hijo derecho de {Z}."
                else:
                    return f"Falso: {X} no es hijo de {Z}."
            elif Z < actual.getDato():
                actual = actual.getIzquierdo()
            else:
                actual = actual.getDerecho()
        return f"Error: El nodo con clave {Z} no se encuentra en el árbol."

    def padre(self, X, Z):
        actual = self.raiz
        padre = None
        
        while actual is not None:
            if Z == actual.getDato():
                if padre and padre.getDato() == X:
                    return f"El nodo {X} es el padre de {Z}."
                else:
                    return f"Falso: {X} no es el padre de {Z}."
            
            padre = actual
            if Z < actual.getDato():
                actual = actual.getIzquierdo()
            else:
                actual = actual.getDerecho()
        
        return f"Error: El nodo con clave {Z} no se encuentra en el árbol."

    def camino(self, X, Z):
        actual = self.raiz
        camino = []
        while actual is not None:
            camino.append(actual.getDato())
            if Z == actual.getDato():
                return f"Camino desde {X} a {Z}: {camino}"
            elif Z < actual.getDato():
                actual = actual.getIzquierdo()
            else:
                actual = actual.getDerecho()
        return f"Error: El nodo con clave {Z} no se encuentra en el árbol."

    def altura(self):
        if self.raiz is None:
            return 0
        nivel = 0
        cola = [(self.raiz, 1)]
        while cola:
            nodo, nivel_actual = cola.pop(0)
            nivel = max(nivel, nivel_actual)
            if nodo.getIzquierdo():
                cola.append((nodo.getIzquierdo(), nivel_actual + 1))
            if nodo.getDerecho():
                cola.append((nodo.getDerecho(), nivel_actual + 1))
        return f"La altura del árbol es {nivel}."

        # PreOrden: Visitar el nodo, luego el subárbol izquierdo, luego el subárbol derecho
    def preOrden(self, nodo):
        if nodo:
            print(nodo.getDato(), end=" ")  # Visita antes de recorrer los subárboles
            self.preOrden(nodo.getIzquierdo())
            self.preOrden(nodo.getDerecho())

    # PostOrden: Recorrer el subárbol izquierdo, luego el subárbol derecho, luego visitar el nodo
    def postOrden(self, nodo):
        if nodo:
            self.postOrden(nodo.getIzquierdo())
            self.postOrden(nodo.getDerecho())
            print(nodo.getDato(), end=" ")  # Visita después de recorrer los subárboles

    # InOrden: Recorrer el subárbol izquierdo, visitar el nodo, luego el subárbol derecho
    def inOrden(self, nodo):
        if nodo:
            self.inOrden(nodo.getIzquierdo())
            print(nodo.getDato(), end=" ")  # Visita entre recorrer los subárboles
            self.inOrden(nodo.getDerecho())






    # Inciso a: Mostrar padre y hermano de un nodo
    def padre_y_hermano(self, X):
        actual = self.raiz
        padre = None
        while actual is not None:
            if actual.getDato() == X:
                if padre is not None:
                    # Determinar el hermano
                    if padre.getIzquierdo() and padre.getIzquierdo().getDato() != X:
                        hermano = padre.getIzquierdo().getDato()
                    elif padre.getDerecho() and padre.getDerecho().getDato() != X:
                        hermano = padre.getDerecho().getDato()
                    else:
                        hermano = None
                    
                    return f"Padre: {padre.getDato()}, Hermano: {hermano if hermano else 'No tiene hermano.'}"
                else:
                    return "El nodo es la raíz, por lo que no tiene padre."
            elif X < actual.getDato():
                padre = actual
                actual = actual.getIzquierdo()
            else:
                padre = actual
                actual = actual.getDerecho()
        return f"Error: El nodo con clave {X} no se encuentra en el árbol."

    # Inciso b: Mostrar la cantidad de nodos de manera recursiva
    def contar_nodos(self, nodo):
        if nodo is None:
            return 0
        return 1 + self.contar_nodos(nodo.getIzquierdo()) + self.contar_nodos(nodo.getDerecho())


