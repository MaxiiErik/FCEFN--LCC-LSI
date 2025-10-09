import csv
from clase_beneficiarios import Beneficiarios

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