# Se importan librerias necesarias y la clase Jugador
from Jugador import Jugador
import json
from datetime import datetime

class gestorJugador:
    # La lista de jugadores se inicializa vacía
    __lista: list
    def __init__ (self):
        # Inicializa la lista de jugadores
        self.__lista = []
        
        
    # Este método agrega un nuevo jugador a la lista de jugadores y lo guarda en un archivo JSON.
    # Crea un objeto Jugador con los parámetros recibidos, lo agrega a la lista de jugadores y lo guarda en el archivo JSON.
    def insertar(self, jugador, dificultad, puntaje):
            archivo = open("pysimonpuntajes.json","r+")
            try:
                # Intenta cargar los datos del archivo JSON en una variable data
                data = json.load(archivo)   
            except json.JSONDecodeError:
                # Si el archivo está vacío, se crea una lista vacía
                data = [] 
            fecha = datetime.now().strftime('%d/%m/%y')
            hora = datetime.now().strftime('%H:%M:%S')
            player = Jugador(jugador, fecha, hora, dificultad, puntaje)
            self.__lista.append(player)
            # Convierte el objeto Jugador a un diccionario y lo agrega a la lista data
            data.append(player.to_dict())
            archivo.seek(0)
            json.dump(data, archivo, indent=4)
            # Trunca el archivo para eliminar cualquier contenido adicional
            archivo.truncate()
            archivo.close()

    # Este metodo intenta cargar los datos del archivo JSON, crea objetos Jugador con los datos leídos y los agrega a la lista de jugadores.
    # Si el archivo está vacío, se muestra un mensaje de error.
    def leer(self):
        archivo = open("pysimonpuntajes.json","r+")
        try:
            data = json.load(archivo)
            self.__lista = []
            for item in data:
                jugador = Jugador(item["nombre"], item["fecha"], item["hora"], item["dificultad"], item["puntaje"])
                self.__lista.append(jugador)
        except json.JSONDecodeError:
            # Si el archivo está vacío, se muestra un mensaje de error
            print("No hay datos en el archivo")
        finally:
            # Cierra el archivo
            archivo.close() 
        # Ordena la lista de jugadores en orden descendente
        self.__lista.sort(reverse=True)
    
    
    # Este método devuelve la lista de jugadores después de cargar los datos del archivo JSON.
    def getLista(self):
        # Llama al método leer() para cargar los datos del archivo JSON en la lista de jugadores
        self.leer()
        return self.__lista