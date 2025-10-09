import csv
from equipo import equipo
class gestorequipo:
    __lista__=[]
    def __init__(self,lista):
        self.__lista__=lista
    def getlista(self):
        return self.__lista__
    def carga(self):
        band=False
        archivo=open(r"Ej5\equipos2024.csv", 'r')
        reader = csv.reader(archivo, delimiter=',')
        for fila in reader:
            if not band:
                band=True
            else:
                equi = equipo (int(fila[0]),str(fila[1]),int(fila[2]),int(fila[3]),int(fila[4]),int(fila[5]))
                self.__lista__.append(equi)
    def buscar(self,e,gestor2):
        band=False
        i=0
        sum=int(0)
        sum1=int(0)
        sum2=int(0)
        sum3=int(0)
        while not band and i<len(self.__lista__):
            equi=self.__lista__[i]
            i=i+1
            if equi.getnom()==e:
                band=True
                j=0
                print(f'Equipo:{equi.getnom()}\n')
                print('Fecha/Goles a Favor/Goles en Contra/Diferencia de Goles/Puntos')
                while j<len(gestor2.__lista__):
                    fech=gestor2.__lista__[j]
                    j=j+1
                    if equi.getid()==fech.getidlocal():
                        fav=equi.getgolf()+fech.getgoll()
                        con=equi.getgolesc()+fech.getgolvis()
                        dif= fav - con
                        if equi.__golf__ > equi.__golesc__:
                            puntos=+3
                        elif equi.__golf__ < equi.__golesc__:
                            puntos=+0
                        elif equi.__golf__ == equi.__golesc__:
                            puntos=+1
                    elif equi.getid()==fech.getidvis():
                        fav=equi.getgolf()+fech.getgolvis()
                        con=equi.getgolesc()+fech.getgoll()
                        dif= con-fav
                        if equi.__golf__ > equi.__golesc__:
                            puntos=+3
                        elif equi.__golf__ < equi.__golesc__:
                            puntos=+0
                        elif equi.__golf__ == equi.__golesc__:
                            puntos=+1
                    print(f'{fech.getfecha()}      {fav}              {con}                  {dif}            {puntos}\n')
                    sum=+fav
                    sum1=+con
                    sum2=+dif
                    sum3=+puntos
        print(f'Totales:   {sum}              {sum1}                  {sum2}            {sum3}')
    def actualizar(self,gestor2):
        band=False
        i=0
        puntos:int
        while not band and i<len(self.__lista__):
            equi=self.__lista__[i]
            i=i+1
            j=0
            while j<len(gestor2.__lista__):
                fech=gestor2.__lista__[j]
                j=j+1
                if equi.getid()==fech.getidlocal():
                    equi.setgolf(fech.getgoll())
                    equi.setgolesc(fech.getgolvis())
                    equi.setdif(equi.getgolf(),equi.getgolesc())
                    if equi.__golf__ > equi.__golesc__:
                        puntos=equi.getpuntos()+3
                        equi.setpuntos(puntos)
                    elif equi.__golf__ < equi.__golesc__:
                        puntos=equi.getpuntos()+0
                        equi.setpuntos(puntos)
                    elif equi.__golf__ == equi.__golesc__:
                        puntos=equi.getpuntos()+1
                        equi.setpuntos(puntos)
                elif equi.getid()==fech.getidvis():
                    equi.setgolesc(fech.getgoll())
                    equi.setgolf(fech.getgolvis())
                    equi.setdif(equi.getgolf(),equi.getgolesc())
                    if equi.__golf__ > equi.__golesc__:
                        puntos=equi.getpuntos()+3
                        equi.setpuntos(puntos)
                    elif equi.__golf__ < equi.__golesc__:
                        puntos=equi.getpuntos()+0
                        equi.setpuntos(puntos)
                    elif equi.__golf__ == equi.__golesc__:
                        puntos=equi.getpuntos()+1
                        equi.setpuntos(puntos)
                        
    def muestra(self):
        for equipo in self.__lista__:
            print(equipo)