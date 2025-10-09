from claseClienteLocal import ClienteLocal
class ClienteNacional(ClienteLocal):
    __provincia: str
    __localidad: str
    __codPostal: int

    def __init__(self, nombre, apellido, email, contraseña, direccionP, telefono, provincia, localidad, codPostal):
        super().__init__(nombre, apellido, email, contraseña, direccionP, telefono)
        self.__provincia = provincia
        self.__localidad = localidad
        self.__codPostal = codPostal

    def getProvincia(self):
        return self.__provincia

    def getLocalidad(self):
        return self.__localidad

    def getCodPostal(self):
        return self.__codPostal
