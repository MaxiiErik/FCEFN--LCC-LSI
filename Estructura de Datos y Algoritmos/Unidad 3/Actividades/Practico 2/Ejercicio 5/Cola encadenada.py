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


# Crear una cola enlazada
cola = ColaEnlazada()

# Insertar elementos en la cola
cola.insertar(10)
cola.insertar(20)
cola.insertar(30)
cola.insertar(40)
cola.insertar(50)
cola.insertar(60)

# Mostrar los elementos en la cola
print("Elementos en la cola:")
cola.recorrer()

# Suprimir el primer elemento y mostrar el estado de la cola
print("\nEliminando el primer elemento...")
cola.suprimir()

# Verificar la eliminación mostrando los elementos restantes en la cola
print("\nElementos restantes en la cola:")
cola.recorrer()
