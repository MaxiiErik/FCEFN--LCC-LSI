from claseClienteLocal import ClienteLocal
from claseClienteNacional import ClienteNacional
from nodo import Nodo
class Coleccion:
    __comienzo: Nodo

    def __init__(self):
        self.__comienzo=None

    def agregarCliente(self, cliente):
        nodo = Nodo(cliente)
        if self.__comienzo is None:
            self.__comienzo = nodo
        else:
            actual = self.__comienzo
            while actual.getsiguiente() is not None:
                actual = actual.getsiguiente()
            actual.setsiguiente(nodo)

    def mostrarClientesNacionales(self):
        actual = self.__comienzo
        while actual is not None:
            if isinstance(actual.getdato(), ClienteNacional):
                cliente = actual.getdato()
                print(f"Nombre: {cliente.getNombre()}, Provincia: {cliente.getProvincia()}")
            actual = actual.getsiguiente()
            

    def ClientexPos(self, posicion):
        actual = self.__comienzo
        contador = 1
        while contador < posicion and actual is not None:
            actual = actual.getsiguiente()
            contador += 1
        if actual is None:
            resultado = "Posición inválida"
        elif isinstance(actual.getdato(), ClienteNacional):
            resultado = "Cliente Nacional"
        else:
            resultado = "Cliente Local"
        return resultado


