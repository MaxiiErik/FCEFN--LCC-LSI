class NodoAVL:
    def __init__(self, valor):
        self.__valor = valor
        self.__izq = None
        self.__der = None
        self.__altura = 1

    # Métodos para acceder y modificar los atributos privados
    def get_valor(self):
        return self.__valor

    def get_izq(self):
        return self.__izq

    def set_izq(self, nodo):
        self.__izq = nodo

    def get_der(self):
        return self.__der

    def set_der(self, nodo):
        self.__der = nodo

    def get_altura(self):
        return self.__altura

    def set_altura(self, altura):
        self.__altura = altura


class ArbolAVL:
    def __init__(self):
        self.__raiz = None

    def __obtener_altura(self, nodo):
        return nodo.get_altura() if nodo else 0

    def __actualizar_altura(self, nodo):
        if nodo:
            nodo.set_altura(1 + max(self.__obtener_altura(nodo.get_izq()), self.__obtener_altura(nodo.get_der())))

    def __obtener_balance(self, nodo):
        return self.__obtener_altura(nodo.get_izq()) - self.__obtener_altura(nodo.get_der()) if nodo else 0

    def __rotacion_derecha(self, y):
        x = y.get_izq()
        y.set_izq(x.get_der())
        x.set_der(y)
        self.__actualizar_altura(y)
        self.__actualizar_altura(x)
        return x

    def __rotacion_izquierda(self, x):
        y = x.get_der()
        x.set_der(y.get_izq())
        y.set_izq(x)
        self.__actualizar_altura(x)
        self.__actualizar_altura(y)
        return y

    def __insertar(self, nodo, valor):
        if not nodo:
            return NodoAVL(valor)

        if valor < nodo.get_valor():
            nodo.set_izq(self.__insertar(nodo.get_izq(), valor))
        else:
            nodo.set_der(self.__insertar(nodo.get_der(), valor))

        self.__actualizar_altura(nodo)
        balance = self.__obtener_balance(nodo)

        if balance > 1:
            if valor < nodo.get_izq().get_valor():
                return self.__rotacion_derecha(nodo)
            else:
                nodo.set_izq(self.__rotacion_izquierda(nodo.get_izq()))
                return self.__rotacion_derecha(nodo)

        if balance < -1:
            if valor > nodo.get_der().get_valor():
                return self.__rotacion_izquierda(nodo)
            else:
                nodo.set_der(self.__rotacion_derecha(nodo.get_der()))
                return self.__rotacion_izquierda(nodo)

        return nodo

    def insertar_valor(self, valor):
        self.__raiz = self.__insertar(self.__raiz, valor)


# Ejemplo de uso
arbol = ArbolAVL()
valores = [30, 20, 40, 10, 25, 35, 50]
for valor in valores:
    arbol.insertar_valor(valor)
