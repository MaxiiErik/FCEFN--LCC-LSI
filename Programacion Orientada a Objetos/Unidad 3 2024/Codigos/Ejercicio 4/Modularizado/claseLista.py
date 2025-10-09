import csv
from claseNodo import Nodo
from claseLibro import Libro
from claseCd import Cd

class Lista:
    __comienzo: Nodo
    def __init__(self):
        self. __comienzo= None
        
    def listar(self):
        aux = self.__comienzo
        while aux is not None:
            aux.getdato().mostrar()
            aux = aux.getsiguiente()
            
    def cargar(self):
        bandera = False
        with open(r"Ejercicio 4\Sin Modularizar\publicaciones.csv", 'r', encoding='utf-8') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            for fila in reader:
                if not bandera:
                    bandera = True
                else:
                    if fila[6] == '':
                        publicacion = Libro(fila[0], fila[1], float(fila[2]), fila[3], fila[4], int(fila[5]))
                    else:
                        publicacion = Cd(fila[0], fila[1], float(fila[2]),float(fila[6]),fila[7])
                    nodo = Nodo(publicacion)
                    nodo.setsiguiente(self.__comienzo)
                    self.__comienzo = nodo
        
                    
    def mostrarPOS(self,pos):
        aux=self.__comienzo
        cont=0
        while aux is not None:
            if cont==pos:
                if isinstance(aux.getdato(),Libro):
                    print(f"En la posicion {pos} hay un libro.") 
                elif isinstance(aux.getdato(),Cd):
                    print(f"En la posicion {pos} hay un CD.")
                return
            aux=aux.getsiguiente()
            cont+=1
        print(f"No se encontro ninguna publicacion en la posicion {pos}")
        
    def cantidad(self):
        aux=self.__comienzo
        cont1=0
        cont2=0
        while aux is not None:
            publicacion=aux.getdato()
            if isinstance(publicacion,Libro):
                cont1+=1
            elif isinstance(publicacion,Cd):
                cont2+=1
            aux=aux.getsiguiente()
        print(f"La cantidad de publicaciones del tipo Libro son: {cont1}")
        print(f"La cantidad de publicaciones de tipo Audio son: {cont2}")
        
    def cargamanual(self):
            tipo=input("Ingrese tipo de publicacion (cd/libro): ").lower()
            titulo=input("Ingrese el titulo de la publicacion: ")
            categoria=input("Ingrese la categoria: ")
            precio=float(input("Ingrese el precio de la publicacion: "))
            if tipo=="libro":
                autor=input("Ingrese el autor: ")
                fecha=input("Ingrese la fecha de publicacion: ")
                cantp=int(input("Ingrese la cantidad de paginas: "))
                publicacion=Libro(titulo,categoria,precio,autor,fecha,cantp)
            elif tipo== "cd":
                tiempo=int(input("Ingrese la duracion en minutos: "))
                narra=input("Ingrese el narrador: ")
                publicacion=Cd(titulo,categoria,precio,tiempo,narra)
            else:
                print("Tipo de publicacion no valido ")
                return
            
            nodo =Nodo(publicacion)
            nodo.setsiguiente(self.__comienzo)
            self.__comienzo=nodo
            print("Publicacion agregada exitosamente")