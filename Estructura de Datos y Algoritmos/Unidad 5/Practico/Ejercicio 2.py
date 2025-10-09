import numpy as np

# Definimos la clase tabla_hash
class tabla_hash:
    __lista: np.array
    __metodo: str

    # Constructor de la clase tabla_hash
    def __init__(self, primoo, N=20, metodo=None):
        if primoo:
            self.__M = self.primo(int(N / 0.7))
        else:
            self.__M = int(N / 0.7)
        self.__lista = np.ndarray(self.__M, dtype=object)
        self.__metodo = metodo
        
    def met_division(self, clave):
        return int(clave) % self.__M
    
    def met_extraccion(self, clave, inicio, fin):
        # Extrae los dígitos entre 'inicio' y 'fin'
        clave_extraida = clave[inicio:fin]
        return int(clave_extraida) % self.__M

    def met_plegado(self, clave):
        # Dividir la clave en partes iguales
        mitad = len(clave) // 2
        parte1 = int(clave[:mitad])
        parte2 = int(clave[mitad:])
        return (parte1 + parte2) % self.__M
    
    def met_cuadradomedio(self, clave):
        # Elevar clave al cuadrado
        cuadrado = int(clave) ** 2
        # Convertir a string para extraer dígitos del medio
        cuadstr = str(cuadrado)
        mitad = len(cuadstr) // 2
        return int(cuadstr[mitad-2:mitad+2]) % self.__M
    
    def met_alfanumerico(self, clave):
        # Sumar valores ASCII de cada carácter en la clave
        suma_ascii = sum(ord(c) for c in clave)
        return suma_ascii % self.__M


    def hash(self, clave):
        # Verifica si la clave es completamente numérica
        if clave.isdigit():
            if self.__metodo == 'division':
                return self.met_division(clave)
            elif self.__metodo == 'extraccion':
                return self.met_extraccion(clave, 2, 6)  # Ejemplo de índices
            elif self.__metodo == 'plegado':
                return self.met_plegado(clave)
            elif self.__metodo == 'cuadrado_medio':
                return self.met_cuadradomedio(clave)
        else:
            # Para claves alfanuméricas
            if self.__metodo == 'alfanumerico':
                return self.met_alfanumerico(clave)
            else:
                raise ValueError("El método seleccionado no soporta claves alfanuméricas.")


    # Método para insertar una clave en la tabla hash
    def insertar(self, clave):
        cont = 1
        direccion = self.hash(clave)
        while self.__lista[direccion] is not None and cont != self.__M:
            cont += 1
            direccion = (direccion + 1) % self.__M
        if cont != self.__M:
            self.__lista[direccion] = clave
            print(self.__lista[direccion])
            print(f"Comparaciones que ocupó: {cont}")
        else:
            print("Tabla llena")

    def buscar(self, clave):
        direccion = self.hash(clave)
        cont = 1
        band = False
        while self.__lista[direccion] is not None and cont != self.__M:
            if self.__lista[direccion] == clave:
                print(
                    f"El valor: {self.__lista[direccion]} se encontró en {cont} comparaciones\n")
                cont = self.__M
                band = True
            else:
                direccion = (direccion + 1) % self.__M
                cont += 1
        if not band:
            print("No se encontró")

    def primo(self, x):
        i = 2
        while i < x and x % i != 0:
            i += 1
        if i == x:
            return x
        else:
            return self.primo(x + 1)



# Pruebas para la clase tabla_hash
def pruebas_tabla_hash():
    print("=== Pruebas con método de división ===")
    tabla = tabla_hash(primoo=True, N=20, metodo='division')
    tabla.insertar("123")
    tabla.insertar("456")
    tabla.buscar("123")
    tabla.buscar("789")  # No debería estar en la tabla

    print("\n=== Pruebas con método de extracción ===")
    tabla_extraccion = tabla_hash(primoo=True, N=20, metodo='extraccion')
    tabla_extraccion.insertar("987654")
    tabla_extraccion.insertar("123456")
    tabla_extraccion.buscar("987654")
    tabla_extraccion.buscar("654321")  # No debería estar en la tabla

    print("\n=== Pruebas con método de plegado ===")
    tabla_plegado = tabla_hash(primoo=True, N=20, metodo='plegado')
    tabla_plegado.insertar("112233")
    tabla_plegado.insertar("445566")
    tabla_plegado.buscar("112233")
    tabla_plegado.buscar("778899")  # No debería estar en la tabla

    print("\n=== Pruebas con método de cuadrado medio ===")
    tabla_cuadrado = tabla_hash(primoo=True, N=20, metodo='cuadrado_medio')
    tabla_cuadrado.insertar("789")
    tabla_cuadrado.insertar("654")
    tabla_cuadrado.buscar("789")
    tabla_cuadrado.buscar("123")  # No debería estar en la tabla

    print("\n=== Pruebas con método alfanumérico ===")
    tabla_alfanumerico = tabla_hash(primoo=True, N=20, metodo='alfanumerico')
    tabla_alfanumerico.insertar("ABC123")
    tabla_alfanumerico.insertar("XYZ789")
    tabla_alfanumerico.buscar("ABC123")
    tabla_alfanumerico.buscar("LMN456")  # No debería estar en la tabla

pruebas_tabla_hash()


