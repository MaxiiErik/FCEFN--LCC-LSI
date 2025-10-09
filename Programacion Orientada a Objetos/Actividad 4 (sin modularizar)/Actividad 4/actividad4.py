'''
La empresa “RapiPedido”, lo contrata para desarrollar un sistema que debe procesar los 
pedidos que llevan las motos que dispone para el delibery de comida. 
Cada moto registra: patente, marca, nombre y apellido del conductor, kilometraje. 
De cada pedido se registran: patente de la moto que lo tuvo asignado, identificador de 
pedido, comidas pedidas, tiempo estimado de entrega (en minutos), tiempo real de entrega 
(se inicializa en cero), precio del pedido. 
El sistema debe proveer un menú de opciones que permita: 
1. Leer los datos de las motos, desde un archivo denominado “datosMotos.csv” y cargarlos 
en un Gestor de Motos. 
2. Leer los datos de los pedidos, desde un archivo denominado “datosPedidos.csv”, y 
cargarlos en el Gestor de Pedidos. 
3. Cargar nuevos pedidos, leer los datos por teclado, y asignar a una moto el pedido, al 
solicitar la patente de la moto para asignarla, validar que la moto existe. 
4. Leer por teclado número de patente, identificador de pedido, y tiempo real de entrega, 
modificar en el Gestor de Pedidos, el tiempo real de entrega para ese pedido. 
5. Leer por una patente de una moto, mostrar los datos del conductor y el tiempo promedio 
real de entrega de los pedidos que hizo. 
6. Generar un listado para cada moto, para el pago de comisiones a los conductores de las 
motos: 

Regla de negocio: 
Los archivos no presentan un orden en particular 
Ordenar de menor a mayor el Gestor de pedidos por número de patente, de modo que 
permita resolver eficientemente las búsquedas. Pare ello debe sobrecargar el operador < 
(__lt__).
'''
import csv
#se crea la clase moto
class Moto:
    __patente:str
    __marca: str
    __nombre: str
    __apellido: str
    __km: str
    def __init__(self,patente,marca,nombre,apellido,km):
        self.__patente = patente
        self.__marca = marca
        self.__nombre = nombre
        self.__apellido = apellido
        self.__km = km
    def get_patente(self):
        return self.__patente

    def get_marca(self):
        return self.__marca

    def get_nombre(self):
        return self.__nombre

    def get_apellido(self):
        return self.__apellido

    def get_km(self):
        return self.__km
    
    def __lt__(self, other):
        return self.__patente < other.__patente
    
    #metodo necesario para porder imprimir los datos y no las direcciones de memoria
    def __str__(self):
        return f"Patente: {self.__patente}\nMarca: {self.__marca}\nConductor: {self.__nombre} {self.__apellido}\nKilometraje: {self.__km}\n========================"



#se crea la clase pedido
class Pedido:
    __patente=str
    __idP=int
    __comidas=str
    __tiempoEst=str
    __tiemReal=str
    __precio=float
    
    def __init__(self,patenteP,IdPed,comidas,Testim,precio,Treal=0):
        self.__patente=patenteP
        self.__idP=IdPed
        self.__comidas=comidas
        self.__tiempoEst=Testim
        self.__tiemReal=Treal
        self.__precio=precio
    #metodo necesario para porder imprimir los datos y no las direcciones de memoria
    def get_patente(self):
        return self.__patente
    
    def get_idP(self):
        return self.__idP
    
    def mod_tiempo_real(self, tiempo_real):
        self.__tiemReal = tiempo_real
    
    def get_tiempoReal(self):
        return self.__tiemReal
    
    def get_tiempoEst(self):
        return self.__tiempoEst
    
    def get_precio (self):
        return self.__precio
    
    def __lt__(self, other):
        return self.__patente < other.__patente
    
    def __str__(self):
        return f"Patente: {self.__patente}\nId Pedido: {self.__idP}\nComidas: {self.__comidas}\nTiempo estimado: {self.__tiempoEst}\nTiempo real: {self.__tiemReal}\nPecio:{self.__precio}\n========================"
        
