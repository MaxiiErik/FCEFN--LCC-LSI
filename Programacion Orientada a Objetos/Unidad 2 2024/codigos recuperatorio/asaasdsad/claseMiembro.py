class Miembro:
    __idmiembro:int 
    __apellidoynom:str
    __correo:str
    def __init__(self,idmiembro,ayn,correo) -> None:
        self.__idmiembro=idmiembro
        self.__apellidoynom=ayn      
        self.__correo=correo
    def getId(self):
        return self.__idmiembro
    def getApellidoyN(self):
        return self.__apellidoynom
    def getCorreo(self):
        return self.__correo
    def __str__(self) -> str:
        return f"Id: {self.__idmiembro}| Apellido y nombre: {self.__apellidoynom}| Correo: {self.__correo}"
    