class nodo:
    __dato:object
    __siguiente:int
    def __init__(self):
        self.__siguiente=-2
    def setDato(self,dato):
        self.__dato=dato
    def getDato(self):
        return self.__dato
    def setSiguiente(self,siguiente):
        self.__siguiente=siguiente
    def getSiguiente(self):
        return self.__siguiente
    
class Lista:
    __inicio: object
    __cantidad: int
    def __init__(self):
        self.__inicio = None
        self.__cantidad = 0

    def vacia(self):
        return self.__inicio is None

    def crear(self):
        self.__inicio = None
        self.__cantidad = 0

    def insertar(self, obj):
        nuevo_nodo = nodo()
        nuevo_nodo.setDato(obj)
        nuevo_nodo.setSiguiente(None)

        if self.vacia():  # Si la lista está vacía
            self.__inicio = nuevo_nodo
        else:
            actual = self.__inicio
            anterior = None

            # Buscar la posición donde insertar el nodo (orden ascendente)
            while actual is not None and actual.getDato() < obj:
                anterior = actual
                actual = actual.getSiguiente()

            if anterior is None:  # Insertar al inicio
                nuevo_nodo.setSiguiente(self.__inicio)
                self.__inicio = nuevo_nodo
            else:  # Insertar en el medio o al final
                nuevo_nodo.setSiguiente(actual)
                anterior.setSiguiente(nuevo_nodo)

        self.__cantidad += 1

    def suprimir(self, pos):
        if self.vacia():
            return
        if pos < 0 or pos >= self.__cantidad:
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
            return None
        if pos < 0 or pos >= self.__cantidad:
            return None
        actual = self.__inicio
        i = 0
        while i < pos:
            actual = actual.getSiguiente()
            i += 1
        return actual.getDato()

    def buscar(self, obj):
        if self.vacia():
            return None
        actual = self.__inicio
        pos = 0
        while actual is not None and actual.getDato() != obj:
            actual = actual.getSiguiente()
            pos += 1
        if actual is None:
            return None
        return pos

    def primerElemento(self):
        if self.vacia():
            return None
        return self.__inicio.getDato()

    def ultimoElemento(self):
        if self.vacia():
            return None
        actual = self.__inicio
        while actual.getSiguiente() is not None:
            actual = actual.getSiguiente()
        return actual.getDato()

    def siguiente(self, posicion):
        if posicion < 0 or posicion >= self.__cantidad - 1:
            return None
        actual = self.__inicio
        i = 0
        while i < posicion:
            actual = actual.getSiguiente()
            i += 1
        return actual.getSiguiente().getDato()

    def anterior(self, posicion):
        if posicion <= 0 or posicion >= self.__cantidad:
            return None
        actual = self.__inicio
        i = 0
        while i < posicion - 1:
            actual = actual.getSiguiente()
            i += 1
        return actual.getDato()

    def recorrer(self):
        actual = self.__inicio
        while actual is not None:
            print(actual.getDato())
            actual = actual.getSiguiente()





# Suponiendo que Nodo y Lista han sido correctamente importados
# Creamos una instancia de Lista
mi_lista = Lista()

# Prueba de inserción de elementos ordenados
print("Inserción de elementos (ordenados):")
mi_lista.insertar(10)
mi_lista.insertar(5)
mi_lista.insertar(15)
mi_lista.insertar(7)

# Recorrer la lista para verificar el orden
mi_lista.recorrer()  # Esperado: 5, 7, 10, 15 (en orden ascendente)

# Prueba de recuperación de elementos
print("\nRecuperación de elementos por posición:")
print(f"Elemento en posición 0: {mi_lista.recuperar(0)}")  # Esperado: 5
print(f"Elemento en posición 1: {mi_lista.recuperar(1)}")  # Esperado: 7
print(f"Elemento en posición 2: {mi_lista.recuperar(2)}")  # Esperado: 10
print(f"Elemento en posición 3: {mi_lista.recuperar(3)}")  # Esperado: 15

# Prueba de búsqueda de un elemento
print("\nBúsqueda de elementos:")
pos = mi_lista.buscar(10)  # Esperado: 2
print(f"Elemento 10 se encuentra en la posición: {pos}")
pos = mi_lista.buscar(20)  # Esperado: None
print(f"Elemento 20 se encuentra en la posición: {pos}")

# Prueba de primer y último elemento
print("\nPrimer y último elemento:")
print(f"Primer elemento: {mi_lista.primerElemento()}")  # Esperado: 5
print(f"Último elemento: {mi_lista.ultimoElemento()}")  # Esperado: 15

# Prueba de eliminación de un elemento por posición
print("\nEliminación de elemento por posición:")
mi_lista.suprimir(2)  # Eliminar el elemento en la posición 2 (esperado: 10)
mi_lista.recorrer()  # Esperado: 5, 7, 15


# Prueba de obtener siguiente y anterior
print("\nSiguiente y anterior:")
mi_lista.siguiente(0)  # Esperado: 15 (elemento en la posición 1)
mi_lista.anterior(1)  # Esperado: 7 (elemento en la posición 0)

# Verificar que la lista ahora contiene solo los elementos 7 y 15
print("\nEstado final de la lista:")
mi_lista.recorrer()  # Esperado: 5, 7, 15
