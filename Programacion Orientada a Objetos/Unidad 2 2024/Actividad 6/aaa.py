class Persona:
    #Variables de clase
    __dni:int
    __nombre:str
    __apellido:str="Figueroa"
    def __init__(self,dni,nombre) -> None:
        #Variables de instancia
        self.__dni=dni
        self.__nombre=nombre
    #Metodos de instancia
    def getNombre(self):
        return self.__nombre
    def getApellido(self):
        return self.__apellido
    def getDni(self):
        return self.__dni
    def setApellido2(self,nuevo):
        self.__apellido=nuevo
    #Metodos de clase
    @classmethod
    def setApellido(cls,nuevo):
        cls.__apellido=nuevo
        
if __name__=='__main__':
    a=Persona(4545,"Juan")
    b=Persona(454545,"Maria")
    Persona.setApellido("Lopez")
    print(f"{b.getNombre()} {b.getApellido()} {b.getDni()}")
    print(f"{a.getNombre()} {a.getApellido()} {a.getDni()}")
    
    