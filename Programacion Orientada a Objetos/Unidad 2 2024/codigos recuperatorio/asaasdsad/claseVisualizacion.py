class Visualizacion:
    __idmiembro:int
    __idPeli:str
    __fecha:str
    __hora:str
    __minutos:int
    def __init__(self,idMiembro,idPeli,fecha,hora,minutos) -> None:
        self.__idmiembro=idMiembro
        self.__idPeli=idPeli
        self.__fecha=fecha
        self.__hora=hora
        self.__minutos=minutos
        
    def getIdmiem(self):
        return self.__idmiembro
    def getIdPeli(self):
        return self.__idPeli
    def getFecha(self):
        return self.__fecha
    def getHora(self):
        return self.__hora
    def getMinutos(self):
        return self.__minutos
    def __str__(self) -> str:
        return f"Id Miembro: {self.__idmiembro}| Id pelicula: {self.__idPeli}| Fecha: {self.__fecha}| Hora: {self.__hora}| Minutos: {self.__minutos}"
    def __eq__ (self,other):
        return self.getIdmiem() == other.getIdmiem() and self.getFecha() == other.getFecha() and self.getHora() == other.getHora()
    