import numpy as np

class Alumno:
    def __init__(self, nombre, apellido, edad, dni):
        self.__nombre = nombre
        self.__apellido= apellido
        self.__edad = edad
        self.__dni=dni
        self.__datos = np.array([[self.__nombre, self.__apellido, self.__edad,self.__dni]])
        #Se define como una matriz bidimensional asi es posible mostrar la concatenación a través del eje 0, es decir, de manera vertical

    def concatenar(self, other):
        datos_concatenados = np.concatenate((self.__datos, other.__datos), axis=0)
        #Se crea un nuevo objeto para almacenar los datos de la concatenacion
        nuevo_alumno = Alumno("Nombre","Apellido", 0, 0)
        #Se asignan los datos de nuevo_alumno al objeto Alumno
        nuevo_alumno.__datos = datos_concatenados
        return nuevo_alumno

    def obtener_datos(self):
        return self.__datos
    
if __name__=='__main__':
    # Se generan las instancias de la clase Alumno
    alumno1 = Alumno("Juan", "Perez", 20,22111333)
    alumno2 = Alumno("María", "Diaz", 22,11222333)
    alumno3 = Alumno("Carlos", "Bremmer", 21,33222111)
    #Se invoca a la funcion concatenar 
    alumno_concatenado = alumno1.concatenar(alumno2).concatenar(alumno3)
    
    #Se Muestran los alumnos concatenados
    print("Alumnos concatenados:")
    print(alumno_concatenado.obtener_datos())
