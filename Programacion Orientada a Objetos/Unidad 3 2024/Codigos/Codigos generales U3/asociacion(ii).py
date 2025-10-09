class Factura:
    # Atributos privados de la clase Factura
    __numeroFactura: str
    __fecha: object
    __importe: float
    __cuit: str
    __denominacionNegocio: str
    __descuento: float

    # Constructor de la clase Factura
    def __init__(self, numeroFactura,fecha, importe, cuit, denominacionNegocio):
        self.__numeroFactura=numeroFactura
        self.__fecha=fecha
        self.__importe=importe
        self.__cuit=cuit
        self.__denominacionNegocio=denominacionNegocio
        
        # Si el importe es mayor a 2500, el descuento es de 250, sino de 100
        if self.__importe>2500:
            self.__descuento=250
        else:
            self.__descuento=100

    # Método que devuelve el importe total de la factura, es decir, el importe menos el descuento
    def getTotal(self):
        return self.__importe-self.__descuento

    # Método que devuelve el número de la factura
    def getNumeroFactura(self):
        return self.__numeroFactura

class Cliente:
    # Atributos privados de la clase Cliente
    __idCliente: int
    __nombre: str
    __direccion: str
    __facturas:list

    # Constructor de la clase Cliente
    def __init__(self,cliente,nombre,direccion) -> None:
        self.__idCliente=cliente
        self.__nombre=nombre
        self.__direccion=direccion
        self.__facturas=[]

    # Método que agrega una factura a la lista de facturas del cliente
    def setFactura(self,unaFactura):
        self.__facturas.append(unaFactura)

    # Método que devuelve el id del cliente
    def getIdcliente(self):
        return self.__idCliente

    # Método que devuelve el nombre del cliente
    def getNyA(self):
        return self.__nombre

    # Método que devuelve el descuento total de las facturas del cliente
    def obtenerCuponDTO(self):
        descuento=0.0
        total=0.0
        if len(self.__facturas)>2:
            for factura in self.__facturas:
                total+=factura.getTotal()
        descuento=total *12/100
        return descuento

    # Método que imprime la información del cliente y sus facturas
    def informe (self):
        total=0.0
        print(f"Cliente: {self.__nombre}")
        for factura in self.__facturas:
            print(f"Factura: {factura.getNumeroFactura()}, importe: {factura.getTotal()}")
            total+=factura.getTotal()
            print("Total acumulado {0:8.2f}".format(total))

    # Método que verifica el descuento del cliente
    def verificarCuponDescuento(self):
        descuento=self.obtenerCuponDTO()
        print(f'Cliente: {self.getNyA()}, descuento: {descuento}')

def testClienteFactura():
    # Crea un cliente con id 123, nombre "Luis Ventura" y dirección "Mitre 156 (O)"
    unCliente=Cliente(123,'Luis Ventura','Mitre 156 (O)')

    # Crea una factura con número 223, fecha "27/01/2020", importe 4500, cuit "30-3333323-1" y denominación "Calzados la zapa"
    factura1=Factura('223','27/01/2020',4500,'30-3333323-1','Calzados la zapa')

    # Agrega la factura1 al cliente
    unCliente.setFactura(factura1)

    # Crea una factura con número 441, fecha "27/01/2020", importe 6500, cuit "27-12334333-1" y denominación "Deportes ABC"
    factura2 = Factura('441','27/01/2020',6500, '27-12334333-1', 'Deportes ABC')

    # Agrega la factura2 al cliente
    unCliente.setFactura(factura2)

    # Crea una factura con número 223, fecha "27/01/2021", importe 8500, cuit "20-31333333-1" y denominación "Bicicletería la BICI"
    factura3 = Factura('223','27/01/2021',8500, '20-31333333-1', 'Bicicletería la BICI')

    # Agrega la factura3 al cliente
    unCliente.setFactura(factura3)
    
    # Imprime el informe del cliente
    unCliente.informe()

    # Verifica el descuento del cliente
    unCliente.verificarCuponDescuento()
    
    
if __name__=='__main__':
    # Llama a la función testClienteFactura
    testClienteFactura()