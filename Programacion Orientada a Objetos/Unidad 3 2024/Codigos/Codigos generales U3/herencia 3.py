class Persona:
    __nombre: str
    __dni: str
    def __init__(self,nombre,dni) -> None:
        self.__nombre=nombre
        self.__dni=dni
    def getNombre(self):
        return self.__nombre
    def getDni(self):
        return self.__dni

class Alumno(Persona):
    #Variables de clase
    __registro:str
    __materias: str
    def __init__(self, nombre, dni,registro,materias) -> None:
        super().__init__(nombre, dni)#Variables heredadas de la super clase
        #Variables de instancias propias de la clase.
        self.__registro=registro
        self.__materias=materias
        
    def mostrar (self):
        return print(f"Nombre: {self.getNombre()}\nDNI: {self.getDni()}\nRegistro: {self.__registro}\nMaterias: {self.__materias}")
        



class Profe(Persona):
    #Variables de clase
    __titulo: str
    __asginaturas: str
    def __init__(self, nombre, dni, titulo, asig) -> None:
        super().__init__(nombre, dni)
        self.__titulo=titulo
        self.__asginaturas=asig
    
    def mostrar(self):
        return print(f"Nombre: {self.getNombre()}\nDNI: {self.getDni()}\nTitulo: {self.__titulo}\nAsignaturas: {self.__asginaturas}")


if __name__ == '__main__':
    alumno1=Alumno('Jairo Acuña', 12345678 , 'E009-999', 'ANALisis, POO, Lengua y literatura')
    alumno1.mostrar()
    print("===========================================================")
    profe1=Profe('Lombardo Sosa Franco Giovanni', 7777777, 'Licenciado en analisis de pitos', 'Analisis de pitos 1')
    profe1.mostrar()
