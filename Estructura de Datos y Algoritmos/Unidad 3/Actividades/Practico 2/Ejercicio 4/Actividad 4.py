import os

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


class Pila:
    __tope: object
    __tamaño: int

    def __init__(self):
        self.__tope = None
        self.__tamaño = 0

    def vacia(self):
        return self.__tope is None

    def insertar(self, item):
        nuevo_nodo = Nodo(item)
        nuevo_nodo.set_siguiente(self.__tope)
        self.__tope = nuevo_nodo
        self.__tamaño += 1

    def suprimir(self):
        if self.vacia():
            print("Pila vacía")
            return None
        else:
            item = self.__tope.get_dato()
            self.__tope = self.__tope.get_siguiente()
            self.__tamaño -= 1
            return item

    def recorrer(self):
        actual = self.__tope
        while actual:
            print(actual.get_dato())
            actual = actual.get_siguiente()
            
            
class torrePila:
    __pila1:object
    __pila2:object
    __pila3:object
    __cont=0
    __contMini:int
    def __init__(self,t1,t2,t3):
        self.__pila1=t1
        self.__pila2=t2
        self.__pila3=t3
    def crearTorre(self,n):
        total=2
        for i in range(n):
            self.__pila1.insertar(n-i)
            if i<n-1:
                total*=2
        self.__contMini=total-1
    def verificar(self):
        if self.__pila1.vacia():
            print("torre 1: vacia")
        else:
            print(f"torre 1: {self.__pila1.recorrer()}")
        if self.__pila2.vacia():
            print("torre 2: vacia")
        else:
            print(f"torre 2: {self.__pila2.recorrer()}")
        if self.__pila3.vacia():
            print("torre 3: vacia")
        else:
            print(f"torre 3: {self.__pila3.recorrer()}")
    def verificarPosicion(self,pi1,pi2):
        if not pi1.vacia():
            if not pi2.vacia():
                if pi1.obtenerObjeto()<pi2.obtenerObjeto():
                    print(f"se puede: {pi1.obtenerObjeto()}, {pi2.obtenerObjeto()}")
                    aux=pi1.suprimir()
                    pi2.insertar(aux)
                else:
                    print("no se puede")
            else:
                aux=pi1.suprimir()
                pi2.insertar(aux)
        self.__cont+=1
    def mover(self,numPila,movPila):
        if numPila==1:
            if self.__pila1.vacia():
                print("pila vacia")
            else:
                if movPila==1:
                    print("debe colocar el disco en otra torre distinta")
                else:
                    if movPila==2:
                        self.verificarPosicion(self.__pila1,self.__pila2)
                    elif movPila==3:
                        self.verificarPosicion(self.__pila1,self.__pila3) 
        elif numPila==2:
            if self.__pila2.vacia():
                print("pila vacia")
            else:
                if movPila==2:
                    print("debe colocar el disco en otra torre distinta")
                else:
                    if movPila==1:
                        self.verificarPosicion(self.__pila2,self.__pila1)
                    elif movPila==3:
                        self.verificarPosicion(self.__pila2,self.__pila3)
        elif numPila==3:
            if self.__pila3.vacia():
                print("pila vacia")
            else:
                if movPila==3:
                    print("debe colocar el disco en otra torre distinta")
                else:
                    if movPila==1:
                        self.verificarPosicion(self.__pila3,self.__pila1)
                    elif movPila==2:
                        self.verificarPosicion(self.__pila3,self.__pila2)
    def verificarJugada(self,n):
        cadena1=""
        for i in range(n):
            cadena1 +=str(i+1)+","
        cadena2=str(pila3.recorrer())
        if cadena1==cadena2:
            os.system("cls")
            print("--------------------------------------------------------------------------------")
            pilas.verificar()
            print("--------------------------------------------------------------------------------")
            print("juego terminado, ¡¡¡ganaste!!!")
            print(f"movimientos totales realizados: {self.__cont}")
            print(f"numero minimo de movimientos: {self.__contMini}:")
            return True
        else:
            return False
if __name__ == "__main__":
    pila1=Pila()
    pila2=Pila()
    pila3=Pila()
    pilas=torrePila(pila1,pila2,pila3)
    bandera=True
    discos=int(input("ingrese la cantidad de discos:"))
    pilas.crearTorre(discos)
    while bandera:
        print("--------------------------------------------------------------------------------")
        pilas.verificar()
        print("--------------------------------------------------------------------------------")
        numPila=int(input("ingrese la pila a mover:"))
        movPila=int(input("ingrese la pila a colocar el disco:"))
        pilas.mover(numPila,movPila)
        if pilas.verificarJugada(discos):
            bandera=False
        else: 
            os.system("cls")