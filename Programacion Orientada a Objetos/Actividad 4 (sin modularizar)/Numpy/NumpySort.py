import numpy as np
class Alumno:
    def __init__(self, nombre, apellido, edad, dni):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__edad = edad
        self.__dni = dni
        self.__datos = np.array([[self.__nombre, self.__apellido, self.__edad, self.__dni]])
    def concatenar(self, other):
        datos_concatenados = np.concatenate((self.__datos, other.__datos), axis=0)
        nuevo_alumno = Alumno("Nombre", "Apellido", 0, 0)
        nuevo_alumno.__datos = datos_concatenados
        return nuevo_alumno
    def obtener_datos(self):
        return self.__datos
    #Se define la función guardartxt utilizando el metodo np.savetxt
    def guardartxt(self,fname="AlumnosConcatenadoss.txt"):
        np.savetxt(fname, self.__datos, fmt='%s', delimiter=',', encoding='utf-8')
if __name__=='__main__':
    # Se generan las instancias de la clase Alumno
    alumno1 = Alumno("Juan", "Perez", 20, 22111333)
    alumno2 = Alumno("María", "Diaz", 22, 11222333)
    alumno3 = Alumno("Carlos", "Bremmer", 21, 33222111)
    # Se concatenan los arreglos NumPy
    alumno_concatenado = alumno1.concatenar(alumno2).concatenar(alumno3)
    print("Alumnos concatenados:")
    print(alumno_concatenado.obtener_datos())
    # Se guarda el resultado como archivo de texto
    alumno_concatenado.guardartxt()
