class ClienteLocal:
    __nombre: str
    __apellido: str
    __email: str
    __contraseña: str
    __direccionpostal: str
    __telefono: int
    def __init__(self,nombre,apellido,email,contraseña,direccionP,telefono):
        self.__nombre=nombre
        self.__apellido=apellido
        self.__email=email
        self.__contraseña=contraseña
        self.__direccionpostal=direccionP
        self.__telefono=telefono
    def getNombre(self):
        return self.__nombre
    def getApellido(self):
        return self.__apellido
    def getEmail(self):
        return self.__email
    def getContraseña(self):
        return self.__contraseña
    def getDireccion(self):
        return self.__direccionpostal
    def getTelefono(self):
        return self.__telefono
        