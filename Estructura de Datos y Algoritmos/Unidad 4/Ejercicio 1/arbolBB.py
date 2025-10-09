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



# Crear el árbol
arbol = ArbolBinarioBusqueda()

# Insertar nodos en el árbol
arbol.insertar(50)
arbol.insertar(30)
arbol.insertar(70)
arbol.insertar(20)
arbol.insertar(40)
arbol.insertar(60)
arbol.insertar(80)

# Mostrar los recorridos
arbol.inOrden(arbol.raiz)
print("In orden")                    # Debería mostrar: InOrden: [20, 30, 40, 50, 60, 70, 80]
arbol.preOrden(arbol.raiz)  
print("Pre Orden")                   # Debería mostrar: PreOrden: [50, 30, 20, 40, 70, 60, 80]
arbol.postOrden(arbol.raiz) 
print("Post Orden")                  # Debería mostrar: PostOrden: [20, 40, 30, 60, 80, 70, 50]

# Buscar nodos
print(arbol.buscar(40))   # Debería mostrar: Nodo con clave 40 encontrado.
print(arbol.buscar(100))  # Debería mostrar: Error: El elemento 100 no se encuentra en el árbol.

# Nivel de un nodo
print(arbol.nivel(70))    # Debería mostrar: Nivel del nodo con clave 70 es 1.
print(arbol.nivel(20))    # Debería mostrar: Nivel del nodo con clave 20 es 2.

# Verificar si un nodo es hoja
print(arbol.hoja(80))     # Debería mostrar: Verdadero: El nodo con clave 80 es una hoja.
print(arbol.hoja(30))     # Debería mostrar: Falso: El nodo con clave 30 no es una hoja.

# Verificar relaciones padre-hijo
print(arbol.padre(50, 30))   # Debería mostrar: El nodo 50 es el padre de 30.
print(arbol.padre(30, 40))   # Debería mostrar: El nodo 30 es el padre de 40.
print(arbol.hijo(40, 30))    # Debería mostrar: Verdadero: 40 es hijo derecho de 30.

# Camino de un nodo a otro
print(arbol.camino(50, 40))  # Debería mostrar: Camino desde 50 a 40: [50, 30, 40]

# Altura del árbol
print(arbol.altura())        # Debería mostrar: La altura del árbol es 3.

# Suprimir un nodo (caso sin hijos)
arbol.suprimir(80)
arbol.inOrden(arbol.raiz) 
print("")                     # Debería mostrar: InOrden: [20, 30, 40, 50, 60, 70]

# Suprimir un nodo (caso con un hijo)
arbol.suprimir(30)
arbol.inOrden(arbol.raiz)     
print("")                     # Debería mostrar: InOrden: [20, 40, 50, 60, 70]

# Suprimir un nodo (caso con dos hijos)
arbol.suprimir(50)
arbol.inOrden(arbol.raiz)     
print("")                     # Debería mostrar: InOrden: [20, 40, 60, 70]


