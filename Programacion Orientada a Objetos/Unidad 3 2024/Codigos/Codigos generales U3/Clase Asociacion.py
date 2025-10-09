class RegistroCivil:
    __denominacion: str
    __domicilio: str
    __actas: list
    # Variables de clase
    __actaActual=100
    __libroActual=5
    
    def __init__(self, denominacion, domicilio) -> None:
        # Constructor de la clase RegistroCivil
        # Inicializa los atributos de la instancia
        self.__denominacion = denominacion
        self.__domicilio = domicilio
        self.__actas = []

    # Métodos de clase
    @classmethod
    def getActaActual(cls):
        # Método de clase que incrementa y devuelve el número de acta actual
        cls.__actaActual += 1
        return cls.__actaActual

    @classmethod
    def getLibroActual(cls):
        # Método de clase que devuelve el número de libro actual
        return cls.__libroActual

    def inscribirPersona(self, persona, fecha):
        # Método para inscribir una persona y crear un acta de nacimiento
        numeroActa = self.getActaActual()
        libro = self.getLibroActual()
        acta = ActaNacimiento(numeroActa, libro, fecha, persona, self)
        self.__actas.append(acta)

    def mostrarActas(self):
        # Método para mostrar todas las actas inscritas en el registro civil
        for acta in self.__actas:
            print(acta)


class Persona:
    __dni: int
    __apellido: str
    __nombre: str
    
    def __init__(self, dni, nombre, apellido) -> None:
        # Constructor de la clase Persona
        # Inicializa los atributos de la instancia
        self.__dni = dni
        self.__nombre = nombre
        self.__apellido = apellido

    def __str__(self) -> str:
        # Método para representar la instancia como una cadena de texto
        cadena = 'DNI: ' + str(self.__dni) + '\n'
        cadena += 'Apellido: ' + self.__apellido + ', Nombre: ' + self.__nombre + '\n'
        return cadena


class ActaNacimiento:
    __fechaInscripcion: str
    __numeroLibro: int
    __numeroActa: int
    __persona: object
    __registroCivil: object
    
    def __init__(self, nroActa, nroLibro, fecha, persona, registrocivil) -> None:
        # Constructor de la clase ActaNacimiento
        # Inicializa los atributos de la instancia
        self.__numeroActa = nroActa
        self.__numeroLibro = nroLibro
        self.__fechaInscripcion = fecha
        self.__persona = persona
        self.__registroCivil = registrocivil

    def __str__(self) -> str:
        # Método para representar la instancia como una cadena de texto
        cadena = 'Fecha de Inscripción: ' + self.__fechaInscripcion + '\n'
        cadena += 'Libro: ' + str(self.__numeroLibro) + ' Acta: ' + str(self.__numeroActa) + '\n'
        cadena += str(self.__persona)
        return cadena


def testClaseAsociacion():
    # Función de prueba para verificar la asociación de las clases
    registro = RegistroCivil('Registro Cuarta Zona', 'Av. Córdoba y Urquiza')
    persona = Persona(20112113, 'Carlos', 'Vargas')
    persona1 = Persona(3444222, 'Anastacia', 'Arboleda')
    # Inscribiendo personas en el registro civil
    registro.inscribirPersona(persona, '28/01/2019')
    registro.inscribirPersona(persona1, '28/01/2019')
    # Mostrando las actas inscritas
    registro.mostrarActas()

# Ejecutar la función de prueba si este archivo es el programa principal
if __name__ == '__main__':
    testClaseAsociacion()
