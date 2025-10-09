from claseVisualizacion import Visualizacion
import csv

class GestorVisualizaciones:
    __listaVisualizaciones: list
    def __init__(self) -> None:
        self.__listaVisualizaciones=[]
    def cargar(self):
        bandera=False
        archivo=open("Visualizaciones.csv",'r')
        reader=csv.reader(archivo,delimiter=';')
        for fila in reader:
            if bandera is False:
                bandera=True
            else:
                self.__listaVisualizaciones.append(Visualizacion(int(fila[0]),str(fila[1]),str(fila[2]),str(fila[3]),int(fila[4])))
        archivo.close()
            
            
    def obtenermin(self, idmiembro):
        acummin = 0
        i = 0
        while i < len(self.__listaVisualizaciones):
            visualizacion = self.__listaVisualizaciones[i]
            if visualizacion.getIdmiem() == idmiembro:
                acummin += visualizacion.getMinutos()
            i += 1
        print(f"La cantidad total de minutos que ha visto películas es: {acummin}")
        
    def visualSimul(self,gm):
        i = 0
        while i < len(self.__listaVisualizaciones):
            visualizacion = self.__listaVisualizaciones[i]
            j = i + 1
            while j < len(self.__listaVisualizaciones):
                otra_visualizacion = self.__listaVisualizaciones[j]
                if visualizacion == otra_visualizacion:
                    miembro = gm.buscarMiembroPorId(visualizacion.getIdmiem())
                    print(f"Apellido y Nombre: {miembro.getApellidoyN()}, Correo: {miembro.getCorreo()}")
                j += 1
            i += 1