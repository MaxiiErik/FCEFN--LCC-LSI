import csv

class Equipo:
    __idEq: int
    __nombre: str
    __GolesFav:int
    __GolesCon:int
    __DifGoles:int
    __puntos:int
    def __init__(self,idequipo,nombre,golesfav,golescon,difgoles,puntos):
        self.__idEq=idequipo
        self.__nombre=nombre
        self.__GolesFav=golesfav
        self.__GolesCon=golescon
        self.__DifGoles=difgoles
        self.__puntos=puntos
    def getIdeq(self):
        return self.getIdeq
    def getNombre(self):
        return self.__nombre
    def getGolesFav(self):
        return self.__GolesFav
    def getGolesCon(self):
        return self.__GolesCon
    def getDifGoles(self):
        return self.__DifGoles
    def getPuntos(self):
        return self.__puntos
    def __str__(self) -> str:
        return f'ID: {self.__idEq}, Nombre: {self.__nombre}, Goles Favor: {self.__GolesFav}, Goles Contra: {self.__GolesCon}, Dif Goles: {self.__DifGoles}, Puntos: {self.__puntos}'

class Fecha:
    __fechaPar:str
    __idEqL:int
    __idEqV:int
    __GolEL:int
    __GolEV:int
    def __init__(self,fechaPartido,IdLocal,IdVisitante,GolesEqLocal,GolesEqVisitante) -> None:
        self.__fechaPar=fechaPartido
        self.__idEqL=IdLocal
        self.__idEqV=IdVisitante
        self.__GolEL=GolesEqLocal
        self.__GolEV=GolesEqVisitante
    def getFecha(self):
        return self.__fechaPar
    def getIdLocal(self):
        return self.__idEqL
    def getIdVisit(self):
        return self.__idEqV
    def getGolesLocal(self):
        return self.__GolEL
    def getGolesVisit(self):
        return self.__GolEV
    def __str__(self) -> str:
        return f'Fecha Partido: {self.__fechaPar}, ID Local: {self.__idEqL}, ID Visitante: {self.__idEqV}, Goles Local: {self.__GolEL}, Goles Visitante: {self.__GolEV}'
    
class GestorEquipos:
    __listaEquipos: list
    def __init__(self) -> None:
        self.__listaEquipos=[]
    def cargaCSV(self):
        bandera=False
        archivo= open("equipos2024.csv",'r')
        reader=csv.reader(archivo,delimiter=',')
        for fila in reader:
            if bandera is False:
                bandera=True
            else:
                self.__listaEquipos.append(Equipo(int(fila[0]), str(fila[1]), int(fila[2]), int(fila[3]), int(fila[4]), int(fila[5])))
        archivo.close()
    def mostrar(self):
        for equipo in self.__listaEquipos:
            print(equipo)
    def obtenerPos(self,equipo):
        i:int
        i=0
        bandera=False
        posicion:int
        posicion=-1
        while i<len(self.__listaEquipos) and not bandera:
            if self.__listaEquipos[i].getNombre()==equipo:
                posicion=i
                bandera=True
            else:
                i+=1
        return posicion
    def listado(self, gestor_fechas):  # Cambié el nombre del parámetro para que sea más legible
        equipo = str(input("Ingrese el nombre del equipo: "))
        band = False
        i = 0
        while not band and i < len(self.__listaEquipos):
            equi = self.__listaEquipos[i]
            i += 1
            if equi.getNombre() == equipo:
                band = True
                j = 0
                sum = 0 
                sum1 = 0
                sum2 = 0
                sum3 = 0
                print(f"Nombre: {equi.getNombre()}")
                print('Fecha                    Goles a Favor                   Goles en Contra                   Diferencia de Goles               Puntos')
                while j < len(gestor_fechas.__listaFechas):  # Aquí cambia '__listaFechas' por 'gestor_fechas.__listaFechas'
                    fech = gestor_fechas.__listaFechas[j]  # Aquí cambia '__listaFechas' por 'gestor_fechas.__listaFechas'
                    j += 1
                    if equi.getIdeq() == fech.getIdLocal():
                        fav = equi.getGolesFav() + fech.getGolesLocal()
                        contra = equi.getGolesCon() + fech.getGolesVisit()
                        dif = fav - contra
                        if equi.getGolesFav() > equi.getGolesCon():  # Corregí estas líneas para que accedan correctamente a los métodos
                            puntos = 3
                        elif equi.getGolesFav() < equi.getGolesCon():
                            puntos = 0
                        elif equi.getGolesFav() == equi.getGolesCon():
                            puntos = 1
                    elif equi.getIdeq() == fech.getIdVisit():
                        fav = equi.getGolesFav() + fech.getGolesVisit()
                        contra = equi.getGolesCon() + fech.getGolesLocal()
                        dif = fav - contra
                        if equi.getGolesFav() > equi.getGolesCon():
                            puntos = 3
                        elif equi.getGolesFav() < equi.getGolesCon():
                            puntos = 0
                        elif equi.getGolesFav() == equi.getGolesCon():
                            puntos = 1
                    print(f"{fech.getFecha()}             {fav}                    {contra}             {dif}                 {puntos}\n")
                    sum += fav
                    sum1 += contra
                    sum2 += dif
                    sum3 += puntos
                    print(f'Totales:   {sum}              {sum1}                  {sum2}            {sum3}')            
    
    
class GestorFechas:
    __listaFechas: list
    def __init__(self) -> None:
        self.__listaFechas=[]
    def cargaCSV(self):
        bandera = False
        archivo = open("fechasFutbol.csv", 'r')
        reader = csv.reader(archivo, delimiter=',')
        for fila in reader:
            if not bandera:
                bandera = True
            else:
                self.__listaFechas.append(Fecha(str(fila[0]), int(fila[1]), int(fila[2]), int(fila[3]), int(fila[4])))
        archivo.close()

    def mostrar(self):
        for fecha in self.__listaFechas:
            print(fecha)
       
    
def test():
    bandera=True
    gestorEq=GestorEquipos()
    gestorFe=GestorFechas()
    while bandera==True:
        print("----MENÚ DE OPCIONES----")
        print("Opción 1: \"Leer datos desde archivo CSV\"")
        print("Opción 2: \"Mostrar\"") #opcion extra para validar la correcta carga
        print("Opción 3: \"Obtener resumen de un equipo\"")
        print("Opción 4: \"Actualizar tabla\"")
        print("Opción 5: \"Ordenar tabla\"")
        print("Opción 6: Salir")
        opcion=int(input("Ingrese la opción correspondiente: "))
        if opcion==1:
            print("Seleccionó opción 1")
            gestorEq.cargaCSV()
            gestorFe.cargaCSV()
            print("Archivos cargados correctamente")
            
        if opcion==2:
            print("Seleccionó la opción 2")
            print("")
            gestorEq.mostrar()
            print("")
            print("==========================================================================")
            print("")
            gestorFe.mostrar()
            print("")
            
        if opcion==3:
            print("Seleccionó la opción 3")
            gestorEq.listado(gestorFe)
        if opcion==4:
            print("Seleccionó la opción 4")
        if opcion==5:
            print("Seleccionó la opción 5")
            
        if opcion==6:
            print("Seleccionó la opción 6")
            print("Nos vemos muchacho :)")
            bandera=False
            
            
if __name__=='__main__':
    
    test()