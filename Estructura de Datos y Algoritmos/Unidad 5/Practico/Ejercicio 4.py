import numpy as np
import random

class hashing:
    __matriz:int
    __arreglo:np.array
    __buckets:int
    __m:int
    __overflow:int
    def __init__ (self, claves, tam_bucket=5):
        self.__buckets = tam_bucket
        self.__m = int((claves / self.__buckets) * 1.2)  # Área primaria + 20%
        self.__overflow = int(claves / self.__buckets)   # Área primaria
        self.__matriz = np.zeros((self.__m, self.__buckets), dtype=int) - 1  # Inicializa buckets como vacíos (-1)
        self.__arreglo = np.zeros(self.__m, dtype=int)  # Contador de elementos en cada fila

    def metodo_extraccion(self, clave):
        # Extrae los primeros dos dígitos de la clave
        clave_str = str(clave)
        return int(clave_str[:2]) % self.__overflow
    
    def carga(self, clave):
        x = self.metodo_extraccion(clave)
        if self.__arreglo[x] < self.__buckets:
            self.__matriz[x, int(self.__arreglo[x])] = clave
            self.__arreglo[x] += 1
        else:
            # Overflow
            aux = self.__overflow
            while aux < self.__m and self.__arreglo[aux] == self.__buckets:
                aux += 1
            if aux < self.__m:
                self.__matriz[aux, int(self.__arreglo[aux])] = clave
                self.__arreglo[aux] += 1
            else:
                print("Overflow lleno, no se puede insertar la clave:", clave)

    def calcular_estadisticas(self):
        # Buckets desbordados: aquellos con todas las posiciones ocupadas
        buckets_desbordados = sum(1 for ocupacion in self.__arreglo if ocupacion == self.__buckets)
        
        # Buckets subocupados: aquellos con menos de un tercio de posiciones ocupadas
        umbral_subocupado = self.__buckets / 3
        buckets_subocupados = sum(1 for ocupacion in self.__arreglo if ocupacion < umbral_subocupado)
        
        print(f"Cantidad de buckets desbordados: {buckets_desbordados}")
        print(f"Cantidad de buckets subocupados: {buckets_subocupados}")

    def mostrar(self):
        print("Matriz de buckets:")
        print(self.__matriz)
        print("Ocupación en cada fila:", self.__arreglo)

    def buscar(self, clave):
        x = self.metodo_extraccion(clave)
        i = 0
        while i < self.__buckets and self.__matriz[x, i] != clave:
            i += 1
        if i < self.__buckets and self.__matriz[x, i] == clave:
            print(f"Clave encontrada en el bucket {x}, columna {i}")
        else:
            # Buscar en overflow
            aux = self.__overflow
            while aux < self.__m:
                i = 0
                while i < self.__buckets and self.__matriz[aux, i] != clave:
                    i += 1
                if i < self.__buckets and self.__matriz[aux, i] == clave:
                    print(f"Clave encontrada en overflow en el bucket {aux}, columna {i}")
                    return
                aux += 1
            print("Clave no encontrada.")

if __name__ == '__main__':
    h = hashing(1000)  # Crea la tabla con 1000 claves esperadas

    # Carga 1000 claves aleatorias
    for _ in range(1000):
        clave = random.randint(1000, 9999)  # Claves de 4 dígitos
        h.carga(clave)

    # Mostrar tabla y estadísticas
    h.mostrar()
    h.calcular_estadisticas()
