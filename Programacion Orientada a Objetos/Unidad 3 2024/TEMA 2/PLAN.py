import abc
from abc import ABC

class Plan(ABC):
    __nombre_compania= str
    __duracion_plan: int
    __cobertura_geografica: str
    __precio_base: float

    def __init__(self,nombre_compania, duracion_plan, cobertura_geografica, precio_base):
        self.__nombre_compania = nombre_compania
        self.__duracion_plan = duracion_plan
        self.__cobertura_geografica = cobertura_geografica
        self.__precio_base = precio_base

    def get_nombre_compania(self):
        return self.__nombre_compania

    def get_duracion_plan(self):
        return self.__duracion_plan

    def get_cobertura_geografica(self):
        return self.__cobertura_geografica

    def get_precio_base(self):
        return self.__precio_base
    
    @abc.abstractmethod 
    def calcular_importe_final(self):
        pass


    def mostrar_detalle(self):
        print(f"Tipo de plan: {self.__class__.__name__}")
        print(f"Nombre de la compañía: {self.__nombre_compania}")
        print(f"Duración del plan: {self.__duracion_plan}")
        print(f"Cobertura geográfica: {self.__cobertura_geografica}")
        print(f"Importe final: {self.calcular_importe_final()}")