#se crea la clase GestorMotos
class GestorMotos:
    __lista=[]
    def __init__(self) -> None:
        self.__lista=[]
    def cargar (self):
        #se abre el cvs
        with open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Actividad 4\datos_Motos.csv",'r') as archivo:
            reader= csv.reader(archivo,delimiter=',')
            next(reader)#se salta la primera fila, generalmente son los encabezados
            
            #se cargan los datos del csv, en la clase moto y posteriormente al gestor
            for fila in reader:
                Patente,Marca,Nombre,Apellido,Kilometraje=fila
                moto=Moto(Patente,Marca,Nombre,Apellido,int(Kilometraje))
                self.__lista.append(moto)
            #se cierra el archivo
            archivo.close()
            
    def mostrar (self):
        for i in range(len(self.__lista)):
            print(self.__lista[i]) 
    
    #Se crea un metodo Buscar para validar la existencia de la patente
    def Buscar(self, Pat):
    # Verificamos la existencia de la moto
        for moto in self.__lista:
            if moto.get_patente() == Pat:
                print("La moto se encontró en la base de datos")
                return True
        print("La moto no se encontró en la base de datos")
        return False
    def reglista(self):
        return self.__lista
    
    def ordenar_motos(self):
        self.__lista.sort()

#Se crea la clase "GestorPedidos"
class GestorPedidos:
    __listaP=[] #Se define una lista donde se almacenaran los datos
    def __init__(self) -> None:
        self.__listaP=[]
    def cargar (self):
        with open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Actividad 4\datos_pedidos.csv",'r')as archivo:
            reader=csv.reader(archivo,delimiter=',')
            next(reader)
            for fila in reader:
                Patente,Id,Comidas,TiempoEstimado,Precio=fila
                pedido=Pedido(Patente,int(Id),Comidas,TiempoEstimado,float(Precio))
                self.__listaP.append(pedido)
            archivo.close()
    def mostrar (self):
        for i in range(len(self.__listaP)):
            print(self.__listaP[i]) 
    
    def nuevoPedido(self,gestor_motos):
        print("A continuacion ingresara los datos del nuevo pedido:")
        Pat=input("Ingrese la patente de la moto a asigar al pedido:")
        band = gestor_motos.Buscar(Pat)
        if band==True:
            id=int(input("ID del pedido:"))
            Com=input("Comidas:")
            Test=input("Tiempo estimado:")
            Precio=float(input("Precio total:"))
            datospedido=Pedido(Pat,id,Com,Test,Precio)
            self.__listaP.append(datospedido)
            print("Pedido asignado a la moto con patente:",Pat)
            
    def modificar(self):
        patente = input("Ingrese el número de patente: ")
        id_pedido = int(input("Ingrese el identificador del pedido: "))
        tiempo_real = input("Ingrese el tiempo real de entrega: ")
        for pedido in self.__listaP:
            if pedido.get_patente() == patente and pedido.get_idP() == id_pedido:
                pedido.mod_tiempo_real(tiempo_real)
                print("Tiempo real de entrega modificado con éxito.")
                return
        print("El pedido no fue encontrado. Verifique los datos ingresados.")
        
    def Promedio(self,patente):
        tiempo_total = 0
        cantidad_pedidos = 0
        for pedido in self.__listaP:
            if pedido.get_patente() == patente:
                tiempo_real = pedido.get_tiempoReal()
                if tiempo_real:
                    tiempo_total += int(tiempo_real)
                    cantidad_pedidos += 1
        if cantidad_pedidos > 0:
            tiempo_promedio = tiempo_total / cantidad_pedidos
            print(f"Tiempo promedio de entrega para la moto {patente}: {tiempo_promedio} minutos\n")
        else:
            print("No hay pedidos registrados para esta moto.")
            
    def reglista(self):
        return self.__listaP
    
    def ordenar_pedidos(self):
        self.__listaP.sort()
    
