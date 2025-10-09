import csv

class Departamento:
    __idDepto:int
    __nombreProp:str
    __numeroPiso:int
    __numeroDepto:int
    __cantidadDormitorios:int
    __cantidadBanios:int
    __superficie:float
    __idEdificio:int

    def __init__(self,idE,idD,nom,nump,numd,canD,canB,sup):
        self.__idEdificio=idE
        self.__idDepto=idD
        self.__nombreProp=nom
        self.__numeroPiso=nump
        self.__numeroDepto=numd
        self.__cantidadDormitorios=canD
        self.__cantidadBanios=canB
        self.__superficie=sup

    def __str__(self):
        return f"ID Depto: {self.__idDepto}\nNombre Propietario: {self.__nombreProp}\nCantidad Baños: {self.__cantidadBanios}\nCantidad Dormitorios: {self.__cantidadDormitorios}\n"
    def getIdEdificio(self):
        return self.__idEdificio

    def getIdDepto(self):
        return self.__idDepto

    def getNombrePropietario(self):
        return self.__nombreProp

    def getNumeroPiso(self):
        return self.__numeroPiso

    def getNumeroDepartamento(self):
        return self.__numeroDepto

    def getCantidadDormitorios(self):
        return self.__cantidadDormitorios

    def getCantidadBanios(self):
        return self.__cantidadBanios

    def getSuperficie(self):
        return self.__superficie


class Edificio:
    __idEdificio:int
    __nombre:str
    __direccion:str
    __nombreEmpresa:str
    __cantidadPisos:int
    __cantidadDeptos:int
    __departamentos:list

    def __init__(self,idEd,nomEd,dir,nomEm,canP,canD):
        self.__idEdificio=idEd
        self.__nombre=nomEd
        self.__direccion=dir
        self.__nombreEmpresa=nomEm
        self.__cantidadPisos=canP
        self.__cantidadDeptos=canD
        self.__departamentos=[]

    def agregarDepartamento(self,xidD,xidE,xnom,xnump,xnumd,xcand,xcanb,xsup):
        self.__departamentos.append(Departamento(xidD,xidE,xnom,xnump,xnumd,xcand,xcanb,xsup))

    def getIdEdificio(self):
        return self.__idEdificio

    def getNombreEdificio(self):
        return self.__nombre

    def getDireccion(self):
        return self.__direccion

    def getNombreEmpresa(self):
        return self.__nombreEmpresa

    def getCantidadPisos(self):
        return self.__cantidadPisos

    def getCantidadDeptos(self):
        return self.__cantidadDeptos

    def listarPropietariosDepartamentos(self):
        for undepartamento in self.__departamentos:
            print(f"Departamento {undepartamento.getIdDepto()} - {undepartamento.getNombrePropietario()}")

    def getSuperficieTotal(self):
        acum:float=0
        for undepartamento in self.__departamentos:
            acum+=undepartamento.getSuperficie()
        return acum

    def existePropietario(self,xnom):
        band=False
        i=0
        while band is False and i<len(self.__departamentos):
            if self.__departamentos[i].getNombrePropietario()==xnom:
                band= True
            else:
                i+=1
        return band

    def getSuperficieDeptosPropietario(self,xnom):
        acum=0.0
        for undepartamento in self.__departamentos:
            if undepartamento.getNombrePropietario()==xnom:
                acum+=undepartamento.getSuperficie()
        return acum
    
    def existeNumPiso(self,xnumP):
        band=False
        i=0
        while band is False and i<len(self.__departamentos):
            if self.__departamentos[i].getNumeroPiso()==xnumP:
                band= True
            else:
                i+=1
        return band

    def listarDepartamentosConCondiciones(self,xnumP):
        cont=0
        for undepartamento in self.__departamentos:
            if undepartamento.getNumeroPiso()==xnumP:
                if undepartamento.getCantidadBanios()>1 and undepartamento.getCantidadDormitorios()==3:
                    print(undepartamento)
                    cont+=1
        return cont


