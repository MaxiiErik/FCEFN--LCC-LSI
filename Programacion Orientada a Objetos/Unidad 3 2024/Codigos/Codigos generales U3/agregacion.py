class Bebida:
    __denominacion: str
    __presentacion: str
    __precio: float

    # Constructor de la clase Bebida
    def __init__(self, denominacion, presentacion, precio):
        self.__denominacion = denominacion
        self.__presentacion = presentacion
        self.__precio = precio

    # Método para obtener el precio de la bebida
    def getPrecio(self):
        return self.__precio

    # Método para obtener la denominación de la bebida
    def getDenominacion(self):
        return self.__denominacion

class Mozo:
    __idMozo: int
    __apellido: str
    __nombre: str

    # Constructor de la clase Mozo
    def __init__(self, idMozo, apellido, nombre):
        self.__idMozo = idMozo
        self.__apellido = apellido
        self.__nombre = nombre

class Plato:
    __descripcion: str
    __precio: float

    # Constructor de la clase Plato
    def __init__(self, descripcion, precio):
        self.__descripcion = descripcion
        self.__precio = precio

    # Método para obtener el precio del plato
    def getPrecio(self):
        return self.__precio

    # Método para obtener la descripción del plato
    def getDescripcion(self):
        return self.__descripcion

class Pedido:
    #VARIABLES DE CLASE
    __cantidadPedidos = 0
    __idPedido: int
    __numeroMesa: int
    __mozo: object
    __bebidas: object
    __platos: object

    # Método de clase para obtener un nuevo ID de pedido incrementado
    @classmethod
    def getIdPedido(cls):
        cls.__cantidadPedidos += 1
        return cls.__cantidadPedidos

    # Constructor de la clase Pedido
    def __init__(self, numeroMesa, mozo, bebida=None, plato=None):
        
        #Variables de instancia
        self.__numeroMesa = numeroMesa
        self.__mozo = mozo
        self.__bebidas = []
        self.__platos = []
        self.__idPedido = self.getIdPedido()
        
        # Si se proporciona una bebida, agregarla a la lista de bebidas
        if bebida is not None:
            self.addBebida(bebida, 1)
        # Si se proporciona un plato, agregarlo a la lista de platos
        if plato is not None:
            self.addPlato(plato, 1)

    # Método para agregar una bebida al pedido
    def addBebida(self, unaBebida, cantidad):
        for _ in range(cantidad):
            self.__bebidas.append(unaBebida)

    # Método para agregar un plato al pedido
    def addPlato(self, unPlato, cantidad):
        for _ in range(cantidad):
            self.__platos.append(unPlato)

    # Método para cerrar el pedido y mostrar el detalle del pedido y el total a pagar
    def cerrarPedido(self):
        print(f"Pedido número: {self.__idPedido}")
        total = 0
        print("Bebidas")
        for bebida in self.__bebidas:
            precio = bebida.getPrecio()
            print(f"{bebida.getDenominacion()}, {precio}")
            total += precio
        print("Platos")
        for plato in self.__platos:
            precio = plato.getPrecio()
            print(f"{plato.getDescripcion()}, {precio}")
            total += precio
        print(f"Total a pagar: {total}")
        
        
#La agregación consiste en definir como atributos de una clase a objetos de otras clases ya definidas.


# Función de prueba para agregar bebidas y platos a los pedidos y cerrarlos
def testAgregacion():
    # Crear objetos Bebida
    bebida = Bebida("Coca-Cola", "1/2 litro", 750)
    bebida1 = Bebida('Aquarius', '1/2 litro', 500)
    # Crear objetos Plato
    plato = Plato('Lomo especial', 3250)
    papas = Plato('Papa frita chica', 1250)
    pizza = Plato('Pizza especial', 3900)
    # Crear objeto Mozo
    mozo1 = Mozo(1, 'Lombardo', 'CARLOS')
    # Crear y configurar primer pedido
    
    #Recibe atributos de otras clases ya definidas.
    pedido1 = Pedido(1, mozo1, bebida, plato)
    
    """pedido1.addBebida(bebida1, 2)
    pedido1.addPlato(papas, 1)
    pedido1.addPlato(plato, 3)"""
    pedido1.cerrarPedido()
    
    # Crear y configurar segundo pedido
    pedido2 = Pedido(2, mozo1, bebida1, papas)
    """pedido2.addBebida(bebida, 2)
    pedido2.addPlato(pizza, 1)"""
    pedido2.cerrarPedido()

# Ejecutar la función de prueba si el script se ejecuta directamente
if __name__ == '__main__':
    testAgregacion()
