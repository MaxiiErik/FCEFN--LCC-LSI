from abc import ABC
import abc
import csv

class Equipo(ABC): 
    def __init__(self, marca, modelo, año, tipoc, potencia, capacidad, tarifaAlq, cantd):
        self.__marca = marca
        self.__modelo = modelo
        self.__año = año
        self.__tipoc = tipoc
        self.__potencia = potencia
        self.__capacidad = capacidad
        self.__tarifaAlq = tarifaAlq
        self.__cantd = cantd
        
    def getMarca(self):
        return self.__marca
    def getModelo(self):
        return self.__modelo
    def getAño(self):
        return self.__año
    def getTipoc(self):
        return self.__tipoc
    def getPotencia(self):
        return self.__potencia
    def getCapacidad(self):
        return self.__capacidad
    def getTarifaAlq(self):
        return self.__tarifaAlq
    def getCantd(self):
        return self.__cantd
    
    @abc.abstractmethod
    def calcularTarifa(self):
        pass
    
    def __str__(self):
        return (f'Marca: {self.__marca}, Modelo: {self.__modelo}, Año: {self.__año}, '
                f'Tipo de combustible: {self.__tipoc}, Potencia: {self.__potencia}, '
                f'Capacidad de carga: {self.__capacidad}, Tarifa de alquiler: {self.calcularTarifa()}')

class MaquinariaPesada(Equipo):
    def __init__(self, marca, modelo, año, tipoc, potencia, capacidad, tarifaAlq, cantd, tipoM, peso):
        super().__init__(marca, modelo, año, tipoc, potencia, capacidad, tarifaAlq, cantd)
        self.__tipoM = tipoM
        self.__peso = peso
        
    def getTipoM(self):
        return self.__tipoM
    def getPeso(self):
        return self.__peso
    
    def calcularTarifa(self):
        if self.__peso <= 10:
            return self.getTarifaAlq() * self.getCantd()
        else:
            return self.getTarifaAlq() * self.getCantd() * 1.2


class HerramientaElectrica(Equipo):
    def __init__(self, marca, modelo, año, tipoc, potencia, capacidad, tarifaAlq, cantd, alimentacion):
        super().__init__(marca, modelo, año, tipoc, potencia, capacidad, tarifaAlq, cantd)
        self.__alimentacion = alimentacion
        
    def getAlimentacion(self):
        return self.__alimentacion
    
    def calcularTarifa(self):
        if self.__alimentacion.lower() == 'bateria':
            return self.getTarifaAlq() * self.getCantd() * 1.1
        else:
            return self.getTarifaAlq() * self.getCantd()
    

class Nodo:
    def __init__(self, objeto):
        self.__objeto = objeto
        self.__siguiente = None
    
    def setsiguiente(self, siguiente):
        self.__siguiente = siguiente
    
    def getsiguiente(self):
        return self.__siguiente
    
    def getdato(self):
        return self.__objeto

class Lista:
    def __init__(self):
        self.__comienzo = None
        
    def listar(self):
        aux = self.__comienzo
        while aux is not None:
            print(aux.getdato())
            aux = aux.getsiguiente()
            
    def cargar(self):
        with open("equipos.csv", 'r') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            next(reader)  
            for fila in reader:
                if fila[0] == 'M':
                    equipo = MaquinariaPesada(fila[1], fila[2], int(fila[3]), fila[4], fila[5], fila[6], float(fila[7]), int(fila[8]), fila[9], float(fila[10]))
                else:
                    equipo = HerramientaElectrica(fila[1], fila[2], int(fila[3]), fila[4], fila[5], fila[6], float(fila[7]), int(fila[8]), fila[9])
                nodo = Nodo(equipo)
                nodo.setsiguiente(self.__comienzo)
                self.__comienzo = nodo
        
    def mostrarPOS(self, pos):
        try:
            aux = self.__comienzo
            cont = 0
            while aux is not None:
                if cont == pos:
                    equipo = aux.getdato()
                    if isinstance(equipo, MaquinariaPesada):
                        print(f"En la posición {pos} hay una maquinaria pesada.")
                    elif isinstance(equipo, HerramientaElectrica):
                        print(f"En la posición {pos} hay una herramienta eléctrica.")
                    return
                aux = aux.getsiguiente()
                cont += 1
            raise IndexError
        except IndexError:
            print("Índice fuera de rango")
    
    def contarHerramientasPorAño(self, año):
        aux = self.__comienzo
        contador = 0
        while aux is not None:
            equipo = aux.getdato()
            if isinstance(equipo, HerramientaElectrica) and equipo.getAño() == año:
                contador += 1
            aux = aux.getsiguiente()
        print(f"La cantidad de herramientas eléctricas fabricadas en el año {año} es: {contador}")
    
    def contarMaquinariasPorCapacidad(self, capacidad):
        aux = self.__comienzo
        contador = 0
        while aux is not None:
            equipo = aux.getdato()
            if isinstance(equipo, MaquinariaPesada) and equipo.getCapacidad() <= capacidad:
                contador += 1
            aux = aux.getsiguiente()
        print(f"La cantidad de maquinarias pesadas con capacidad de carga menor o igual a {capacidad} es: {contador}")

def test():
    lista = Lista()
    lista.cargar()
    bandera = False
    while not bandera:
        print("""
                                    Menú De Opciones
                    -->[1] Dada una posición de la lista:  Mostrar por pantalla qué tipo de equipo se encuentra almacenado 
                    -->[2] Ingresar año de fabricación y mostrar herramientas fabricadas en ese año
                    -->[3] Mostrar la cantidad de maquinaria pesadas según capacidad de carga.
                    -->[4] Mostrar todos los equipos.
                    -->[0] SALIR""")
        
        opcion = int(input("Ingresa la opción: "))
        if opcion == 1:
            pos = int(input("Ingrese la posición de la lista: "))
            lista.mostrarPOS(pos)
        elif opcion == 2:
            año = int(input("Ingrese el año de fabricación: "))
            lista.contarHerramientasPorAño(año)
        elif opcion == 3:
            capacidad = input("Ingrese la capacidad de carga: ")
            lista.contarMaquinariasPorCapacidad(capacidad)
        elif opcion == 4:
            lista.listar()
        elif opcion == 0:
            bandera = True
        else:
            print("Opción no válida")

if __name__ == "__main__":
    test()
