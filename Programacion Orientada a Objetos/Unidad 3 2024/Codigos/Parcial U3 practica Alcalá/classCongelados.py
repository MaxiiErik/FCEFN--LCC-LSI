from classProductos import *

class Congelados(Productos):
    __nitrogeno: float
    __oxigeno: float
    __dioxido: float
    __vapor: float
    __metodoCongelacion: str

    def __init__(self, nombre, fechaEnvasado, fechaVencimiento, temperatura, paisOrigen, lote, costo, nitrogeno, oxigeno,dioxido, vapor, metodo) -> None:
        super().__init__(nombre, fechaEnvasado, fechaVencimiento, temperatura, paisOrigen, lote, costo)
        self.__nitrogeno = nitrogeno
        self.__oxigeno = oxigeno
        self.__dioxido = dioxido
        self.__vapor = vapor
        self.__metodoCongelacion = metodo

    def calcularVenta(self):
        tipo = self.__metodoCongelacion.lower()
        if tipo == 'mecanico' or tipo == 'criogenico':
            return self.getCosto() * 1.15
        
    def get_nitrogeno(self):
        return self.__nitrogeno

    def get_oxigeno(self):
        return self.__oxigeno

    def get_dioxido(self):
        return self.__dioxido

    def get_vapor(self):
        return self.__vapor

    def get_metodo_congelacion(self):
        return self.__metodoCongelacion
