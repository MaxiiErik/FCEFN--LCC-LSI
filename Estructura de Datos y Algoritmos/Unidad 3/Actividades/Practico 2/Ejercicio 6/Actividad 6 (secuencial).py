import numpy as np
import random

class Cola:
    __maximo: int
    __primero: int
    __cantidad: int
    __ultimo: int
    __items: np.ndarray

    def __init__(self, maximo=0):
        self.__maximo = maximo
        self.__primero = 0
        self.__ultimo = 0
        self.__cantidad = 0
        self.__items = np.empty(self.__maximo, dtype=object)

    def vacia(self):
        return self.__cantidad == 0

    def insertar(self, x):
        if self.__cantidad < self.__maximo:
            self.__items[self.__ultimo] = x
            self.__ultimo = (self.__ultimo + 1) % self.__maximo
            self.__cantidad += 1
        else:
            print("La cola está llena.")
            return None  # Devuelve None cuando no puede insertar el trabajo.

    def suprimir(self):
        if self.vacia():
            print("La cola está vacía.")
            return None
        else:
            x = self.__items[self.__primero]
            self.__primero = (self.__primero + 1) % self.__maximo
            self.__cantidad -= 1
            return x

    def recorrer(self):
        if not self.vacia():
            i = self.__primero
            for _ in range(self.__cantidad):
                print(self.__items[i])
                i = (i + 1) % self.__maximo
        

if __name__ == "__main__":
    impresora = Cola(50)
    tiempoTotal = 60  # en minutos
    frecuencia = 5
    i = 0
    procesamiento = 5 
    trabajos_no_atendidos = 0
    trabajos_atendidos = 0
    trabajos_ingresados = 0
    tiempo_atendido_total = 0
    tiempo_no_atendido_total = 0

    while i < tiempoTotal:
        a = random.random()
        if a > 0 and a <= 1 / frecuencia:
            nuevo_trabajo = random.randint(1, 10)
            impresora.insertar(nuevo_trabajo)
            trabajos_ingresados += 1
            
        if procesamiento == 0:
            if not impresora.vacia():
                proceso = impresora.suprimir()
                tiempo_atendido_total += proceso
                trabajo_restante = proceso - 5
                if trabajo_restante > 0:
                    impresora.insertar(trabajo_restante)
                else:
                    trabajos_atendidos += 1
                procesamiento = 5
        else:
            procesamiento -= 1
        i += 1

    # Contar los trabajos restantes en la cola
    while not impresora.vacia():
        trabajo_no_atendido = impresora.suprimir()
        trabajos_no_atendidos += 1
        tiempo_no_atendido_total += trabajo_no_atendido

    # Calcular promedios
    if trabajos_atendidos > 0:
        promedio_atendidos = tiempo_atendido_total / trabajos_atendidos
    else:
        promedio_atendidos = 0

    if trabajos_no_atendidos > 0:
        promedio_no_atendidos = tiempo_no_atendido_total / trabajos_no_atendidos
    else:
        promedio_no_atendidos = 0

    # Resultados
    print("Trabajos ingresados:", trabajos_ingresados)
    print("Trabajos atendidos:", trabajos_atendidos)
    print("Trabajos no atendidos:", trabajos_no_atendidos)
    print("Tiempo promedio de trabajos atendidos:", promedio_atendidos)
    print("Tiempo promedio de trabajos no atendidos:", promedio_no_atendidos)