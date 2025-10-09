import random

class Nodo:
    __dato: None
    __siguiente: None
    def __init__(self, dato):
        self.__dato = dato
        self.__siguiente = None
        
    def set_siguiente(self, sig):
        self.__siguiente = sig
        
    def get_siguiente(self):
        return self.__siguiente
    
    def get_dato(self):
        return self.__dato
    

class ColaEnlazada:
    __primero: object
    __ultimo:object
    __cantidad: int
    
    def __init__(self):
        self.__primero = None
        self.__ultimo = None
        self.__cantidad = 0

    def vacia(self):
        return self.__cantidad == 0
    
    def insertar(self, x):
        nuevo_nodo = Nodo(x)
        if self.__ultimo is None:
            self.__primero = nuevo_nodo
        else:
            self.__ultimo.set_siguiente(nuevo_nodo)
        self.__ultimo = nuevo_nodo
        self.__cantidad += 1

    def suprimir(self):
        if self.vacia():
            print('Cola vacía')
            return None
        else:
            nodo_a_eliminar = self.__primero
            valor = self.__primero.get_dato()
            self.__primero = self.__primero.get_siguiente()
            self.__cantidad -= 1
            if self.__primero is None:
                self.__ultimo = None
            del nodo_a_eliminar
            return valor
    
    def recorrer(self):
        actual = self.__primero
        while actual is not None:
            print(actual.get_dato())
            actual = actual.get_siguiente()
            
            

if __name__ == "__main__":
    impresora = ColaEnlazada()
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