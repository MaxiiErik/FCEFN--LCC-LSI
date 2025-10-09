import numpy as np

#CLASE COLA
class ColaSecuencial:
    __lista:np.ndarray
    __maximo:int
    __ultimo:int
    __primero:int
    __cantidad:int
    def __init__(self,max) -> None:
        from clases.nodo import Nodo
        self.__lista=np.ndarray(max,dtype=Nodo)
        self.__maximo=max
        self.__ultimo=0
        self.__primero=0
        self.__cantidad=0
    def estaVacia(self):
        return self.__cantidad==0
    def insertar(self,elem):
        if(self.__cantidad<self.__maximo):
            self.__lista[self.__ultimo]=elem
            self.__ultimo=(self.__ultimo+1)%self.__maximo
            self.__cantidad+=1
        else:
            print("LISTA VACIA")
    def suprimir(self):
        if self.estaVacia():
            print("LISTA VACIA")
            return None
        else:
            x=self.__lista[self.__primero]
            self.__primero=(self.__primero+1)%self.__maximo
            self.__cantidad-=1
            return x
    def getLista(self):
        return self.__lista
    
#CLASE NODO
class Nodo:
    __valor:int
    __hijos:list
    def __init__(self, valor):
        self.__valor=valor
        self.__hijos=[]

    def agregar_hijo(self, hijo):
        self.__hijos.append(hijo)

    def cant_hijos(self):
        return len(self.__hijos)

    def getvalor(self):
        return self.__valor
    
    def getHijos(self):
        return self.__hijos
    
    def eliminarHijo(self,valor,N):
        queue=ColaSecuencial(N)
        queue.insertar(self)
        while not queue.estaVacia():
            nodoActual=queue.suprimir()
            for i,hijo in enumerate(nodoActual.getHijos()):
                if hijo.getvalor()==valor:
                    nodoActual.getHijos().pop(i)
                    return True
                else:
                    queue.insertar(hijo)
    def mostrar(self, nivel=0):
        print(" " *nivel *4+ str(self.__valor))
        for hijo in self.__hijos:
            hijo.mostrar(nivel + 1)
            
#CLASE ARBOL
class ArbolGeneral:
    __raiz:Nodo
    __N:int
    def __init__(self, valor_raiz,N):
        self.__raiz = Nodo(valor_raiz)
        self.__N=N
    def obtener_raiz(self):
        return self.__raiz

    def mostrar_arbol(self):
        if self.__raiz:
            self.__raiz.mostrar()
        else:
            print("el arbol esta vacio.")

    def suprimir(self, valor):
        if self.__raiz.getvalor() == valor:
            print("no se puede suprimir la raíz del arbol.")
            return

        if not self.__raiz.eliminarHijo(valor,self.__N):
            print(f"el nodo con valor {valor} no fue encontrado en el arbol.")
            
#N REINAS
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

