# Clase que representa a una provincia
class Provincia: 
    __nombre: str
    __cantidadDeHabitantes: int
    __gobernador: object

    # Constructor de la clase Provincia
    def __init__(self, nombre, cantidadDeHabitantes, gobernador=None):
        self.__nombre=nombre
        self.__cantidadDeHabitantes=cantidadDeHabitantes
        self.__gobernador=gobernador

    # Método que devuelve una representación en cadena de caracteres de la provincia
    def __str__(self) -> str:
        return f"Provincia {self.__nombre}\nHabitantes: {self.__cantidadDeHabitantes}\nGobernador: {self.__gobernador}"

    # Método que establece el gobernador de la provincia
    def setGobernador(self,gobernador):
        self.__gobernador=gobernador


# Clase que representa a un gobernador
class Gobernador:
    __dni: int
    __nombreApellido: str
    __provincia: object

    # Constructor de la clase Gobernador
    def __init__(self, dni, nombreApellido,provincia=None):
        self.__dni=dni
        self.__nombreApellido=nombreApellido
        self.__provincia=provincia

    # Método que devuelve una representación en cadena de caracteres del gobernador
    def __str__(self):
        return f"DNI: {self.__dni}, Nombre y Apellido: {self.__nombreApellido}"

    # Método que establece la provincia del gobernador
    def setProvincia(self,provincia):
        self.__provincia=provincia


# Función que prueba la asociación entre las dos clases
def testAsociacion():
    # Se crea una instancia de Provincia
    provincia1=Provincia("Buenos Aires", 15000000,None)
    provincia2=Provincia('Cordoba',15000,None)
    
    # Se crea una instancia de Gobernador y se asocia con la instancia de Provincia
    gobernador1=Gobernador(12345678, "Juan Perez", provincia2)
    gobernador2=Gobernador(13256487,'Pedro Picapiedra',provincia1)
    
    # Se establece la asociación entre la instancia de Provincia y la instancia de Gobernador
    provincia1.setGobernador(gobernador1)
    provincia2.setGobernador(gobernador2)
    
    # Se imprime la representación en cadena de caracteres de la instancia de Provincia
    print(provincia1)
    print(provincia2)
    
    
# Se ejecuta la función testAsociacion() si el módulo se ejecuta como un programa principal
if __name__=='__main__':
    testAsociacion()
    
    
    "Una asociación es una conexión entre dos clases; refleja una conexión que existe en el ámbito de una aplicación."