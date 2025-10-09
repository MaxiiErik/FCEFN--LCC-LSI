from abc import ABC
import abc
class vehiculo(ABC):
    __color: str
    __cantRuedas: int
    def __init__(self,c,ruedas) -> None:
        self.__color= c
        self.__cantRuedas= ruedas
    @abc.abstractmethod
    def arrancar(self):
        pass
    def mostrarVehiculo(self):
        print(f"{type(self)} {self.__color} {self.__cantRuedas}")
        
class Motorizado(vehiculo):
    __velocidadMaxima: int
    __cilindradas: float
    def __init__(self, c, ruedas, v, cil) -> None:
        self.__velocidadMaxima=v
        self.__cilindradas=cil

class Camioneta()