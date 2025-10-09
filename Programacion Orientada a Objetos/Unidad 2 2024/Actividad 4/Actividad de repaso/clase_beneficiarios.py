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