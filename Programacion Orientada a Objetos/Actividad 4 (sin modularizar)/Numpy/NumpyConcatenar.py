import numpy as np
#Se crea la clase "ejemplo"
class ejemplo:
    def __init__(self, datos):
        self.datos = np.array(datos)
        
    def concatenar_matrices(self, otra_matriz, eje=0):
        #Esta función concatena dos matrices a lo largo de un eje específico.
        if eje == 0:
            datos_concatenados = np.concatenate((self.datos, otra_matriz.datos), axis=0)
            
        return ejemplo(datos_concatenados)

#Ejemplo
if __name__ == '__main__':
    #Se crean dos matrices como objeto de la clase "ejemplo"
    datos_M1 = [['Nombre:','Maxi','DNI:',123456789], ['Nombre:','Cayetano','DNI:',987654321]]
    datos_M2 = [['Nombre:', 'Juliana','DNI:',789456123], ['Nombre:', 'Lucas','DNI:',456789123]]
    matriz_1 = ejemplo(datos_M1)
    matriz_2 = ejemplo(datos_M2)

    #Se llama a la función "concatenar_matrices" y se pasa como parametro, la matriz a concatenar y el eje.
    matrizEje0 = matriz_1.concatenar_matrices(matriz_2, eje=0)
    print("Matriz concatenada a lo largo del eje 0:")
    print(matrizEje0.datos)
