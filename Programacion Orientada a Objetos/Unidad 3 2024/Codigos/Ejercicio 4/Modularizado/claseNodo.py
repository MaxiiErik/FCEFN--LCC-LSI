from clasePublicaciones import Publicaciones
class Nodo:
    __objeto: Publicaciones
    __siguiente: object
    def __init__(self,objeto) -> None:
        self.__objeto = objeto
        self.__siguiente=None
    def setsiguiente (self, siguiente):
        self.__siguiente=siguiente
    def getsiguiente(self):
        return self.__siguiente
    def getdato(self):
        return self.__objeto
    