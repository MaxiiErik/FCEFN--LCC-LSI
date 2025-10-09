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

if __name__== "__main__":
    tiemposimulacion= 180
    tiempoatencion= 4
    frecuencia= 3
    clientesatendidos= 0
    clientesnoatendidos= 0
    clientestotales= 0
    tiempo= 0
    tiemporestante= 0
    tiempo_atencion_cliente= 0
    tiempo_llegada=0    
    cola=ColaEnlazada()
    
    
    while tiempo < tiemposimulacion:
        a = random.random()
        if a > 0 and a <= 1 / frecuencia:
            cola.insertar(tiempo)
            clientestotales+=1
            
            
        #el cajero esta dispone y hay clientes en cola
        if tiemporestante==0 and not cola.vacia():
            tiempollegada= cola.suprimir() #atiendo a un cliente
            tiempo_atencion_cliente+= tiempo-tiempollegada
            tiemporestante=tiempoatencion #reinicio el tiempo restante
            clientesatendidos+=1
            
            
        if tiemporestante > 0:
            tiemporestante -=1
        tiempo +=1
        
    while not cola.vacia():
        tiempo_llegada+= cola.suprimir()
        clientesnoatendidos+=1
        
    print(f"La cantidad de clientes sin atender es: {clientesnoatendidos}")
    print(f"El tiempo de llegada de los clientes sin atender es: {tiempo_llegada}")
    print(f"El promedio de atencion de los clientes sin atender es: {tiempo_llegada/clientesnoatendidos}")
    print("=============================================================================")
    print(f"La cantidad de clientes atendidos es: {clientesatendidos}")
    print(f"El tiempo de llegada de los clientes atendidos es: {tiempollegada}")
    print(f"El promedio de atencion de los clientes atendidos es: {tiempollegada/clientesatendidos}")
    print(f"La cantidad de clientes totales es: {clientestotales}")
    
    
