class Movimiento:
    __ncuenta:int
    __fecha:str 
    __descripcion:str
    __tipoMovi:str
    __importe:float
    def __init__(self,ncuenta,fecha,descripcion,tMov,importe):
        self.__ncuenta= ncuenta
        self.__fecha = fecha
        self.__descripcion = descripcion
        self.__tipoMovi = tMov
        self.__importe = importe
    def getNcuenta(self):
        return self.__ncuenta
    def getFecha(self):
        return self.__fecha
    def getDescrip(self):
        return self.__descripcion
    def getTipomov(self):
        return self.__tipoMovi
    def getImporte(self):
        return self.__importe
    def __lt__(self,otro):
        return self.__ncuenta > otro.getNcuenta()
    def __str__(self) -> str:
        return f'Nro de cuenta: {self.__ncuenta}  ||  Fecha: {self.__fecha}  ||  Descripción: {self.__descripcion}  ||  Tipo de movimiento: {self.__tipoMovi}  ||  Importe: {self.__importe}\n______________________________________________________________________________________________________________________________________'
