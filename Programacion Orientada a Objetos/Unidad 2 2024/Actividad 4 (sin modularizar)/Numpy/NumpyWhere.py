import numpy as np

class Alumno:
    def __init__(self, nombre, apellido, edad, dni):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__edad = str(edad)
        self.__dni = dni
        self.__datos = np.array([[self.__nombre, self.__apellido, self.__edad, self.__dni]])
    def condicion(self, condicion):
        resultado = np.where(self.__datos == str(condicion), 1, 0)
        return resultado
if __name__ == '__main__':
    # Se generan las instancias de la clase Alumno
    alumno1 = Alumno("Juan", "Perez", 20, 22111333)
    alumno2 = Alumno("María", "Diaz", 22, 11222333)
    alumno3 = Alumno("Carlos", "Bremmer", 21, 33222111)
    # Se aplica una condición en la edad
    resultado_edad = alumno1.condicion("20")
    # Se aplica una condición en el DNI
    resultado_dni = alumno2.condicion("11222333")
    # Se muestra el resultado en el terminal
    #El resultado mostrado sera en valores binarios, en aquellos lugares donde coincida la condicion, se cambiara a 1, el resto tendra 0
    print("Resultado de aplicar la condición en la edad:", resultado_edad)
    print("Resultado de aplicar la condición en el DNI:", resultado_dni)
