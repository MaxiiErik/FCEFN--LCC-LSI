import numpy as np
from graphviz import Digraph
from clases.nodo import Nodo
from clases.arbol import ArbolGeneral


# Función para mostrar el árbol usando Graphviz
def mostrar_arbol_con_graphviz(arbol: ArbolGeneral):
    dot = Digraph(comment="Árbol de N-Reinas")
    
    def agregar_nodo(dot, nodo, padre_id=None):
        nodo_id = str(id(nodo))
        dot.node(nodo_id, str(nodo.getvalor()))
        
        if padre_id:
            dot.edge(padre_id, nodo_id)

        for hijo in nodo.getHijos():
            agregar_nodo(dot, hijo, nodo_id)
    
    agregar_nodo(dot, arbol.obtener_raiz())
    dot.render("n_reinas_arbol", view=True, format="png")


# N REINAS
N = 6

def mostrarTablero(nodo: Nodo, solucion: bool = False, lista: list = []):
    if nodo.getHijos() != []:
        for hijo in nodo.getHijos():
            lista.append(hijo.getvalor())
            mostrarTablero(hijo, True, lista)
            lista.pop()
    elif solucion:
        # Crear un tablero vacío
        tablero_visual = []
        
        # Rellenar el tablero con posiciones vacías
        for _ in range(N):
            fila = []  # Crear una nueva fila
            for _ in range(N):
                fila.append("|.|")  # Añadir un espacio vacío
            tablero_visual.append(fila)  # Añadir la fila al tablero
        
        # Colocar las reinas en el tablero
        for i in range(N):
            tablero_visual[i][lista[i]] = "|R|"  # Usar 'R' para las reinas
        
        print("==============================")
        for fila in tablero_visual:
            print(" ".join(fila))  # Imprimir cada fila del tablero
        print("==============================")



def esFactible(tablero, fila, columna):
    for i in range(fila):
        if tablero[i] == columna or abs(tablero[i] - columna) == abs(i - fila):
            return False
    return True

# Función principal que implementa la solución del problema de las N reinas
def NReinas(arbol, tablero, nodo, fila=0):
    if fila == N:
        print(f"Solución encontrada: {tablero}")
        return True
    else:
        solucion = False
        for columna in range(N):
            if esFactible(tablero, fila, columna):
                nuevo_nodo = Nodo(columna)
                nodo.agregar_hijo(nuevo_nodo)
                tablero[fila] = columna
                if NReinas(arbol, tablero, nuevo_nodo, fila=fila + 1):
                    solucion = True
                else:
                    nodo.eliminarHijo(columna, N)
                tablero[fila] = -1
        return solucion

if __name__ == '__main__':
    tablero = [-1] * N  # Inicializar el tablero con -1, lo que indica que no hay reinas colocadas
    arbol = ArbolGeneral(-1, N)  # Crear un árbol con la raíz inicial -1 (valor de inicio)
    raiz = arbol.obtener_raiz()  # Obtener la raíz del árbol
    tab = np.full((N, N), " ")

    NReinas(arbol, tablero, raiz)  # Llamada a la función principal

    # Mostrar el árbol usando Graphviz
    mostrar_arbol_con_graphviz(arbol)
    
    # Mostrar tablero
    mostrarTablero(raiz)
