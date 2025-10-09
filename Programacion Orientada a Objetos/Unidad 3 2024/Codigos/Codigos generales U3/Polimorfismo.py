import numpy as np
import math

# Clase Arreglo para almacenar cuerpos geométricos
class Arreglo:
    __dimension: int
    __actual: int
    __cuerpos: object
    
    # Constructor de la clase Arreglo
    def __init__(self, dimension=10):
        self.__cuerpos = np.empty(dimension, dtype=Cuerpo)  # Crear un arreglo de objetos tipo Cuerpo
        self.__dimension = dimension
        self.__actual = 0

    # Método para agregar un cuerpo al arreglo
    def agregarCuerpo(self, unCuerpo):
        self.__cuerpos[self.__actual] = unCuerpo
        self.__actual += 1

    # Método para calcular y mostrar el volumen de los cuerpos almacenados
    def calcularVolumenCuerpos(self):
        for i in range(self.__actual):
            cuerpo = self.__cuerpos[i]
            print(str(cuerpo) + ', Volumen = {0:7.2f}'.format(cuerpo.volumen()))

# Clase base Cuerpo
class Cuerpo:
    __altura: float
    
    # Constructor de la clase Cuerpo
    def __init__(self, altura):
        self.__altura = altura

    # Método para calcular la superficie base (a ser implementado por las subclases)
    def superficieBase(self):
        pass

    # Método para calcular el volumen del cuerpo
    def volumen(self):
        return self.superficieBase() * self.__altura

    # Método para obtener la altura del cuerpo
    def getAltura(self):
        return self.__altura

# Clase ParalelepipedoRectangulo que hereda de Cuerpo
class ParalelepipedoRectangulo(Cuerpo):
    __lado1: float
    __lado2: float

    # Constructor de la clase ParalelepipedoRectangulo
    def __init__(self, altura, lado1, lado2):
        Cuerpo.__init__(self, altura)
        self.__lado1 = lado1
        self.__lado2 = lado2

    # Método para representar el objeto como cadena
    def __str__(self):
        cadena = 'Paralelepípedo Rectángulo, altura = {}, lado a = {}, lado b = {}'.format(self.getAltura(), self.__lado1, self.__lado2)
        return cadena

    # Método para calcular la superficie base del paralelepípedo
    def superficieBase(self):
        return self.__lado1 * self.__lado2

# Clase Cilindro que hereda de Cuerpo
class Cilindro(Cuerpo):
    __radio: float

    # Constructor de la clase Cilindro
    def __init__(self, altura, radio):
        Cuerpo.__init__(self, altura)
        self.__radio = radio

    # Método para representar el objeto como cadena
    def __str__(self):
        cadena = 'Cilindro, altura = {}, radio = {}'.format(self.getAltura(), self.__radio)
        return cadena

    # Método para calcular la superficie base del cilindro
    def superficieBase(self):
        return math.pi * self.__radio**2

# Función de prueba para demostrar el polimorfismo
def testPolimorfismo():
    arreglo = Arreglo()
    
    # Crear y agregar un ParalelepipedoRectangulo
    p = ParalelepipedoRectangulo(3, 5, 4)
    arreglo.agregarCuerpo(p)
    
    # Crear y agregar un Cilindro
    c = Cilindro(5, 6)
    arreglo.agregarCuerpo(c)
    
    # Crear y agregar otro ParalelepipedoRectangulo
    p = ParalelepipedoRectangulo(11, 6, 4)
    arreglo.agregarCuerpo(p)
    
    # Crear y agregar otro Cilindro
    c = Cilindro(8, 7)
    arreglo.agregarCuerpo(c)
    
    # Calcular y mostrar los volúmenes de los cuerpos
    arreglo.calcularVolumenCuerpos()

# Bloque principal para ejecutar la función de prueba
if __name__ == '__main__':
    testPolimorfismo()
