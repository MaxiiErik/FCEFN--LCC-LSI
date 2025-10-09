import random
class Nodo:
    def __init__(self, dato):
        self.__dato = dato
        self.__siguiente = None

    def set_siguiente(self, sig):
        self.__siguiente = sig

    def get_siguiente(self):
        return self.__siguiente

    def get_dato(self):
        return self.__dato


class Cola:
    def __init__(self, tiempo_atencion):
        self.__primero = None
        self.__ultimo = None
        self.__cantidad = 0
        self.tiempo = tiempo_atencion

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
            return None
        nodo_a_eliminar = self.__primero
        valor = nodo_a_eliminar.get_dato()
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

    def obtener_pr(self):
        return self.__primero

    def obtener_cant(self):
        return self.__cantidad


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
        self.cajeros = [Cola(5), Cola(3), Cola(4)]

    def asignar_cajero(self, cliente):
        indices = [0, 1, 2]
        if all(cajero.vacia() for cajero in self.cajeros):
            self.cajeros[random.choice(indices)].insertar(cliente)
        else:
            cantidades = [cajero.obtener_cant() for cajero in self.cajeros]
            self.cajeros[cantidades.index(min(cantidades))].insertar(cliente)

    def aumentar_espera(self, nodo):
        while nodo is not None:
            nodo.get_dato().aumentar_tiempo_espera()
            nodo = nodo.get_siguiente()

    def atender(self, cajero, i):
        if cajero.vacia():
            return
        primero = cajero.obtener_pr()
        self.aumentar_espera(primero.get_siguiente())
        if cajero.tiempo > 0:
            cajero.tiempo -= 1
        else:
            cliente = primero.get_dato()
            cliente.marcar_atendido()
            self.tiempo_espera_atendidos += cliente.tiempo_espera
            print(f"Cliente {cliente.idd} atendido")
            cajero.suprimir()
            cajero.tiempo = [5, 3, 4][i]
            self.cant_atendidos += 1

    def contar(self, nodo):
        while nodo is not None:
            cliente = nodo.get_dato()
            if not cliente.atendido:
                self.cant_NOatendidos += 1
                self.tiempo_espera_Noatendidos += cliente.tiempo_espera
                self.max_espera = max(self.max_espera, cliente.tiempo_espera)
            nodo = nodo.get_siguiente()

    def simulacion_banco(self):
        tiempo_actual = 0
        while tiempo_actual < self.tiempo_simulacion:
            if tiempo_actual % 2 == 0:
                cliente1 = Cliente(self.num_cliente)
                self.num_cliente += 1
                cliente2 = Cliente(self.num_cliente)
                self.num_cliente += 1
                self.asignar_cajero(cliente1)
                self.asignar_cajero(cliente2)
            for i in range(3):
                self.atender(self.cajeros[i], i)
            tiempo_actual += 1
        for cajero in self.cajeros:
            self.contar(cajero.obtener_pr())

    def informar(self):
        print(f"""Tiempo de espera máximo de los clientes: {self.max_espera}
Cantidad de clientes atendidos: {self.cant_atendidos}
Cantidad de clientes no atendidos: {self.cant_NOatendidos}
Promedio de espera (atendidos): {self.tiempo_espera_atendidos / self.cant_atendidos if self.cant_atendidos > 0 else 0:.2f}
Promedio de espera (no atendidos): {self.tiempo_espera_Noatendidos / self.cant_NOatendidos if self.cant_NOatendidos > 0 else 0:.2f}
Cantidad total de clientes generados: {self.num_cliente - 1}
""")


if __name__ == "__main__":
    banco = Banco(19)
    banco.simulacion_banco()
    banco.informar()
