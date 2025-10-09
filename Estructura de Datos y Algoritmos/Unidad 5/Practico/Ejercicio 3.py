import random
import numpy as np

# Definimos la clase tabla_hash con encadenamiento
class tabla_hash_encadenada:
    def __init__(self, N=50):
        self.__M = int(N / 0.7)  # Tamaño de la tabla con factor de carga ajustado
        self.__tabla = [[] for _ in range(self.__M)]  # Lista de listas para encadenamiento

    # Método de plegado
    def met_plegado(self, clave):
        clave_str = str(clave)
        mitad = len(clave_str) // 2
        parte1 = int(clave_str[:mitad])
        parte2 = int(clave_str[mitad:])
        return (parte1 + parte2) % self.__M

    # Insertar clave utilizando el método de plegado
    def insertar(self, clave):
        direccion = self.met_plegado(clave)
        self.__tabla[direccion].append(clave)

    # Calcula estadísticas de listas de sinónimos
    def calcular_estadisticas(self):
        # Longitud de cada lista de sinónimos
        longitudes = [len(lista) for lista in self.__tabla]
        
        # Promedio de las longitudes
        promedio = sum(longitudes) / len(longitudes)
        
        # Cuenta de listas que tienen una longitud dentro de +/-3 unidades del promedio
        listas_en_rango = sum(1 for longitud in longitudes if abs(longitud - promedio) <= 3)
        
        print(f"Promedio de longitud de listas de sinónimos: {promedio:.2f}")
        print(f"Cantidad de listas con longitud dentro de +/-3 del promedio: {listas_en_rango}")
        print("Longitudes de cada lista de sinónimos:", longitudes)

# Ejecución del código
if __name__ == "__main__":
    tabla = tabla_hash_encadenada()

    # Insertar 1000 claves numéricas aleatorias
    for _ in range(1000):
        clave = random.randint(100000, 999999)  # Claves numéricas de 6 dígitos
        tabla.insertar(clave)

    # Calcular y mostrar estadísticas
    tabla.calcular_estadisticas()
