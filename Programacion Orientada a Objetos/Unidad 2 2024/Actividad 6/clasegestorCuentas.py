import csv
from claseCuenta import Cuenta
import numpy as np

class GestorCuentas:
    __cantidad: int
    __dimension: int
    __incremento: int
    __arregloCuentas: np.ndarray
    def __init__(self):
        self.__cantidad=0
        self.__dimension=3
        self.__incremento=1
        self.__arregloCuentas=np.empty(self.__dimension,dtype=Cuenta)
    def agregarCuenta(self,cuenta):
        if self.__cantidad==self.__dimension:
            self.__dimension+=self.__incremento
            self.__arregloCuentas.resize(self.__dimension)
        self.__arregloCuentas[self.__cantidad]=cuenta
        self.__cantidad+=1
        
    def cargarArc(self):
        archivo=open("cuentasBilletera.csv",'r')
        bandera=False
        reader=csv.reader(archivo,delimiter=',')
        for fila in reader:
            if bandera is False:
                bandera=True
            else:
                self.agregarCuenta(Cuenta(str(fila[0]),str(fila[1]),int(fila[2]),int(fila[3]),float(fila[4]),int(fila[5])))
        archivo.close()
    def mostrar(self):
        for cuenta in self.__arregloCuentas:
            print(cuenta)
            
    def obtenerPos(self,dni):
        i=int(0)
        bandera=False
        posicion=int(-1)
        while i<len(self.__arregloCuentas) and bandera is False:
            if self.__arregloCuentas[i].getDni()==dni:
                posicion=i
                bandera=True
            else:
                i+=1
        
        return posicion
    def obtenerPoscvu(self,cvu):
        i=int(0)
        bandera=False
        posicion=int(-1)
        while i<len(self.__arregloCuentas) and bandera is False:
            if self.__arregloCuentas[i].getCvu()==cvu:
                posicion=i
                bandera=True
            else:
                i+=1
        
        return posicion
    
    def mostrardatos(self,gt):
        dni=int(input("Ingrese DNI del cliente: "))
        pos=self.obtenerPos(dni)
        if pos !=-1:
            apell=self.__arregloCuentas[pos].getApellido()
            nombre=self.__arregloCuentas[pos].getNombre()
            telefo=self.__arregloCuentas[pos].getTelefono()
            cvu=self.__arregloCuentas[pos].getCvu()
            saldo=self.__arregloCuentas[pos].getSaldo()
            porcentaje=self.__arregloCuentas[pos].getPorcentaje()
            print(f"Apellido: {apell}\nNombre: {nombre}\nTelefono: {telefo}\nCVU: {cvu}\nPorcentaje: {porcentaje}")
            gt.actualizarsaldo(cvu,saldo)
            
    def mostrardatos2(self,gt):
        cvu=int(input("Ingrese CVU del cliente: "))
        pos=self.obtenerPoscvu(cvu)
        if pos !=-1:
            saldo=float(self.__arregloCuentas[pos].getSaldo())
            print(f"El saldo actual es: {saldo:.2f}")
            gt.actualizarsaldo(cvu,saldo)
            
    def actualizarporcentaje(self):
        nuevo1=int(input("Ingrese el nuevo porcentaje anual: "))
        nuevo=(nuevo1)
        Cuenta.setPorcentaje(nuevo)
    def actualizarsaldo(self):
        porcentaje = float((Cuenta.getPorcentaje() / 365))
        print(f"Se incrementara un {porcentaje:.2f} al saldo de cada cuenta")
        for cuenta in self.__arregloCuentas:
            cuenta.setSaldo(porcentaje)
        print("Finalizado")
        
    def crearcsv(self):
        archivo= open("Gabi.csv", "w", newline="")
        writer = csv.writer(archivo, delimiter=",")
        writer.writerow(["DNI","Apellido","Nombre","Telefono","CVU","Saldo","Porcentaje"])
        for cuenta in self.__arregloCuentas:
            writer.writerow([cuenta.getDni(),cuenta.getApellido(),cuenta.getNombre(),cuenta.getTelefono(),cuenta.getCvu(),cuenta.getSaldo(),cuenta.getPorcentaje()])
        print("El archivo ha sido creado.")
        
    
