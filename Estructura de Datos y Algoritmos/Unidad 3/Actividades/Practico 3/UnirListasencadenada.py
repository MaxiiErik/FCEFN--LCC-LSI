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
    def __init__(self):
        self.__inicio = None  # Referencia al primer nodo de la lista, inicialmente None (lista vacía)
        self.__cantidad = 0   # Contador de elementos en la lista, inicialmente 0

    def vacia(self):
        return self.__inicio is None  # Retorna True si la lista está vacía (inicio es None), False en caso contrario

    def insertar(self, obj, pos):
        nuevo_nodo = nodo()  # Crea una nueva instancia de la clase nodo
        nuevo_nodo.setDato(obj)  # Asigna el dato (obj) al nuevo nodo
        nuevo_nodo.setSiguiente(None)  # Al crear un nuevo nodo, su siguiente es None
        
        if pos < 0 or pos > self.__cantidad:  # Verifica si la posición es válida
            print("Posición no válida")
            return False
        
        if pos == 0:  # Si la posición es 0, se inserta al inicio
            nuevo_nodo.setSiguiente(self.__inicio)  # El siguiente del nuevo nodo será el nodo actual (que era el inicio)
            self.__inicio = nuevo_nodo  # El nuevo nodo se convierte en el inicio de la lista
        else:  # Si la posición no es 0, se inserta en cualquier otra posición
            actual = self.__inicio  # Se comienza desde el primer nodo
            anterior = None  # Variable para guardar el nodo anterior al actual
            i = 0
            while i < pos:  # Se recorre la lista hasta llegar a la posición deseada
                anterior = actual  # El nodo actual se convierte en el anterior
                actual = actual.getSiguiente()  # Se avanza al siguiente nodo
                i += 1
            
            nuevo_nodo.setSiguiente(actual)  # El siguiente del nuevo nodo será el nodo actual
            anterior.setSiguiente(nuevo_nodo)  # El siguiente del nodo anterior será el nuevo nodo
        
        self.__cantidad += 1  # Se incrementa el contador de elementos en la lista


    def suprimir_posicion(self, pos):
        if self.vacia():  # Verifica si la lista está vacía
            print("La lista está vacía")
            return
        
        if pos < 0 or pos >= self.__cantidad:  # Verifica si la posición es válida
            print("Posición no válida")
            return
        
        actual = self.__inicio  # Se comienza desde el primer nodo
        anterior = None  # Variable para guardar el nodo anterior al actual
        i = 0
        while i < pos:  # Se recorre la lista hasta llegar a la posición deseada
            anterior = actual  # El nodo actual se convierte en el anterior
            actual = actual.getSiguiente()  # Se avanza al siguiente nodo
            i += 1
        
        if anterior is None:  # Si anterior es None, significa que se debe eliminar el primer nodo
            self.__inicio = actual.getSiguiente()  # El inicio de la lista será el siguiente del nodo a eliminar
        else:  # Si anterior no es None, se elimina un nodo en medio o al final
            anterior.setSiguiente(actual.getSiguiente())  # El siguiente del nodo anterior será el siguiente del nodo a eliminar
        
        self.__cantidad -= 1  # Se decrementa el contador de elementos en la lista

    def buscar(self, obj):
        if self.vacia():  # Verifica si la lista está vacía
            print("La lista está vacía")
            return
        
        actual = self.__inicio  # Se comienza desde el primer nodo
        pos = 0
        while actual is not None and actual.getDato() != obj:  # Se recorre la lista hasta encontrar el nodo con el dato buscado
            actual = actual.getSiguiente()  # Se avanza al siguiente nodo
            pos += 1
        
        if actual is None:  # Si actual es None, significa que el dato no se encontró en la lista
            print("El elemento no se encontró")
        else:
            return actual  # Se imprime la posición del dato encontrado

    def primer_elemento(self):
        if self.vacia():  # Verifica si la lista está vacía
            print("La lista está vacía")
        else:
            return self.__inicio  

    def ultimo_elemento(self):
        if self.vacia():  
            print("La lista está vacía")
        else:
            actual = self.__inicio 
            while actual.getSiguiente() is not None: 
                actual = actual.getSiguiente()  
            return actual  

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
            return actual.getSiguiente()

    def anterior(self, posicion):
        if posicion <= 0 or posicion >= self.__cantidad:
            print("Posición no válida")
            return
        actual = self.__inicio
        i = 0
        while i < posicion - 1:
            actual = actual.getSiguiente()
            i += 1
        return actual

    def mostrar(self):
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
    lista1=Lista()
    lista2=Lista()
    lista1.insertar("h",0)
    lista1.insertar("o",1)
    lista1.insertar("l",2)
    lista1.insertar("a",3)
    lista1.insertar(" ",4)
    lista2.insertar("m",0)
    lista2.insertar("u",1)
    lista2.insertar("n",2)
    lista2.insertar("d",3)
    lista2.insertar("o",4)
    ultimo=lista1.ultimo_elemento()
    primero=lista2.primer_elemento()
    ultimo.setSiguiente(primero)
    lista1.mostrar()