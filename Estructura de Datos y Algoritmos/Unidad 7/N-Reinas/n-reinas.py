import numpy as np
from clases.nodo import Nodo
from clases.arbol import ArbolGeneral
N = 4
def mostrarTablero(nodo:Nodo,solucion:bool=False,lista:list=[]):
    if nodo.getHijos()!=[]:
        for hijo in nodo.getHijos():
            lista.append(hijo.getvalor())
            mostrarTablero(hijo,True,lista)
            lista.pop()
    elif solucion:
        for i in range(N):
            tab[i][lista[i]]="*"
        print("==============================")
        print(tab)
        tab.fill(" ")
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
        solucion=False
        for columna in range(N):
            if esFactible(tablero, fila, columna):
                nuevo_nodo=Nodo(columna)
                nodo.agregar_hijo(nuevo_nodo)
                tablero[fila]=columna
                if NReinas(arbol, tablero, nuevo_nodo, fila=fila+1):
                    solucion=True
                else:
                    nodo.eliminarHijo(columna,N)
                tablero[fila]=-1
        return solucion

if __name__=='__main__':
    tablero = [-1] * N  # Inicializar el tablero con -1, lo que indica que no hay reinas colocadas
    arbol = ArbolGeneral(-1,N)  # Crear un árbol con la raíz inicial -1 (valor de inicio)
    raiz = arbol.obtener_raiz()  # Obtener la raíz del árbol
    tab=np.full((N,N)," ")

    NReinas(arbol, tablero, raiz)  # Llamada a la función principal
    # Mostrar el árbol una vez que todas las soluciones se han agregado
    arbol.mostrar_arbol()
    mostrarTablero(raiz)
