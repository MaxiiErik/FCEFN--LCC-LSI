class nodo:
    __dato: object
    __siguiente: int
    def __init__(self):
        self.__siguiente = -2
    def setDato(self, dato):
        self.__dato = dato
    def getDato(self):
        return self.__dato
    def setSiguiente(self, siguiente):
        self.__siguiente = siguiente
    def getSiguiente(self):
        return self.__siguiente

class Lista:
    __inicio: None
    __cantidad: int
    def __init__(self):
        self.__inicio = None
        self.__cantidad = 0

    def vacia(self):
        return self.__inicio is None

    def crear(self, obj):
        nuevo_nodo = nodo()
        nuevo_nodo.setDato(obj)
        nuevo_nodo.setSiguiente(None)
        if self.vacia():
            self.__inicio = nuevo_nodo
        else:
            actual = self.__inicio
            while actual.getSiguiente() is not None:
                actual = actual.getSiguiente()
            actual.setSiguiente(nuevo_nodo)
        self.__cantidad += 1

    def insertar(self, obj, pos):
        nuevo_nodo = nodo()
        nuevo_nodo.setDato(obj)
        nuevo_nodo.setSiguiente(None)
        if pos < 0 or pos > self.__cantidad:
            print("Posición no válida")
            return
        if pos == 0:
            nuevo_nodo.setSiguiente(self.__inicio)
            self.__inicio = nuevo_nodo
        else:
            actual = self.__inicio
            anterior = None
            i = 0
            while i < pos:
                anterior = actual
                actual = actual.getSiguiente()
                i += 1
            nuevo_nodo.setSiguiente(actual)
            anterior.setSiguiente(nuevo_nodo)
        self.__cantidad += 1


    def suprimir_posicion(self, pos):
        if self.vacia():
            print("La lista está vacía")
            return
        if pos < 0 or pos >= self.__cantidad:
            print("Posición no válida")
            return
        actual = self.__inicio
        anterior = None
        i = 0
        while i < pos:
            anterior = actual
            actual = actual.getSiguiente()
            i += 1
        if anterior is None:
            self.__inicio = actual.getSiguiente()
        else:
            anterior.setSiguiente(actual.getSiguiente())
        self.__cantidad -= 1
    
    def recuperar(self, pos):
        if self.vacia():
            print("La lista está vacía")
            return None
        if pos < 0 or pos >= self.__cantidad:
            print("Posición no válida")
            return None
        actual = self.__inicio
        i = 0
        while i < pos:
            actual = actual.getSiguiente()
            i += 1
        return actual.getDato()


    def buscar(self, obj):
        if self.vacia():
            print("La lista está vacía")
            return
        actual = self.__inicio
        pos = 0
        while actual is not None and actual.getDato() != obj:
            actual = actual.getSiguiente()
            pos += 1
        if actual is None:
            print("El elemento no se encontró")
        else:
            print(f"Elemento {obj} se encuentra en la posición: {pos}")

    def primer_elemento(self):
        if self.vacia():
            print("La lista está vacía")
        else:
            return self.__inicio.getDato()

    def ultimo_elemento(self):
        if self.vacia():
            print("La lista está vacía")
        else:
            actual = self.__inicio
            while actual.getSiguiente() is not None:
                actual = actual.getSiguiente()
            return actual.getDato()

    def siguiente(self, posicion):
        if posicion < 0 or posicion >= self.__cantidad:
            print("Posición no válida")
            return
        actual = self.__inicio
        i = 0
        while i < posicion:
            actual = actual.getSiguiente()
            i += 1
        if actual.getSiguiente() is None:
            print("Se encuentra en la última posición de la lista")
        else:
            print(f"El siguiente es: {actual.getSiguiente().getDato()}")

    def anterior(self, posicion):
        if posicion <= 0 or posicion >= self.__cantidad:
            print("Posición no válida")
            return
        actual = self.__inicio
        i = 0
        while i < posicion - 1:
            actual = actual.getSiguiente()
            i += 1
        print(f"El anterior es: {actual.getDato()}")

    def recorrer (self):
        if self.vacia():
            print("La lista está vacía")
        else:
            actual = self.__inicio
            pos = 0
            while actual is not None:
                print(f"Posición {pos}: {actual.getDato()}")
                actual = actual.getSiguiente()
                pos += 1
    
    def getcantidad(self):
        return self.__cantidad
            
            
def sumar_poli (p1,p2):
    max_len= max(p1.getcantidad(), p2.getcantidad())
    resultado=Lista()
    for i in range(max_len):
        coeficiente1= p1.recuperar(i)
        coeficiente2= p2.recuperar(i)
        if coeficiente1 !=None and coeficiente2 !=None:
            resultado.insertar(coeficiente1+coeficiente2,i)
        elif coeficiente1 ==None:
            resultado.insertar(coeficiente2,i)
        else:
            resultado.insertar(coeficiente1,i)
            
    return resultado

def resta_poli (p1,p2):
    max_len= max(p1.getcantidad(), p2.getcantidad())
    resultado=Lista()
    for i in range(max_len):
        coeficiente1= p1.recuperar(i)
        coeficiente2= p2.recuperar(i)
        if coeficiente1 !=None and coeficiente2 !=None:
            resultado.insertar(coeficiente1-coeficiente2,i)
        elif coeficiente1 ==None:
            resultado.insertar(0-coeficiente2,i)
        else:
            resultado.insertar(coeficiente1-0,i)
            
    return resultado
        
def multip(p1,k):
    longitud=p1.getcantidad()
    resultado=Lista()
    for i in range(longitud):
        coeficiente=p1.recuperar(i)
        resultado.insertar(k*coeficiente,i)
    return resultado

if __name__== "__main__":
    p1=Lista()
    p2=Lista()
    
    p1.insertar(1,0) #x^0
    p1.insertar(5,1) #x^1
    p1.insertar(3,2) #x^2
    
    p2.insertar(1,0) #x^0
    p2.insertar(0,1) #x^1
    p2.insertar(2,2) #x^2
    p2.insertar(4,3) #x^3
    p2.insertar(5,4) #x^4
    p2.insertar(9,5) #x^5
    
    
    print("Polinomio 1: ")
    p1.recorrer()
    print("Polinomio 2: ")
    p2.recorrer()
    
    
    #SUMA
    suma= sumar_poli(p1,p2)
    print(f"La suma del polinomio 1 y polinomio 2: {suma.recorrer()}")
    
    #RESTA
    resta= resta_poli (p1,p2)
    print(f"La resta del polinomio 1 y polinomio 2: {resta.recorrer()}")
    
    #MULTIPLICACION ESCALAR
    k=3
    multi= multip(p1,k)
    print(f"La multiplicacion del polinomio 1 y el escalar es: {multi.recorrer()}")
    