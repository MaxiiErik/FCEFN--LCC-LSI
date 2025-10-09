# Importacion de la libreria necesaria
from datetime import datetime

class Jugador:
    # Atributos de la clase Jugador
    __nombre: str  # nombre del jugador
    __fecha: datetime.date  # fecha de la partida
    __hora: datetime.time  # hora de la partida
    __puntaje: int  # puntaje obtenido
    __dificultad: str  # dificultad de la partida

    def __init__(self, nombre, fecha, hora, dificultad, puntaje) -> None:
        # Constructor de la clase Jugador
        # Inicializa los atributos con los valores pasados como parámetros
        self.__nombre = nombre
        self.__fecha = fecha
        self.__hora = hora
        self.__dificultad = dificultad
        self.__puntaje = puntaje

    def to_dict(self):
        # Convierte el objeto Jugador a un diccionario
        # Utilizado para serializar el objeto a JSON.
        return {
            "nombre": self.__nombre,
            "fecha": self.__fecha,
            "hora": self.__hora,
            "puntaje": self.__puntaje,
            "dificultad": self.__dificultad
        }

    def getNombre(self):
        return self.__nombre
    
    def getPuntaje(self):
        return self.__puntaje
    
    def getHora(self):
        return self.__hora
    
    def getFecha(self):
        return self.__fecha
    
    def getDificultad(self):
        return self.__dificultad
    
    def __gt__(self, other):
        return int(self.__puntaje) > int(other.__puntaje)