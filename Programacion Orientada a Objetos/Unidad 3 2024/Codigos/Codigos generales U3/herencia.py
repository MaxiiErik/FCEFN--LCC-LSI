import math

"""Generalizacion: consiste en factorizar los elementos comunes
(atributos, métodos y restricciones) de un conjunto de clases en una clase más general llamada superclase."""

"""La especialización permite capturar las particularidades de un conjunto de objetos no discriminadas por las clases ya identificadas."""

# Clase que representa un Círculo
class Circulo:
    __radio: float  # Atributo privado que almacena el radio del círculo

    # Constructor de la clase Circulo
    def __init__(self, radio) -> None:
        self.__radio = radio  # Inicializa el radio del círculo

    # Método para calcular la superficie del círculo
    def superficie(self):
        return math.pi * self.__radio ** 2  # Área del círculo: π * radio^2

    # Método para obtener el radio del círculo
    def getRadio(self):
        return self.__radio

    # Método para listar las propiedades del círculo
    def listar(self):
        print("Circulo")
        print(f"El radio es: {self.__radio}\nSuperficie: {self.superficie()}")
        

# Clase que representa un Cilindro, hereda de Circulo
class Cilindro(Circulo):
    __altura: float  # Atributo privado que almacena la altura del cilindro

    # Constructor de la clase Cilindro
    def __init__(self, radio, altura) -> None:
        super().__init__(radio)  # Llama al constructor de la clase base (Circulo)
        self.__altura = altura  # Inicializa la altura del cilindro

    # Método para calcular la superficie del cilindro
    def superficie(self):
        # Superficie lateral del cilindro: 2π * radio * altura
        superficieLateral = math.pi * 2 * self.getRadio() * self.__altura
        # Superficie total de los dos círculos de las bases
        superficieCirculo = super().superficie()  # Área de una base
        return superficieLateral + 2 * superficieCirculo  # Superficie total del cilindro

    # Método para listar las propiedades del cilindro
    def listar(self):
        print("Cilindro")
        print(f"Radio: {self.getRadio()}\nAltura: {self.__altura}\nSuperficie: {self.superficie()}")

# Función de prueba para Circulo y Cilindro
def testCirculoCilindro():
    circulo = Circulo(3)  # Crear un objeto Circulo con radio 3
    cilindro = Cilindro(5, 7)  # Crear un objeto Cilindro con radio 5 y altura 7
    circulo.listar()  # Listar las propiedades del círculo
    cilindro.listar()  # Listar las propiedades del cilindro

# Bloque principal: ejecuta la función de prueba si el script se ejecuta directamente
if __name__ == '__main__':
    testCirculoCilindro()



