from NODO import Nodo
from TELEFONIA import PlanTelefonia
from TELEVISON import PlanTelevision
import csv

class GestorPlanes:
    __comienzo: Nodo

    def __init__(self):
        self.__comienzo = None #no cambia

    def leer_archivo_csv(self):
        bandera = False
        archivo = open(r"planes.csv", 'r')
        reader = csv.reader(archivo, delimiter=';')
        for fila in reader:
            if not bandera:
                bandera = True
            else:
                if fila[0] == 'M':
                    plan = PlanTelefonia(fila[1], int(fila[2]), fila[3], float(fila[4]), fila[5], int(fila[6]))
                elif fila[0] == 'T':
                    plan = PlanTelevision(fila[1], int(fila[2]), fila[3], float(fila[4]), int(fila[5]), int(fila[6]))
                nodo = Nodo(plan) #no cambia
                nodo.setsiguiente(self.__comienzo) #no cambia
                self.__comienzo = nodo #no cambia

    def posicion(self, posicion):
        try:
            aux = self.__comienzo #no cambia
            cont = 0
            while aux is not None: #no cambia
                if cont == posicion:
                    plan = aux.getdato()
                    if isinstance(plan, PlanTelefonia):
                        print(f"En la posición {posicion} hay un plan de telefonía")
                    elif isinstance(plan, PlanTelevision):
                        print(f"En la posición {posicion} hay un plan de televisión")
                    return
                aux = aux.getsiguiente() #no cambia
                cont += 1
            raise IndexError
        except IndexError:
            print("Índice fuera de rango")
            
    def cantCobertura(self, cobertura):
        k=0
        aux=self.__comienzo #no cambia
        while aux!=None:
            if cobertura.lower() == aux.getdato().get_cobertura_geografica().lower():
                k+=1
            aux=aux.getsiguiente() # no cambia
        print(f"{k} planes corresponden a la cobertura geografica '{cobertura}'")
        

    def mostrar_companias_por_canales(self, canales):
        aux = self.__comienzo # no cambia
        while aux is not None:
            plan = aux.getdato()
            if isinstance(plan, PlanTelevision):
                if plan.get_canales_int() >= canales:
                    print(plan.get_nombre_compania())
            aux = aux.getsiguiente() #no cambia

    def mostrar_detalle_planes(self):
        aux = self.__comienzo
        while aux is not None:
            plan = aux.getdato()
            plan.mostrar_detalle()
            print()  # Separador entre planes
            aux = aux.getsiguiente()
