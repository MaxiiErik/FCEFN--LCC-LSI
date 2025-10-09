import csv
import numpy as np

class Cliente:
    def __init__(self, nombre, apellido, dni, nrotarj, saldoAnt):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__dni = dni
        self.__nrotarjeta = nrotarj
        self.__saldoant = saldoAnt

    def get_nombre(self):
        return self.__nombre

    def get_apellido(self):
        return self.__apellido

    def get_dni(self):
        return self.__dni

    def get_nrotar(self):
        return self.__nrotarjeta

    def get_saldoant(self):
        return self.__saldoant
    
    def set_saldoant(self, saldo):
        self.__saldoant = saldo

    def __str__(self):
        return (f"Nombre: {self.__nombre}\nApellido: {self.__apellido}\nDNI: {self.__dni}\nNumero de Tarjeta: {self.__nrotarjeta}\nSaldo Anterior: {self.__saldoant}\n==================\n")

class Movimiento:
    def __init__(self, nrotarj, fecha, descripcion, tipoMov, importe):
        self.__nrotarj = nrotarj
        self.__fecha = fecha
        self.__descripcion = descripcion
        self.__tmov = tipoMov
        self.__importe = importe

    def get_nrotar(self):
        return self.__nrotarj

    def get_fecha(self):
        return self.__fecha

    def get_descripcion(self):
        return self.__descripcion

    def get_tipoMov(self):
        return self.__tmov

    def get_importe(self):
        return self.__importe

    def __str__(self):
        return (f"Numero de Tarjeta: {self.__nrotarj}\nFecha: {self.__fecha}\nDescripción: {self.__descripcion}\nTipo de movimiento: {self.__tmov}\n________________________\n")

class Gestor_Clientes:
    def __init__(self):
        self.__listaClientes = []
        
    def cargaDatos(self):
        with open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Practica Operativa 1\ClientesAbril2024.csv", 'r') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            next(reader)
            for fila in reader:
                nombre, apellido, dni, numTarjeta, saldo_anterior = fila
                cliente = Cliente(str(nombre), str(apellido), int(dni), int(numTarjeta), float(saldo_anterior))
                self.__listaClientes.append(cliente)
        archivo.close()

    def buscarClienteDNI(self, gestor_movimientos):
        dni = int(input("Ingrese el DNI del cliente a buscar: "))
        bandera = False
        for cliente in self.__listaClientes:
            if cliente.get_dni() == dni:
                bandera = True
                print(f"Cliente: {cliente.get_nombre()} {cliente.get_apellido()}")
                saldo_anterior = cliente.get_saldoant()
                print(f"Saldo anterior: {saldo_anterior}")
                print("Movimientos:")
                print("Fecha\t\tDescripción\t\t\tImporte\t\t\t\tTipoMovimiento")
                for movimiento in gestor_movimientos.get_lista():
                    if movimiento.get_nrotar() == cliente.get_nrotar(): 
                        print(f"{movimiento.get_fecha()}\t\t{movimiento.get_descripcion()}\t\t{movimiento.get_importe()}                          {movimiento.get_tipoMov()}")
                        if movimiento.get_tipoMov() == 'C':
                            saldo_anterior += movimiento.get_importe()
                        if movimiento.get_tipoMov() == 'P':
                            saldo_anterior -= movimiento.get_importe()
                cliente.set_saldoant(saldo_anterior) 
                print(f"Saldo actualizado : {saldo_anterior}")

        if  bandera == False:
            print("Cliente no encontrado")
        

    def clientesabril (self, gestor_movimientos):
        num_tarjeta = input("Ingrese el número de tarjeta: ")

        cliente_encontrado = False

        for cliente in self.__listaClientes:
            if cliente.get_nrotar() == num_tarjeta:
                cliente_encontrado = True
                movimientos_abril = False
                while movimientos_abril==False:
                    for movimiento in gestor_movimientos.get_lista():
                        if movimiento.get_nrotar() == num_tarjeta:
                            fecha_movimiento = movimiento.get_fecha()
                            if fecha_movimiento.split("/")[1] == "4" and fecha_movimiento.split("/")[2] == "2024":
                                movimientos_abril = True
                                

                if movimientos_abril == False:
                    print(f"Apellido: {cliente.get_apellido()}")
                    print(f"Nombre: {cliente.get_nombre()}")
                else:
                    print("El cliente tuvo movimientos durante el mes de abril de 2024.")

        if  cliente_encontrado== False:
            print("No se encontró ningún cliente con el número de tarjeta ingresado.")



class Gestor_Movimientos:
    def __init__(self):
        self.__movimientos = np.array([])

    def cargaDatos(self):
        with open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Practica Operativa 1\MovimientosAbril2024.csv", "r") as archivo:
            reader = csv.reader(archivo, delimiter=';')
            next(reader)
            for fila in reader:
                numTarjeta, fecha, descripcion, tipoMovto, importe = fila
                movimiento = Movimiento(int(numTarjeta), str(fecha), str(descripcion), str(tipoMovto), float(importe))
                self.__movimientos = np.append(self.__movimientos, movimiento)
        archivo.close()

    def get_lista(self):
        return self.__movimientos
    

if __name__ == '__main__':
    gestor_clientes = Gestor_Clientes()
    gestor_clientes.cargaDatos()
    gestor_movimientos = Gestor_Movimientos()
    gestor_movimientos.cargaDatos()
    band=True
    # Menú de opciones
    while band==True:
        print("------------Menú de opciones--------")
        print("1. Buscar información de cliente por DNI")
        print("2. Buscar por numero de tarjeta")

        opcion = input("Ingrese una opción: ")

        if opcion == "1":
            gestor_clientes.buscarClienteDNI(gestor_movimientos)
        elif opcion == "2":
            gestor_clientes.clientesabril(gestor_movimientos)
        else:
            print("Opción no válida. Por favor, ingrese una opción válida.")
