class Cuenta:
    #Variables de clase
    __apellido: str
    __nombre: str
    __dni: int
    __telefono: int
    __saldo: float
    __cvu: int
    __porcentaje: float=68
    def __init__(self,apellido,nombre,dni,telefono,saldo,cvu):
        #Variables de instacia
        self.__apellido=apellido
        self.__nombre=nombre
        self.__dni=dni
        self.__telefono=telefono
        self.__saldo=saldo
        self.__cvu=cvu
    def getApellido(self):
        return self.__apellido
    def getNombre(self):
        return self.__nombre
    def getDni(self):
        return self.__dni
    def getTelefono(self):
        return self.__telefono
    def getSaldo(self):
        return self.__saldo
    def getCvu(self):
        return self.__cvu
    def setSaldo(self,saldo):
        self.__saldo=(self.__saldo+ (self.__saldo*(saldo/100)))
    @classmethod
    def getPorcentaje(cls):
        return cls.__porcentaje
    @classmethod
    def setPorcentaje(cls,nuevo):
        cls.__porcentaje = float(nuevo)
    def __str__(self) -> str:
        return f'Apellido: {self.__apellido}, Nombre: {self.__nombre}, DNI: {self.__dni}, Telefono: {self.__telefono}, Saldo: {self.__saldo:.2f}, CVU: {self.__cvu}, Porcentaje: {self.__porcentaje}'
