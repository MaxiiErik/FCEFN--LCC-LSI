import random
import numpy as np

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
            return x
        else:
            return print("La cola está llena.")

    def suprimir(self):
        if self.vacia():
            return print("Pila vacía")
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
                
class Cliente:
    def __init__(self, idd):
        self.tiempo_espera = 0
        self.idd = idd
        self.atendido = False

    def marcar_atendido(self):
        self.atendido = True

    def aumentar_tiempo_espera(self):
        self.tiempo_espera += 1


class Banco:
    def __init__(self, tiempo_simulacion):
        self.tiempo_simulacion = tiempo_simulacion
        self.num_cliente = 1
        self.cant_atendidos = 0
        self.cant_NOatendidos = 0
        self.tiempo_espera_atendidos = 0
        self.tiempo_espera_Noatendidos = 0
        self.max_espera = 0
        # Inicializar colas secuenciales con capacidades específicas
        self.cajeros = [Cola(5), Cola(3), Cola(4)]
        self.tiempos_cajeros = [5, 3, 4]  # Tiempo de atención de cada cajero
        self.tiempos_restantes = [0, 0, 0]  # Tiempo restante para cada cajero

    def asignar_cajero(self, cliente):
        # Buscar el cajero menos ocupado o elegir uno al azar si todos están iguales
        min_cajero = None
        min_clientes = float('inf')

        for i, cajero in enumerate(self.cajeros):
            if cajero._Cola__cantidad < min_clientes:
                min_clientes = cajero._Cola__cantidad
                min_cajero = i

        # Asignar cliente al cajero con menor carga
        self.cajeros[min_cajero].insertar(cliente)

    def atender(self, cajero_idx):
        cajero = self.cajeros[cajero_idx]

        if not cajero.vacia():
            # Procesar tiempo restante para el cajero
            if self.tiempos_restantes[cajero_idx] > 0:
                self.tiempos_restantes[cajero_idx] -= 1
            else:
                # Atender cliente
                cliente = cajero.suprimir()
                self.tiempo_espera_atendidos += cliente.tiempo_espera
                self.cant_atendidos += 1
                self.tiempos_restantes[cajero_idx] = self.tiempos_cajeros[cajero_idx] - 1  # Resetear tiempo

            # Aumentar tiempo de espera para los demás clientes
            for i in range(cajero._Cola__cantidad):
                pos = (cajero._Cola__primero + i) % cajero._Cola__maximo
                cliente = cajero._Cola__items[pos]
                cliente.aumentar_tiempo_espera()

    def simulacion_banco(self):
        tiempo_actual = 0
        while tiempo_actual < self.tiempo_simulacion:
            # Llegada de nuevos clientes cada 2 unidades de tiempo
            if tiempo_actual % 2 == 0:
                cliente1 = Cliente(self.num_cliente)
                self.num_cliente += 1
                cliente2 = Cliente(self.num_cliente)
                self.num_cliente += 1

                self.asignar_cajero(cliente1)
                self.asignar_cajero(cliente2)

            # Atender en cada cajero
            for i in range(len(self.cajeros)):
                self.atender(i)

            tiempo_actual += 1

        # Calcular estadísticas finales
        for cajero in self.cajeros:
            for i in range(cajero._Cola__cantidad):
                pos = (cajero._Cola__primero + i) % cajero._Cola__maximo
                cliente = cajero._Cola__items[pos]
                self.cant_NOatendidos += 1
                self.tiempo_espera_Noatendidos += cliente.tiempo_espera
                self.max_espera = max(self.max_espera, cliente.tiempo_espera)

    def informar(self):
        print(f"Tiempo de espera máximo: {self.max_espera}")
        print(f"Clientes atendidos: {self.cant_atendidos}")
        print(f"Clientes no atendidos: {self.cant_NOatendidos}")
        print(f"Promedio espera atendidos: {self.tiempo_espera_atendidos / max(1, self.cant_atendidos):.2f}")
        print(f"Promedio espera no atendidos: {self.tiempo_espera_Noatendidos / max(1, self.cant_NOatendidos):.2f}")


# Ejecución del simulador
if __name__ == "__main__":
    banco = Banco(20)  # Simular por 20 unidades de tiempo
    banco.simulacion_banco()
    banco.informar()
