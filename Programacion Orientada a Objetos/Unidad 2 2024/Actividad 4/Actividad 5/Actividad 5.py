import csv
class Equipo:
    __id_equpo: int
    __nombre: str
    __golesFAV: int
    __golesCON: int
    __difGol: int
    __puntos: float
    def __init__(self,idE,nombre,golesFav,golesCon,difGol,puntos):
        self.__id_equpo= idE
        self.__nombre= nombre
        self.__golesFAV= golesFav
        self.__golesCON= golesCon
        self.__difGol= difGol
        self.__puntos= puntos
    def get_id(self):
        return self.__id_equpo
    def get_nombre(self):
        return self.__nombre
    def get_golesFav(self):
        return self.__golesFAV
    def get_golesCON(self):
        return self.__golesCON
    def get_difGoles(self):
        return self.__difGol
    def get_puntos(self):
        return self.__puntos
    #metodo necesario para porder imprimir los datos y no las direcciones de memoria
    def __str__(self):
        return f"ID: {self.__id_equpo}\nNombre: {self.__nombre}\nGoles a Favor: {self.__golesFAV}\nGoles en contra: {self.__golesCON}\nDiferencia de goles: {self.__difGol}\nPuntos:{self.__puntos}\n========================"

class Fechas:
    __fechaPAR: str
    __idLOCAL: int
    __idVIST: int
    __cantgolesLOCAL: int
    __cantgolesVISIT: int
    def __init__(self,fechaPar,IdLocal,IdVisit,cgolesLocal,cgolesVisit):
        self.__fechaPAR= fechaPar
        self.__idLOCAL= IdLocal
        self.__idVIST= IdVisit
        self.__cantgolesLOCAL= cgolesLocal
        self.__cantgolesVISIT= cgolesVisit
    def get_fechaPartido(self):
        return self.__fechaPAR
    def get_idLocal(self):
        return self.__idLOCAL
    def get_idVisit(self):
        return self.__idVIST
    def get_cantgolesLocal(self):
        return self.__cantgolesLOCAL
    def get_cantgolesVisit(self):
        return self.get_cantgolesVisit
    def __str__(self) -> str:
        return f"Fecha Partido:{self.__fechaPAR}\nID Local:{self.__idLOCAL}\nID Visitante:{self.__idVIST}\nCantidad de goles Local:{self.__cantgolesLOCAL}\nCantidad de goles Visitante:{self.__cantgolesVISIT}\n================================"

class GestorEquipos:
    __listaEquipos=[]
    def __init__(self):
        self.__listaEquipos=[]
    def cargar (self):
        #Funcion para abrir el CVS y cargarlo en una LISTA
        with open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Actividad 4\Actividad 5\equipos2024.csv","r")as archivo:
            reader=csv.reader(archivo,delimiter=',')
            next(reader)#se salta la primera fila, generalmente son los encabezados
            #Se cargan los datos del CSV  a la lista de la clase Equipos en gestorEquipos
            for fila in reader:
                ID,Nombre,Goles_a_Favor,Goles_en_Contra,Diferencia_de_Goles,Puntos=fila
                equipo=Equipo(int(ID),str(Nombre),int(Goles_a_Favor),int(Goles_en_Contra),int(Diferencia_de_Goles),float(Puntos))
                self.__listaEquipos.append(equipo)
            archivo.close()
        
    def mostrar (self):
        for i in range(len(self.__listaEquipos)):
            print(self.__listaEquipos[i])
            
    def buscar_eq (self,nombre):
        for equipo in self.__listaEquipos:
            if equipo.get_nombre()==nombre:
                return equipo
            else:
                print("Equipo no encontrado\n")
        return None
            
class GestorFechas:
    __listaFechas = []
   
    def __init__(self) -> None:
        self.__listaFechas = []
    def cargar(self):
        with open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Actividad 4\Actividad 5\fechasFutbol.csv", 'r') as archivo:
            reader = csv.reader(archivo, delimiter=',')
            next(reader)  # Se salta la primera fila, que son los encabezados
            for fila in reader:
                Fecha_partido, ID_local, ID_visit, Cantidad_de_goles_Local, Cantidad_de_goles_Visit = fila
                fecha = Fechas(str(Fecha_partido), int(ID_local), int(ID_visit), int(Cantidad_de_goles_Local), int(Cantidad_de_goles_Visit))
                self.__listaFechas.append(fecha)

    def mostrar(self):
        for i in range(len(self.__listaFechas)):
            print(self.__listaFechas[i])

    def get_lista_fechas(self):
        return self.__listaFechas



class menuopciones:
    def __init__(self,gestor_equipos,gestor_fechas):
        self.__gestorEq = gestor_equipos
        self.__gestorFCH = gestor_fechas                                           
    
    def mostrar_menu(self):
        # Esta función muestra el menú de opciones al usuario.
        print("\n------ Menú de opciones ------")
        print("1. Leer los datos de los equipos del archivo y almacenarlos en el Gestor de Equipos")
        print("2. Leer los datos de las Fechas de Fútbol, y almacenarlos en el Gestor de Fechas")
        print("3. Leer el nombre de un equipo y obtener un listado")
        print("4. Actualizar la tabla de todos los equipos, con los resultados de las fechas disputadas")
        print("5. Ordenar la tabla de posiciones de mayor a menor")
        print("6. Almacenar la tabla de posiciones ordenada")
        print("7. Mostrar datos")
        print("8. Finalizar")
        
    def Menu(self):
        bandera=True
        while bandera==True:
            self.mostrar_menu()
            opcion=int(input("Ingrese una opción:"))
            if opcion==1:
                print("\nSeleccionó la opcion 1: Leer los datos de los equipos del archivo y almacenarlos en el Gestor de Equipos\n")
                self.__gestorEq.cargar()
                print("Datos cargados correctamente\n")
            elif opcion==2:
                print("\nSeleccionó la opcion 2: Leer los datos de las Fechas de Fútbol, y almacenarlos en el Gestor de Fechas\n")
                self.__gestorFCH.cargar()
                print("Datos cargados correctamente\n")
            elif opcion==3:
                print("Seleccionó la opción 3: Leer el nombre de un equipo y obtener un listado\n")
                nombre_equipo = input("Ingrese el nombre del equipo: ")
                self.mostrar_detalle_equipo(nombre_equipo)
                
            elif opcion==4:
                print("Seleccionó la opcion 4: Actualizar la tabla de todos los equipos, con los resultados de las fechas disputadas")
                #Iteramos sobre cada fecha en la lista de fechas
                """for fecha in self.__gestorFCH.get_lista_fechas():
                    equipo_local="""
                    
                    
                    
                    
                    
                    
                    
                    
            elif opcion==5:
                print("Seleccionó la opcion 5: Ordenar la tabla de posiciones de mayor a menor")
            elif opcion==6:
                print("Selccionó la opcion 6: Almacenar la tabla de posiciones ordenada")
            elif opcion==7:
                print("\nSeleccionó la opcion 7: Mostrar datos\n")
                print("-----DATOS DE EQUIPOS-----\n")
                self.__gestorEq.mostrar()
                print("\n-----DATOS DE FECHA----\n")
                self.__gestorFCH.mostrar()
            elif opcion==8:
                print("\nSeleccionó la opcion 8: Finalizar\n")
                bandera=False
            else:
                print("\nOpción no valida\n")


if __name__ == '__main__':
    a = GestorEquipos()
    b = GestorFechas()
    menu=menuopciones(a,b)
    print("Se deslpegará el menú de opciones\n")
    menu.Menu()
    print("\n\nNos vimoo")