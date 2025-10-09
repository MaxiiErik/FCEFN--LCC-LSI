import csv

class Beneficiarios:
    #Variables de clase
    __dni=int
    __nombre= str
    __apellido= str
    __carrera= str
    __facu= str
    __año= int
    __promedio= float
    __idBeca= int
    
    def __init__(self,dni,nombre,apellido,carrera,facultad,año,prom,beca):
        self.__dni= dni
        self.__nombre= nombre
        self.__apellido=apellido
        self.__carrera=carrera
        self.__facu=facultad
        self.__año=año
        self.__promedio=prom
        self.__idBeca=beca
    
    def get_dni (self):
        return self.__dni
    def get_nombre(self):
        return self.__nombre
    def get_apellido(self):
        return self.__apellido
    def get_carrera(self):
        return self.__carrera
    def get_facu(self):
        return self.__facu
    def get_año(self):
        return self.__año
    def get_promedio(self):
        return self.__promedio
    def get_idbecab(self):
        return self.__idBeca
    
    def __str__(self):
        return (f"\nDNI:{self.__dni}\nNombre:{self.__nombre}\nApellido:{self.__apellido}\nCarrera:{self.__carrera}\nFacultad:{self.__facu}\nAño:{self.__año}\nPromedio:{self.__promedio}\nBeca:{self.__idBeca}\n=================")   
    def __gt__ (self,otra): 
        if self.__promedio== otra.__promedio:
            return self.__año > otra.__año
        else:
            return self.__promedio > otra.__promedio
        
class Beca:
    #Varibles de clase
    __idBeca= int
    __tipo= str #Las becas deben ser de este tipo:("Fotocopia, Transporte, Ayuda Económica, Residencia, Guardería y Jardín, Investigación")
    __importe= float
    
    def __init__(self,beca,tipo,importe):
        self.__idBeca=beca
        self.__tipo=tipo
        self.__importe=importe


    def __str__(self) -> str:
        return(f"Id:{self.__idBeca}\nTipo:{self.__tipo}\nImporte:${self.__importe}\n---------------------")
    def get_idbeca(self):
        return self.__idBeca
    def get_tipo(self):
        return self.__tipo
    
    def get_importe(self):
        return self.__importe


class ManejadorBeneficiarios:
    __listaBeneficiarios=[]
    def __init__(self) -> None:
        self.__listaBeneficiarios=[]
    
    def cargar(self):
        #Abre el archivo
        with open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Actividad 4\Actividad de repaso\becarios.csv",'r') as archivo1:
            #Lee el archivo
            lector=csv.reader(archivo1,delimiter=';')
            #Saltea la primera fila (encabezados) del archivo
            next(lector)
            #Cargar los datos del CSV a la lista
            for fila in lector:
                #Lectura de columnas
                dni,nombre,apellido,carrera_que_cursa,sigla_de_Facultad,año_que_cursa,promedio,idBeca=fila
                benef=Beneficiarios(int(dni),str(nombre),str(apellido),str(carrera_que_cursa),str(sigla_de_Facultad),int(año_que_cursa),float(promedio),int(idBeca))
                self.__listaBeneficiarios.append(benef)
        archivo1.close()
        
    def mostrar(self):    
        #Funcion Muestra  
        for i in range(len(self.__listaBeneficiarios)):
            print(self.__listaBeneficiarios[i])
            
    def get_listaBenef(self):
        return self.__listaBeneficiarios
    
    def listarOrdenados(self):
        lista_Ordenada=sorted(self.__listaBeneficiarios,reverse=True)
        for i in lista_Ordenada:
            print(i)
        

    
            
            
class ManejadorBecas:
    __listaBecas=[]
    def __init__(self) -> None:
        self.__listaBecas=[]
    def cargar (self):
        with open(r"D:\Documentos\Maxi ;)\&&Informatica\LCC\Segundo Año\Programacion Orientada a Objetos\Unidad 2 2023\Codigos\Actividad 4\Actividad de repaso\becas.csv",'r')as archivo:
            lector=csv.reader(archivo,delimiter=';')
            next(lector)
            for fila in lector:
                a,b,c=fila
                becas=Beca(int(a),str(b),float(c))
                self.__listaBecas.append(becas)
        archivo.close()
        
    def mostrar(self):    
        for i in range(len(self.__listaBecas)):
            print(self.__listaBecas[i])
            
    def get_listaaBecas(self):
        return self.__listaBecas
                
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
        importetotal=float(0)
        encontrado=False
        print(f"\nLos beneficiarios de la beca de {tipo} son:\n")
        for beca in self.Manejadorbecas.get_listaaBecas():  
            for beneficiario in self.Manejadorbeneficiarios.get_listaBenef():
                if beneficiario.get_idbecab() == beca.get_idbeca() and beca.get_tipo().lower()==tipo.lower():
                    encontrado=True
                    print(f"Nombre: {beneficiario.get_nombre()} {beneficiario.get_apellido()}\n")
                    importetotal+=float(beca.get_importe())
            
        if encontrado== False:
            print(f"No se encontraron beneficiaros de la beca {tipo}")
        else:
            print(f"El importe total es: ${importetotal}")
            
            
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
            if opcion=='E':
                print("Se mostraran los datos de los benefeciarios:\n")
                self.Manejadorbeneficiarios.mostrar()
                print("===================================")
                print("Se mostraran los datos de las becas:\n")
                self.Manejadorbecas.mostrar()
            if opcion=='F':
                print("Opcion F\n")
                bandera=False
            
if __name__ == '__main__':
    a=ManejadorBeneficiarios()
    b=ManejadorBecas()
    menu=Menu(a,b)
    menu.opciones()
    print("Nos vimo")
