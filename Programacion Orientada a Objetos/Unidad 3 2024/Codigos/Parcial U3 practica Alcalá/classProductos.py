import datetime
import abc
from abc import ABC

class Productos(ABC):
    __nombre: str
    __fechaEnv: datetime.date
    __fechaVen: datetime.date
    __temperatura: float
    __paisOri: str
    __lote: str
    __costo: float

    def __init__(self, nombre, fechaEnvasado, fechaVencimiento, temperatura, paisOrigen, lote, costo) -> None:
        self.__nombre = nombre
        self.__fechaEnv = fechaEnvasado
        self.__fechaVen = fechaVencimiento
        self.__temperatura = temperatura
        self.__paisOri = paisOrigen
        self.__lote = lote
        self.__costo = costo

    def getCosto(self):
        return self.__costo

    def getFeechaVenc(self):
        return self.__fechaVen
    
    @abc.abstractmethod #Defino la funcion como un metodo abstracto.
    def calcularVenta(self):
        pass
        
    def __str__(self):
        return (
            f"Nombre: {self.__nombre}, Pais Origen: {self.__paisOri}, Temperatura de mantenimiento recomendada: {self.__temperatura}°, Importe Venta: {self.calcularVenta()}"
        )
