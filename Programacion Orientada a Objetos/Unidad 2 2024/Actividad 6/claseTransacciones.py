class Transacciones:
    __cvu:int
    __numtransaccion: int
    __importe: float
    __tipo: str
    def __init__(self,cvu,numtransaccion,importe,tipo):
        self.__cvu=cvu
        self.__numtransaccion=numtransaccion
        self.__importe=importe
        self.__tipo=tipo
    def getCvu(self):
        return self.__cvu
    def getNumtransa(self):
        return self.__numtransaccion
    def getImporte(self):
        return self.__importe
    def getTipo(self):
        return self.__tipo
    def __str__(self) -> str:
        return f"CVU: {self.__cvu}, Numero transaccion: {self.__numtransaccion}, Importe: {self.__importe}, Tipo: {self.__tipo}"
