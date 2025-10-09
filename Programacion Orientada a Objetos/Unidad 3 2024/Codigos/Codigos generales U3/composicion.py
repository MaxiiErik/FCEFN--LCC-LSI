class CuentaCampus:
    # Variables de clase
    __dominio = '@unsj-cuim.edu.ar'  # Dominio de las cuentas del campus
    __idCuenta = 0  # ID de cuenta inicial, se incrementa con cada nueva cuenta

    # Variables de instancia
    __idUsuario: int  # ID único de usuario
    __nombreUsuario: str  # Nombre de usuario (email)
    __clave: str  # Clave de la cuenta

    # Métodos de clase
    @classmethod
    def getDominio(cls):
        # Devuelve el dominio de las cuentas del campus
        return cls.__dominio

    @classmethod
    def getIdCuenta(cls):
        # Devuelve el ID actual de cuenta y lo incrementa para la próxima cuenta
        idCuentaActual = cls.__idCuenta
        cls.__idCuenta += 1  # Incrementar el ID de cuenta para el próximo usuario
        return idCuentaActual

    # Métodos de instancia
    def __init__(self, idUsuario, nombreUsuario, clave) -> None:
        # Constructor que inicializa los atributos de instancia
        self.__idUsuario = idUsuario
        self.__nombreUsuario = nombreUsuario
        self.__clave = clave

    def __str__(self) -> str:
        # Método para mostrar la información de la cuenta
        return f"Usuario: {self.__nombreUsuario}\nClave: {self.__clave}"

    def cambiarClave(self, nuevaClave):
        # Método para cambiar la clave de la cuenta
        self.__clave = nuevaClave


class Profesor:
    __dni: int  # Documento de identidad del profesor
    __apellido: str  # Apellido del profesor
    __nombre: str  # Nombre del profesor
    __cuentaCampus: object  # Objeto de la cuenta del campus asociada al profesor

    def __init__(self, dni, apellido, nombre) -> None:
        # Constructor que inicializa los atributos del profesor
        self.__dni = dni
        self.__apellido = apellido
        self.__nombre = nombre
        idCuenta = CuentaCampus.getIdCuenta()  # Obtener un ID de cuenta único
        dominio = CuentaCampus.getDominio()  # Obtener el dominio de la cuenta
        usuario = nombre.lower() + apellido.lower() + dominio  # Crear el nombre de usuario en minúsculas
        self.__cuentaCampus = CuentaCampus(idCuenta, usuario, dni)  # Crear la cuenta del campus


    def __del__(self):
        # Destructor que borra la cuenta del campus cuando se borra el profesor
        print("Borrando cuenta de usuario...")
        del self.__cuentaCampus

    def __str__(self) -> str:
        # Método para mostrar la información del profesor y su cuenta
        return f"Profesor: \nApellido y Nombre: {self.__apellido} {self.__nombre}\nCuenta: {self.__cuentaCampus}"
    

# Función de prueba para crear y borrar un objeto Profesor
def testComposicion():
    
    # Crear un objeto Profesor
    profe = Profesor(44916219, 'Alcalá', 'Maximiliano')
    # Crear un objeto Profesor 2
    
    profe2=Profesor(12345678,'Jairo','Acuña')
    
    # Imprimir la información del profesor
    print(profe)
    print(profe2)
    
    # Borrar el objeto Profesor, lo que llama al destructor y borra la cuenta del campus
    del profe
    
'holi y uwu'    

# Ejecutar la función de prueba si el script se ejecuta directamente
if __name__ == '__main__':
    testComposicion()


