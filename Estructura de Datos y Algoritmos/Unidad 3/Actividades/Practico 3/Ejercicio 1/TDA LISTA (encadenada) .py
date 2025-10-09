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



if __name__ == "__main__":
    # Creación de la lista
    lista = Lista()

    # Prueba de vacía (debe estar vacía)
    print("Prueba: La lista está vacía:", lista.vacia())  # True

    # Insertar elementos
    print("\nInserción de elementos:")
    lista.crear(50)
    lista.crear(10)
    lista.crear(30)
    lista.crear(40)
    lista.crear(20)

    # Mostrar lista
    print("\nElementos de la lista después de inserciones:")
    lista.recorrer()

    # Probar método de insertar
    lista.insertar(15, 1)
    lista.insertar(35, 5)
    lista.insertar(5, 0)

    # Mostrar lista después de insertar en diferentes posiciones
    print("\nElementos de la lista después de insertar en posiciones específicas:")
    lista.recorrer()

    # Probar método de suprimir por posición
    print("\nPrueba de supresión por posición:")
    lista.suprimir_posicion(0)
    lista.suprimir_posicion(3)

    # Mostrar lista después de eliminar elementos por posición
    print("\nElementos de la lista después de eliminación por posición:")
    lista.recorrer()

    # Buscar un elemento en la lista
    print("\nPrueba de búsqueda de elemento:")
    lista.buscar(20)
    lista.buscar(100)

    # Mostrar primer y último elemento
    print("\nPrimer y último elemento de la lista:")
    print("Primer elemento:", lista.primer_elemento())
    print("Último elemento:", lista.ultimo_elemento())

    # Prueba de métodos siguiente y anterior
    print("\nPrueba de métodos siguiente y anterior:")
    lista.siguiente(2)
    lista.anterior(2)
