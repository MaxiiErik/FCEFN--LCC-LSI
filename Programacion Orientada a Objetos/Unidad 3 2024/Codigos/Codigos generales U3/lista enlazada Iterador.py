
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
    __profesor: Profesor
    __siguiente: object
    def __init__(self, profesor):
        self.__profesor=profesor
        self.__siguiente=None
    def setSiguiente(self, siguiente):
        self.__siguiente=siguiente
    def getSiguiente(self):
        return self.__siguiente
    def getDato(self):
        return self.__profesor

class Lista:
    __comienzo: Nodo
    __actual: Nodo
    __indice: int
    __tope: int
    def __init__(self):
        self.__comienzo=None
        self.__actual=None
        self.__indice=0
        self.__tope=0
    def __iter__(self):
        return self
    def __next__(self):
        if self.__indice==self.__tope:
            self.__actual=self.__comienzo
            self.__indice=0
            raise StopIteration
        else:
            self.__indice+=1
            dato = self.__actual.getDato()
            self.__actual=self.__actual.getSiguiente()
            return dato
    def agregarProfesor(self, profesor):
        nodo = Nodo(profesor)
        nodo.setSiguiente(self.__comienzo)
        self.__comienzo=nodo
        self.__actual=nodo
        self.__tope+=1
    def eliminarPorDNI(self, dni):
        aux=self.__comienzo
        encontrado = False
        if aux.getDato().getDNI()==dni:
            encontrado=True
            print('Encontrado y eliminado:\n'+str(aux.getDato()))
            self.__comienzo = aux.getSiguiente()
            self.__tope-=1
            del aux
        else:
            ant = aux
            aux = aux.getSiguiente()
            while not encontrado and aux != None:
                if aux.getDato().getDNI()==dni:
                    encontrado=True
                else:
                    ant = aux
                    aux=aux.getSiguiente()
            if encontrado:
                print('Encontrado y eliminado:\n'+str(aux.getDato()))
                ant.setSiguiente(aux.getSiguiente())
                self.__tope-=1
                del aux
            else:
                print('El DNI {}, no está en la lista'.format(dni))


def testLista():
    lista = Lista()
    profesor = Profesor(20201234, 'Moreno', 'Karina')
    lista.agregarProfesor(profesor)
    profesor = Profesor(11234432, 'Díaz', 'Mónica')
    lista.agregarProfesor(profesor)
    profesor = Profesor(31002008, 'Pusineri', 'Lucas')
    lista.agregarProfesor(profesor)
    for dato in lista:
        print('Datos del',dato)
    lista.eliminarPorDNI(11234432)
    print('Luego de Borrar')
    for dato in lista:
        print('Datos del',dato)


if __name__=='__main__':
    testLista()