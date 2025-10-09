
class Menu:
    def __init__(self,manBenef,manBecas):
        self.Manejadorbeneficiarios=manBenef
        self.Manejadorbecas=manBecas
    
    def MostrarMenu(self):
        print("------ Menú de opciones ------")
        print("A. Buscar info de Becas ")
        print("B. Buscar por dni")
        print("C. Listar Beneficiarios")
        print("D. Estudiantes sin beca")
        print("E. Mostrar datos")
        print("F. Finalizar")
        
    def buscarinfo(self):
        tipo=str(input("Ingrese el tipo de la beca a buscar: "))
        importetotal=0
        encontrado=False
        print(f"\nLos beneficiarios de la beca de {tipo} son:\n")
        for beca in self.Manejadorbecas.get_listaaBecas():  
            for beneficiario in self.Manejadorbeneficiarios.get_listaBenef():
                if beneficiario.get_idbecab() == beca.get_idbeca() and beca.get_tipo().lower()==tipo.lower():
                    encontrado=True
                    print(f"Nombre: {beneficiario.get_nombre()} {beneficiario.get_apellido()}\n")
            if encontrado== False:
                print(f"No se encontraron beneficiaros de la beca {tipo}")
            
    def bucardni(self):
        dni=int(input("Ingrese DNI a buscar:"))
        encontrado=False
        for beneficiario in self.Manejadorbeneficiarios.get_listaBenef():
            if beneficiario.get_dni()==dni:
                encontrado=True
                print(f"\nEl beneficiario con DNI ({dni}) es:")
                print(f"Nombre: {beneficiario.get_nombre()}")
                print(f"Apellido: {beneficiario.get_apellido()}")
                print(f"Carrera: {beneficiario.get_carrera()}")
                print(f"Facultad: {beneficiario.get_facu()}")
                print("----------------------")
                for beca in self.Manejadorbecas.get_listaaBecas():
                    if beca.get_idbeca()==beneficiario.get_idbecab():
                        print(f"Tipo: {beca.get_tipo()}")
                        print(f"Importe: ${beca.get_importe()}")
                        print("-----------------------------")
        if encontrado== False:
                    print(f"No se encontro un beneficiario con DNI: {dni}")
                    
    def sinbecas(self):
        tipo_beca = input("Ingrese tipo de beca a buscar: ").lower()
        for beneficiario in self.Manejadorbeneficiarios.get_listaBenef():
            if beneficiario.get_promedio() > 8:
                tiene_beca = False
                for beca in self.Manejadorbecas.get_listaaBecas():
                    if beca.get_tipo().lower() == tipo_beca and beca.get_idbeca() == beneficiario.get_idbecab():
                        tiene_beca = True
                if tiene_beca==False:
                    print(f"Nombre: {beneficiario.get_nombre()}")
                    print(f"Apellido: {beneficiario.get_apellido()}")
                    print(f"Carrera: {beneficiario.get_carrera()}")
                    print(f"Facultad: {beneficiario.get_facu()}")
                    print("----------------------")                   
                    
    def opciones(self):
        self.Manejadorbeneficiarios.cargar()
        self.Manejadorbecas.cargar()
        bandera=True
        while bandera==True:
            self.MostrarMenu()
            opcion=str(input("Ingrese la opcion correspondiente:  "))
            if opcion=="A":
                print("\nOpcion A\n")
                self.buscarinfo()
            if opcion =="B":
                print("Opción B:\n")
                self.bucardni()
            if opcion== 'C':
                print ("Opción C\n")
                self.Manejadorbeneficiarios.listarOrdenados()      
            if opcion=='D':
                print("Opción D\n")
                self.sinbecas()
            if opcion=='E':
                print("Se mostraran los datos de los benefeciarios:\n")
                self.Manejadorbeneficiarios.mostrar()
                print("===================================")
                print("Se mostraran los datos de las becas:\n")
                self.Manejadorbecas.mostrar()
            if opcion=='F':
                print("Opcion F\n")
                bandera=False
            