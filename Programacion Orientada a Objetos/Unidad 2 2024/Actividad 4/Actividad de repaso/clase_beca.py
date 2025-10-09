class Beca:
    #Varibles de clase
    __idBeca= int
    __tipo= str #Las becas deben ser de este tipo:("Fotocopia, Transporte, Ayuda Económica, Residencia, Guardería y Jardín, Investigación")
    __importe= float
    
    def __init__(self,beca,tipo,importe):
        self.__idBeca=beca
        self.__tipo=tipo
        self.__importe=importe
    def __str__(self) -> str:
        return(f"Id:{self.__idBeca}\nTipo:{self.__tipo}\nImporte:${self.__importe}\n---------------------")
    def get_idbeca(self):
        return self.__idBeca
    def get_tipo(self):
        return self.__tipo
    def get_importe(self):
        return self.__importe