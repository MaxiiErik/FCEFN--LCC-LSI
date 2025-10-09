from claseCliente import Cliente
import csv
class GestorClientes:
    __listaclientes: list
    def __init__(self) -> None:
        self.__listaclientes = []
    def cargarArchivo(self):
        bandera=False
        archivo= open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Practica Operativa 1 (Tema 2)\ClientesFarmaCiudad.csv")
        reader=csv.reader(archivo,delimiter=';')
        for fila in reader:
            if  bandera is False:
                bandera =True
            else:
                self.__listaclientes.append(Cliente(fila[0],fila[1],int(fila[2]),int(fila[3]),float(fila[4])))
        archivo.close()
    def mostrar(self):
        for cliente in self.__listaclientes:
            print(cliente)
            
    def obtenerPos(self,dnii):
        i=int(0)
        bandera=False
        posicion=int(-1)
        while i<len(self.__listaclientes) and bandera is False:
            if self.__listaclientes[i].getDni()==dnii:
                posicion=i
                bandera=True
            else:
                i+=1
        return posicion
    
    def Actualizarsaldo(self,Gmov):
        fecha:str
        desc:str
        imp:float
        tipo:str
        dniii=int(input("Ingrese DNI a buscar: "))
        pos=self.obtenerPos(dniii)
        if pos !=-1:
            numC=self.__listaclientes[pos].getNrocuenta()
            nya=self.__listaclientes[pos].getNombre()+" "+self.__listaclientes[pos].getApellido()
            saldoant=self.__listaclientes[pos].getSaldoant()
            print(f"""
                    Cliente: {nya}           Numero de Cuenta: {numC}
                    Saldo Anterior: ${saldoant}
                    Movimientos
                    Fecha           Descripcion             Importe         Tipo De Movimiento""")
            for j in range(Gmov._GestorMovimientos__cantidad):
                if Gmov._GestorMovimientos__listamovimientos[j].getNcuenta()==numC:
                    fecha=Gmov._GestorMovimientos__listamovimientos[j].getFecha()
                    desc=Gmov._GestorMovimientos__listamovimientos[j].getDescrip()
                    imp=Gmov._GestorMovimientos__listamovimientos[j].getImporte()
                    tipo=Gmov._GestorMovimientos__listamovimientos[j].getTipomov()
                    if tipo=='C':
                        saldoant+=imp
                    elif tipo=='P':
                        saldoant-=imp
                    print(f"""
                    {fecha}        {desc}             {imp}                {tipo}""")
            print(f"""
                    Saldo Actualizado: {saldoant}""")
        else:
            print("No existe un cliente con ese DNI")
    def mostrardatossinmov(self,gestMov):
        dni=int(input("Ingrese el dni del cliente: "))
        pos=self.obtenerPos(dni)
        if pos!=-1:
            numC=int(self.__listaclientes[pos].getNrocuenta())
            mov=bool(gestMov.obtenerMovimiento(numC))
            if mov is False:
                print(f"El usuario: {self.__listaclientes[pos].getNombre()} {self.__listaclientes[pos].getApellido()}, no tuvo movimientos en el mes de abril.\n")
            else:
                print(f"El usuario: {self.__listaclientes[pos].getNombre()} {self.__listaclientes[pos].getApellido()}, tuvo movimientos en el mes de abril.\n")
                
        else:
            print("No existe una cuenta con ese DNI\n")
    