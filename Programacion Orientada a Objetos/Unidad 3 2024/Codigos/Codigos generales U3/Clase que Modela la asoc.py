class Medico:
    # Clase que representa a un médico con atributos privados y una lista de prescripciones
    __dni: int
    __matricula: int
    __especialidad: str
    __apellido: str
    __nombre: str
    __prescripciones: list
    
    def __init__(self, dni, matricula, especialidad, apellido, nombre):
        # Constructor de la clase Medico
        # Inicializa los atributos de la instancia
        self.__dni = dni
        self.__matricula = matricula
        self.__especialidad = especialidad
        self.__apellido = apellido
        self.__nombre = nombre
        self.__prescripciones = []

    def addPrescripcion(self, prescripcion):
        # Método para agregar una prescripción a la lista de prescripciones del médico
        self.__prescripciones.append(prescripcion)

    def mostrarPrescripciones(self):
        # Método para mostrar todas las prescripciones del médico
        for prescripcion in self.__prescripciones:
            print(prescripcion)

    def __str__(self):
        # Método para representar la instancia como una cadena de texto
        return (f"DNI: {self.__dni}, Matricula: {self.__matricula}, Especialidad: {self.__especialidad}, Apellido: {self.__apellido}, Nombre: {self.__nombre}")

    
class Paciente:
    # Clase que representa a un paciente con atributos privados y una lista de prescripciones
    __dni: int
    __apellido: str
    __nombre: str
    __prescripciones: list
    
    def __init__(self, dni, apellido, nombre):
        # Constructor de la clase Paciente
        # Inicializa los atributos de la instancia
        self.__dni = dni
        self.__apellido = apellido
        self.__nombre = nombre
        self.__prescripciones = []

    def addPrescripcion(self, prescripcion):
        # Método para agregar una prescripción a la lista de prescripciones del paciente
        self.__prescripciones.append(prescripcion)

    def mostrarPrescripciones(self):
        # Método para mostrar todas las prescripciones del paciente
        for prescripcion in self.__prescripciones:
            print(prescripcion)

    def __str__(self):
        # Método para representar la instancia como una cadena de texto
        return (f"DNI: {self.__dni}, Apellido: {self.__apellido}, Nombre: {self.__nombre}")

        
class Prescripcion:
    # Clase que representa una prescripción con varios atributos incluyendo paciente y médico
    __fecha: str
    __diagnostico: str
    __medicamento: str
    __presentacion: str
    __dosis: str
    __paciente: object
    __medico: object
    
    def __init__(self, fecha, diagnostico, medicacion, presentacion, dosis, medico, paciente):
        # Constructor de la clase Prescripcion
        # Inicializa los atributos de la instancia
        self.__fecha = fecha
        self.__diagnostico = diagnostico
        self.__medicacion = medicacion
        self.__presentacion = presentacion
        self.__dosis = dosis
        self.__medico = medico
        self.__paciente = paciente
        # Asocia la prescripción tanto al médico como al paciente
        self.__medico.addPrescripcion(self)
        self.__paciente.addPrescripcion(self)

    def __str__(self):
        # Método para representar la instancia como una cadena de texto
        return (f"Fecha: {self.__fecha}\nDiagnostico: {self.__diagnostico}\nMedicamento: {self.__medicacion}\nPresentacion: {self.__presentacion}\nDosis: {self.__dosis}\nPaciente: {self.__paciente}\nMedico: {self.__medico}\n ________________")

        
def testClaseModelaAsociacion():
    # Función de prueba para verificar la asociación de las clases
    paciente = Paciente(14555699, 'Vergara', 'Andrea')
    medico = Medico(19327881, 1125, 'Clínica Médica', 'González', 'Jorge')
    # Creando prescripciones y asociándolas a un médico y a un paciente
    prescripcion = Prescripcion('11/01/2020', 'Rinitis', 'Hexaler', '10 comprimidos', '1 por día', medico, paciente)
    prescripcion2 = Prescripcion('29/01/2020', 'Otitis', 'Ciriax Gotas', 'envase 10 ml', '2 gotas cada 8h', medico, paciente)
    # Mostrando todas las prescripciones del médico y del paciente
    medico.mostrarPrescripciones()
    paciente.mostrarPrescripciones()

# Ejecutar la función de prueba si este archivo es el programa principal
if __name__ == '__main__':
    testClaseModelaAsociacion()
