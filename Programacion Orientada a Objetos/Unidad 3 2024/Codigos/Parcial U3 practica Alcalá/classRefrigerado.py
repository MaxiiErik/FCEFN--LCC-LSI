from classProductos import *

class Refrigerado(Productos):
    __codOrganismo: str
    def __init__(self, nombre, fechaEnvasado, fechaVencimiento, temperatura, paisOrigen, lote, costo, codigo) -> None:
        super().__init__(nombre, fechaEnvasado, fechaVencimiento, temperatura, paisOrigen, lote, costo)
        self.__codOrganismo = codigo

    def getCodOrganismo(self):
        return self.__codOrganismo

    def calcularVenta(self):
        fechahoy = datetime.date.today()
        diferencia = (self.getFeechaVenc().year - fechahoy.year) * 12 + self.getFeechaVenc().month - fechahoy.month
        if diferencia <= 2:
            return self.getCosto() * 0.9
        else:
            return self.getCosto() * 1.01
        
