class Cliente:
    __nombre: str
    __apellido: str
    __dni:int
    __nrocuenta:int
    __saldoant:float
    def __init__(self,nombre,apellido,dni,nrocuenta,saldoant):
        self.__nombre=nombre
        self.__apellido=apellido
        self.__dni=dni
        self.__nrocuenta=nrocuenta
        self.__saldoant=saldoant
    def getNombre(self):
        return self.__nombre
    def getApellido(self):
        return self.__apellido
    def getDni(self):
        return self.__dni
    def getNrocuenta(self):
        return self.__nrocuenta
    def getSaldoant(self):
        return self.__saldoant
    def __str__(self) -> str:
        return f'Nombre: {self.__nombre}  ||  Apellido: {self.__apellido}  ||  DNI: {self.__dni}  ||  Nro de cuenta: {self.__nrocuenta}  ||  Saldo anterior: {self.__saldoant}\n______________________________________________________________________________________________________________________________________'
