class Persona():
    # Atributos privados de la clase Persona
    __dni: int
    __apellido: str
    __nombre: str

    # Constructor de la clase Persona
    def __init__(self, dni, apellido, nombre, codigoCargo=0, agrupamiento=0, catedra='', sueldo=0.0, fechaIngreso='', promedio=0.0, carrera=''):
        self.__dni = dni
        self.__apellido = apellido
        self.__nombre = nombre

    # Método para mostrar los datos de la persona
    def mostrarDatos(self):
        print('Datos Persona')
        print(f"\tDNI: {self.__dni}\n\tApellido: {self.__apellido}\n\tNombre: {self.__nombre}")

# Clase Docente que hereda de Persona
class Docente(Persona):
    # Atributos privados de la clase Docente
    __codigoCargo: str
    __agrupamiento: int
    __catedra: str
    __sueldo: float

    # Constructor de la clase Docente
    def __init__(self, dni, apellido, nombre, fechaIngreso, promedio, carrera, codigoCargo, agrupamiento, catedra, sueldo):
        # Llama al constructor de la clase Persona
        super().__init__(dni, apellido, nombre, codigoCargo, agrupamiento, catedra, sueldo, fechaIngreso, promedio, carrera)
        self.__codigoCargo = codigoCargo
        self.__agrupamiento = agrupamiento
        self.__catedra = catedra
        self.__sueldo = sueldo

    # Método para mostrar los datos del docente
    def mostrarDatos(self):
        super().mostrarDatos()
        print("Datos del Docente:")
        print(f"\tCodigo cargo: {self.__codigoCargo}\n\tAgrupamiento: {self.__agrupamiento}\n\tCatedra: {self.__catedra}\n\tSueldo: {self.__sueldo}")

# Clase Alumno que hereda de Persona
class Alumno(Persona):
    # Atributos privados de la clase Alumno
    __fechaIngreso: str
    __promedio: float
    __carrera: str

    # Constructor de la clase Alumno
    def __init__(self, dni, apellido, nombre, codigoCargo=0, agrupamiento=0, catedra='', sueldo=0, fechaIngreso='', promedio=0, carrera=''):
        # Llama al constructor de la clase Persona
        super().__init__(dni, apellido, nombre, codigoCargo, agrupamiento, catedra, sueldo, fechaIngreso, promedio, carrera)
        self.__fechaIngreso = fechaIngreso
        self.__promedio = promedio
        self.__carrera = carrera

    # Método para mostrar los datos del alumno
    def mostrarDatos(self):
        super().mostrarDatos()
        print("Datos del Alumno:")
        print(f"\tCarrera: {self.__carrera}\n\tFecha de Ingreso: {self.__fechaIngreso}\n\tPromedio: {self.__promedio}")

# Clase Ayudante que hereda de Docente y Alumno (herencia múltiple)
class Ayudante(Docente, Alumno):
    # Atributos privados de la clase Ayudante
    __concepto: str
    __horasLIA: int

    # Constructor de la clase Ayudante
    def __init__(self, dni, apellido, nombre, fechaIngreso, promedio, carrera, codigoCargo, agrupamiento, catedra, sueldo, concepto, horasLIA=0):
        # Llama al constructor de Docente y Alumno
        super().__init__(dni, apellido, nombre, fechaIngreso, promedio, carrera, codigoCargo, agrupamiento, catedra, sueldo)
        self.__concepto = concepto
        self.__horasLIA = horasLIA

    # Método para mostrar los datos del ayudante
    def mostrarDatos(self):
        super().mostrarDatos()
        print("Datos Ayudante:")
        print(f"\tHoras LIA: {self.__horasLIA}\n\tConcepto: {self.__concepto}")

# Función de prueba para la herencia múltiple
def testHerenciaMultiple():
    # Crear un objeto Ayudante con datos de prueba
    ayudante = Ayudante(
        dni=12345678,
        apellido='Acuña',
        nombre='Jairo',
        fechaIngreso='03/06/2002',
        promedio=7.62,
        carrera='Ingeniería',
        codigoCargo='AY1',
        agrupamiento=2,
        catedra='Matemáticas',
        sueldo=200,
        concepto='Aprobado',
        horasLIA=10
    )
    # Llamar al método mostrarDatos para imprimir toda la información del ayudante
    ayudante.mostrarDatos()


"""def testHerenciaMultiple1():
    print('MRO de la clase Ayudante: ',Ayudante.mro())
    ayudante = Ayudante(41223444, 'Juarez', 'Roberto', '10/03/2020',9.65, 'LSI', 3211, 90,'POO',2500,'Sobresaliente',5)
    ayudante.mostrarDatos()"""

# Bloque principal: ejecuta la función de prueba si el script se ejecuta directamente
if __name__ == '__main__':
    testHerenciaMultiple()
    """testHerenciaMultiple1()"""
