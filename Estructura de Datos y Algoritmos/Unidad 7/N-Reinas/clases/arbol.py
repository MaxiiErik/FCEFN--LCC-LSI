from clases.nodo import Nodo

# CLASE ARBOL
class ArbolGeneral:
    __raiz:Nodo
    __N:int
    def __init__(self, valor_raiz, N):
        self.__raiz = Nodo(valor_raiz)
        self.__N = N
    def obtener_raiz(self):
        return self.__raiz