class Menu:
    def __init__(self, gestor_motos, gestor_pedidos):
        self.__GestMotos = gestor_motos
        self.__GestPedi = gestor_pedidos

    def mostrar_menu(self):
        # Esta función muestra el menú de opciones al usuario.
        print("------ Menú de opciones ------")
        print("1. Leer datos de las motos desde un archivo .CSV")
        print("2. Leer datos de los pedidos desde un archivo .CSV")
        print("3. Cargar nuevos pedidos")
        print("4. Modificar tiempo real de entrega")
        print("5. Mostrar tiempo promedio de entrega por moto")
        print("6. Generar listado de pago de comisiones")
        print("7. Mostrar datos")
        print("8. Finalizar")

    def MenuDeOpciones(self):
        #Esta función accede a los metodos que llaman cada opción del menú
        bandera = True
        while bandera:
            self.mostrar_menu()
            opcion = input("Ingrese una opción: ")
            if opcion == "1":
                print("Seleccionó la opción 1: Leer datos de las motos desde un archivo .CSV")
                self.__GestMotos.cargar()
                self.__GestMotos.ordenar_motos()
                print("Datos leídos con éxito\n=======================")
                #self.__GestMotos.mostrar()
            elif opcion == "2":
                print("Seleccionó la opción 2: Leer datos de los pedidos desde un archivo .CSV")
                self.__GestPedi.cargar()
                self.__GestPedi.ordenar_pedidos()
                print("Datos leídos con éxito\n=======================")
                #self.__GestPedi.mostrar()
            elif opcion == "3":
                print("Seleccionó la opción 3: Cargar nuevos pedidos")
                print()
                self.__GestPedi.nuevoPedido(self.__GestMotos)
                print("Pedido cargado con éxito.")
                self.__GestPedi.mostrar()
            elif opcion == "4":
                print("Seleccionó la opción 4: Modificar tiempo real")
                self.__GestPedi.modificar()
            elif opcion == "5":
                print("Seleccionó la opción 5: Mostrar tiempo promedio de entrega por moto\n")
                patente_moto = input("Ingrese la patente de la moto: ")
                if self.__GestMotos.Buscar(patente_moto):
                    self.__GestPedi.Promedio(patente_moto)
                else:
                    print("Moto no encontrada")
            elif opcion == "6":
                print("Seleccionó la opción 6: Generar listado de pago de comisiones\n")
                print("------ Generar listado de pago de comisiones ------")
                motos = self.__GestMotos.reglista()
                for moto in motos:
                    patente_moto = moto.get_patente()
                    conductor = f"{moto.get_nombre()} {moto.get_apellido()}"
                    print(f"Patente de moto: {patente_moto}")
                    print(f"Conductor: {conductor}")

                    # Inicializar variables para el cálculo de totales
                    total_tiempo_real = 0
                    total_precio_pedidos = 0

                    # Imprimir encabezado de la tabla de pedidos
                    print("Identificador de pedido\t\t\tTiempo estimado\t\t\tTiempo realt\t\t\tPrecio")
                    
                    # Filtrar los pedidos correspondientes a esta moto
                    pedidos_moto = [pedido for pedido in self.__GestPedi.reglista() 
                                    if pedido.get_patente() == patente_moto]

                    # Imprimir detalles de cada pedido y calcular totales
                    for pedido in pedidos_moto:
                        id_pedido = pedido.get_idP()
                        tiempo_estimado = pedido.get_tiempoEst()
                        tiempo_real = pedido.get_tiempoReal()
                        precio_pedido = pedido.get_precio()
                        print(f"{id_pedido}\t\t\t\t\t{tiempo_estimado}\t\t\t\t{tiempo_real}\t\t\t\t{precio_pedido}") #\t da espacios en la misma linea
                        
                        # Calcular totales
                        if tiempo_real:
                            total_tiempo_real += int(tiempo_real)
                        total_precio_pedidos += precio_pedido
                    
                    # Calcular la comisión (20% del total de precios de los pedidos)
                    comision = total_precio_pedidos * 0.20

                    # Imprimir totales y comisión
                    print(f"Total:\t\t\t\t\t\t\t\t\t\t\t\t\t${total_precio_pedidos}")
                    print(f"Comisión: ${comision:.2f} (20% del total)")
                    print("____________________________________\n")
                    
                    
            elif opcion=="7":
                print("Seleccionó la opción 7: Mostrar datos\n")
                print("Se mostraran los datos de las motos:\n")
                self.__GestMotos.mostrar()
                print()
                print("Se mostraran los datos de los pedidos:\n")
                self.__GestPedi.mostrar()
            elif opcion == "8":
                print("Seleccionó la opción 8: Finalizar")
                print()
                bandera = False
            else:
                print("Opción no válida. Por favor, seleccione una opción válida del menú.")

            
if __name__=='__main__':
    GestMotos=GestorMotos()
    GestPedi=GestorPedidos()
    objeto=Menu(GestMotos,GestPedi)
    print("Se desplegara el Menú de acciones")
    objeto.MenuDeOpciones()
    print("Nos vimo")