class GestorDeEdificios:
    __listaEdificios:list

    def __init__(self):
        self.__listaEdificios=[]

    def agregarEdificio(self,unedificio):
        self.__listaEdificios.append(unedificio)

    def cargarEdificios(self):
        with open(r"Ejercicio 1\EdificioNorte.csv", 'r') as archivo:
            reader = csv.reader(archivo, delimiter=";")
            xedificio = None
            for fila in reader:
                # Verificar y corregir si la fila de edificios tiene un campo extra vacío al final
                if len(fila) == 7 and not fila[-1]:
                    fila = fila[:-1]
                
                if len(fila) == 6:
                    # Línea de edificio
                    xedificio = Edificio(int(fila[0]), fila[1], fila[2], fila[3], int(fila[4]), int(fila[5]))
                    self.agregarEdificio(xedificio)
                elif len(fila) == 8 and xedificio is not None:
                    # Línea de departamento
                    xedificio.agregarDepartamento(int(fila[0]), int(fila[1]), fila[2], int(fila[3]), int(fila[4]), int(fila[5]), int(fila[6]), float(fila[7]))
                else:
                    print("Error en la línea del archivo CSV:", fila)

    def cantidadEdificios(self):
        print(len(self.__listaEdificios))

    def mostrarPropietarios(self,xnom):
        band = False
        i=0
        while band is False and i<len(self.__listaEdificios):
            if self.__listaEdificios[i].getNombreEdificio()==xnom:
                self.__listaEdificios[i].listarPropietariosDepartamentos()
                band=True
            else:
                i+=1
        assert band is True

    def mostrarSuperficieTotalEdificio(self,xid):
        band = False
        i=0
        while band is False and i<len(self.__listaEdificios):
            if self.__listaEdificios[i].getIdEdificio()==xid:
                print("La superficie total cubierta es: ",self.__listaEdificios[i].getSuperficieTotal())
                band=True
            else:
                i+=1
        assert band is True

    def mostrarSuperficieTotalDepartamento(self,xnom):
        band=False
        for unedificio in self.__listaEdificios:
            if unedificio.existePropietario(xnom) is True:
                print(f"Es propietario de departamento/s en el edificio {unedificio.getIdEdificio()}")
                print(f"La superficie total de dichos deptos es {unedificio.getSuperficieDeptosPropietario(xnom)}")
                print(f"Que representa el %{round((unedificio.getSuperficieDeptosPropietario(xnom)*100)/unedificio.getSuperficieTotal(),2)} de la superficie total del edificio\n")
                band=True
        assert band is True

    def mostrarDepartamentosConCondiciones(self,xnumP):
        band= False
        for unedificio in self.__listaEdificios:
            if unedificio.existeNumPiso(xnumP) is True:
                cantidad=unedificio.listarDepartamentosConCondiciones(xnumP)
                print(f"\nPor lo tanto {cantidad} departamentos cumplen esas condiciones en el edificio {unedificio.getIdEdificio()}\n")
                band=True
        assert band is True
        
        
def test():
    Ge=GestorDeEdificios()
    Ge.cargarEdificios()
    bandera=False
    while bandera==False:
        print("""
                                    Menú De Opciones
                    [1] Ingresa nombre de edificio para conocer propietarios de sus departamentos
                    [2] Conocer superficie total cubierta de un edificio
                    [3] Conocer superficie total de departamento/s de un propietario
                    [4] Ingresa numero de piso para conocer deptos con mas de un baño y 3 dormitorios
                    [0] SALIR""")
        opcion=int(input("Ingresa la opcion: "))
        if opcion==1:
            try:
                nombreOp1=input("Ingresa el nombre del edificio: ")
                Ge.mostrarPropietarios(nombreOp1)
            except AssertionError:
                print("Error. No existe un edificio con ese nombre")

        elif opcion==2:
            try:
                idOp2=int(input("Ingresa la ID del edificio: "))
                Ge.mostrarSuperficieTotalEdificio(idOp2)
            except ValueError:
                print("Error. Se esperaba un numero entero")
            except AssertionError:
                print("Error. No existe un edificio con esa ID")

        elif opcion==3:
            try:
                nombreOp3=input("Ingresa el nombre del propietario: ")
                Ge.mostrarSuperficieTotalDepartamento(nombreOp3)
            except AssertionError:
                print("Error. No existe un propietario con ese nombre")

        elif opcion==4:
            try:
                pisoOp4=int(input("Ingresa el numero de piso: "))
                Ge.mostrarDepartamentosConCondiciones(pisoOp4)
            except ValueError:
                print("Error. Se esperaba un numero entero")
            except AssertionError:
                print("Error. No existe ese numero de piso para ningun departamento")
        elif opcion==0:
                print("Hasta luego.")
                bandera=True
        else:
            print("Opcion Invalida!")

        
        


if __name__=="__main__":
    test()

        