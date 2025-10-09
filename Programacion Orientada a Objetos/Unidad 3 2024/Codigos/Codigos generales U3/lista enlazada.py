class Profesor:
    __dni: int  # Documento de identidad del profesor
    __apellido: str  # Apellido del profesor
    __nombre: str  # Nombre del profesor
    def __init__(self, dni, apellido, nombre) -> None:
        # Constructor que inicializa los atributos del profesor
        self.__dni = dni
        self.__apellido = apellido
        self.__nombre = nombre
    def getDNI (self):
        return self.__dni
    def __str__(self) -> str:
        # Método para mostrar la información del profesor y su cuenta
        return f"Profesor: \nApellido y Nombre: {self.__apellido} {self.__nombre}\nDni: {self.__dni}\n============================"

class Nodo:
    __profesor: Profesor #esto cambia
    __siguiente: object
    def __init__(self, profesor): #esto tambien
        self.__profesor=profesor #y este
        self.__siguiente=None
    def setSiguiente(self, siguiente):
        self.__siguiente=siguiente
    def getSiguiente(self):
        return self.__siguiente
    def getDato(self):
        return self.__profesor #este tambien

class Lista:
    __comienzo:Nodo #esto siempre es igual
    def __init__(self) -> None: ##esto siempre es igual
        self.__comienzo=None #esto siempre es igual
        
    def agregarProfesor(self,profesor):
        
        nodo=Nodo(profesor) #esto siempre es igual
        nodo.setSiguiente(self.__comienzo) #esto siempre es igual
        self.__comienzo=nodo #esto siempre es igual

    def listarDatos(self):
        aux=self.__comienzo
        while aux!=None:
            print(aux.getDato())
            aux=aux.getSiguiente()
            
    def eliminarporDNI(self,dni):
        
        aux=self.__comienzo
        encontrado=False
        if aux.getDato().getDNI()==dni:
            encontrado=True
            print(f"Encontrado: {aux.getDato()}")
            self.__comienzo=aux.getSiguiente()
            del aux
        else:
            ant=aux
            aux=aux.getSiguiente()
            while not encontrado and aux !=None:
                if aux.getDato().getDNI()==dni:
                    encontrado=True
                else:
                    ant=aux
                    aux=aux.getSiguiente()
            if encontrado:
                print(f"Encontrado: {aux.getDato()}")
                ant.setSiguiente(aux.getSiguiente())
            else:
                print(f"El DNI: {dni} no esta en la lista")

def testLista():
    
    lista = Lista()
    profesor = Profesor(20201234, 'Moreno', 'Karina')
    lista.agregarProfesor(profesor)
    profesor = Profesor(11234432, 'Díaz', 'Mónica')
    lista.agregarProfesor(profesor)
    profesor = Profesor(31002008, 'Pusineri', 'Lucas')
    lista.agregarProfesor(profesor)
    lista.listarDatos()
    """lista.eliminarporDNI(11234432)
    print('Luego de Borrar')
    lista.listarDatos()"""
    
    
if __name__=='__main__':
    testLista()