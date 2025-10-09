# Se importan las librerias necesarias.
from tkinter import Tk, ttk
from tkinter import *
import tkinter as tk
from gestorJugador import gestorJugador
import random
import time

class App:
    def __init__(self) -> None:
        # Atributos de la clase App
        self.__bandera = False  # bandera para indicar si el juego ha empezado
        self.__ventana = Tk()   # ventana principal de la aplicación
        self.__ventana.geometry('350x100')  # tamaño de la ventana
        self.__ventana.resizable(0, 0)  # deshabilita el redimensionamiento de la ventana
        self.__ventana.title("Ingrese su nombre")  # título de la ventana

        # Atributos para el juego
        self.__aciertos = 0  # número de aciertos del jugador
        self.timer = 0  # timer para el juego
        self.__usuario = StringVar()  # variable para almacenar el nombre del jugador

        # Creación de la interfaz de usuario
        self.labelframe = LabelFrame(self.__ventana, text="Nombre del Jugador") #Se crea el primer labe, que poseerá los datos de inicio de sesión
        self.labelframe.pack(fill=BOTH, expand=True)  #Se carga dentro de la ventana

        self.label = Label(self.labelframe, text="Jugador: ") #Se crea la label que mostrará "Jugador"
        self.label.pack(side=LEFT) #Se carga dentro del frame

        self.texto = Entry(self.labelframe, textvariable=self.__usuario, width=30) #Se crea una entrada de datos para guardar el usuario
        self.texto.pack(side=LEFT)  #Se carga el mismo dentro del frame

        self.boton = Button(self.labelframe, text="Iniciar Juego", width=10, command=self.juego, state=DISABLED) #Se crea un botón para comenzar el juego (está desactivado hasta que el usuario ingrese algo en el Entry de nombre de usuario)
        self.boton.pack(side=BOTTOM)  #Se carga el botón dentro del frame

        # Asigna un evento de teclado para verificar si el usuario ha ingresado un nombre
        self.texto.bind("<KeyRelease>", self.check_usuario)

        # Inicia el bucle principal de la aplicación
        self.__ventana.mainloop()
        
        
    def juego(self):
        # Oculta la ventana principal y crea una nueva ventana para el juego
        self.__ventana.withdraw()
        self.__juego = Toplevel()
        self.__juego.geometry('800x800') # tamaño de la ventana
        self.__juego.title("Simón Dice") # título de la ventana
        self.__juego.resizable(0, 0) # deshabilita el redimensionamiento de la ventana

        # Establece protocolos para cerrar la ventana principal y la ventana del juego
        self.__ventana.protocol("WM_DELETE_WINDOW", self.destruirTodo)
        self.__juego.protocol("WM_DELETE_WINDOW", self.destruirTodo)

        # Crea un menú para la ventana del juego
        self.__barraMenu = Menu(self.__juego)
        self.__menuArchivo = Menu(self.__barraMenu, tearoff=0)
        self.__menuArchivo.add_separator()
        self.__menuArchivo.add_command(label="Ver Puntajes", command=self.verPuntajes)
        self.__menuArchivo.add_command(label="Salir", command=self.Salir)
        self.__barraMenu.add_cascade(label="Archivo", menu=self.__menuArchivo)
        self.__juego.config(menu=self.__barraMenu)

        # Crea frames y labels para mostrar información del juego
        self.__frameLabel = LabelFrame(self.__juego, borderwidth=0, highlightthickness=0)
        self.__frameLabel.pack(fill=X)

        self.__frameDificultades = LabelFrame(self.__juego, borderwidth=0, highlightthickness=0)
        self.__frameDificultades.pack(fill=X)

        self.__frameSuperior = Frame(self.__juego) #Estos son los frames que contendrán los botones de colores
        self.__frameSuperior.pack(fill=BOTH, expand=True)

        self.__frameInferior = Frame(self.__juego) #Estos son los frames que contendrán los botones de colores
        self.__frameInferior.pack(fill=BOTH, expand=True)

        # Muestra el nombre del usuario y el número de aciertos
        self.__user = self.__usuario.get()
        self.__nombreUsuario = Label(self.__frameLabel, text=self.__user)
        self.__nombreUsuario.pack({'ipadx': 10, 'fill': tk.X}, side=tk.LEFT, padx=2, expand=True) #Divide el espacio dado por el frame, en espacios iguales

        self.__valor = Label(self.__frameLabel, text=self.__aciertos)
        self.__valor.pack({'ipadx': 10, 'fill': tk.X}, side=tk.LEFT, padx=5, expand=True) #Divide el espacio dado por el frame, en espacios iguales

        # Muestra la selección de dificultad
        self.__Dificultad = Label(self.__frameDificultades, text="Elija Dificultad")
        self.__Dificultad.pack({'ipadx': 10, 'fill': tk.X}, side=tk.LEFT, padx=5, expand=True)

        self.__dificultad_combobox = ttk.Combobox(self.__frameDificultades, values=["Principiante", "Experto", "Super Experto"])
        self.__dificultad_combobox.set("")
        self.__dificultad_combobox.state(['readonly'])
        self.__dificultad_combobox.pack({'ipadx': 10, 'fill': tk.X}, side=tk.LEFT, padx=5, expand=True)
        self.__dificultad_combobox.bind("<<ComboboxSelected>>", self.seleccionar_dificultad)

        # Crea canvas para mostrar los colores del juego
        self.__canvas_A = Canvas(self.__frameSuperior, bg="#FFD300", highlightthickness=5)
        self.__canvas_A.bind("<Button-1>", lambda event: self.check_input("A"))  #Asignar evento de clic a check_input

        self.__canvas_B = Canvas(self.__frameSuperior, bg="#FF0000", highlightthickness=5)
        self.__canvas_B.bind("<Button-1>", lambda event: self.check_input("B"))  #Asignar evento de clic a check_input

        self.__canvas_C = Canvas(self.__frameInferior, bg="#0000FF", highlightthickness=5)
        self.__canvas_C.bind("<Button-1>", lambda event: self.check_input("C"))  #Asignar evento de clic a check_input

        self.__canvas_D = Canvas(self.__frameInferior, bg="#00913F", highlightthickness=5)
        self.__canvas_D.bind("<Button-1>", lambda event: self.check_input("D"))  #Asignar evento de clic a check_input

        # Configura la separación de los canvas
        opts = {'ipadx': 10, 'ipady': 10, 'fill': tk.BOTH}
        self.__canvas_A.pack(side = tk.LEFT, **opts, padx=5, pady=5, expand = True)
        self.__canvas_B.pack(side = tk.RIGHT, **opts, padx=5, pady=5,expand = True)
        self.__canvas_C.pack(side = tk.LEFT, **opts, padx=5, pady=5, expand = True)
        self.__canvas_D.pack(side = tk.RIGHT, **opts, padx=5, pady=5, expand = True)

        # Inicializa variables para el juego
        self.__waiting_for_input = False
        self.__sequence = []
        self.__aciertos = 0
        self.__user_input = []

    def verPuntajes(self):
        # Crea un objeto gestorJugador para interactuar con la base de datos
        a = gestorJugador()

        # Crea una ventana emergente para mostrar las puntuaciones
        self.__puntuacion = Toplevel()

        # si el juego finaliza, inserta un nuevo registro
        if self.__bandera == True:
            if self.__juego.title() == "Game Over":
                a.insertar(self.__usuario.get(), self.__dificultad_combobox.get(), self.__aciertos)
            self.__bandera = False

        # Obtiene la lista de puntuaciones
        lista = a.getLista()

        # Configura la ventana emergente
        self.__puntuacion.grab_set()
        self.__puntuacion.title("Puntuaciones")
        self.__puntuacion.geometry("470x280")
        self.__puntuacion.resizable(0, 0)

        # Crea un frame para contener el treeview y el scrollbar
        self.__framePuntuación = LabelFrame(self.__puntuacion, text="Galería de Puntajes")
        self.__framePuntuación.grid(row=0, column=0, rowspan=2, sticky="nsew")

        # Crea un treeview para mostrar las puntuaciones
        self.treeview_puntuacion = ttk.Treeview(self.__framePuntuación)
        self.treeview_puntuacion.grid(row=0, column=0, sticky="nsew")

        # Crea un scrollbar para el treeview
        self.scrollbar = Scrollbar(self.__framePuntuación)
        self.scrollbar.grid(row=0, column=1, sticky="ns")

        # Configura el treeview y el scrollbar
        self.treeview_puntuacion.config(yscrollcommand=self.scrollbar.set)
        self.scrollbar.config(command=self.treeview_puntuacion.yview)

        # Define las columnas del treeview
        self.treeview_puntuacion["columns"] = ("Jugador", "Fecha", "Hora", "Dificultad", "Puntaje")

        # Configura las columnas del treeview
        self.treeview_puntuacion.column("#0", width=0, stretch=tk.NO)
        self.treeview_puntuacion.column("Jugador", anchor=tk.W, width=120, stretch=tk.NO)
        self.treeview_puntuacion.column("Fecha", anchor=tk.W, width=120, stretch=tk.NO)
        self.treeview_puntuacion.column("Hora", anchor=tk.W, width=80, stretch=tk.NO)
        self.treeview_puntuacion.column("Dificultad", anchor=tk.W, width=80, stretch=tk.NO)
        self.treeview_puntuacion.column("Puntaje", anchor=tk.W, width=50, stretch=tk.NO)

        # Define los títulos de las columnas del treeview
        self.treeview_puntuacion.heading("#0", text="", anchor=tk.W)
        self.treeview_puntuacion.heading("Jugador", text="Jugador", anchor=tk.W)
        self.treeview_puntuacion.heading("Fecha", text="Fecha", anchor=tk.W)
        self.treeview_puntuacion.heading("Hora", text="Hora", anchor=tk.W)
        self.treeview_puntuacion.heading("Dificultad", text="Dificultad", anchor=tk.W)
        self.treeview_puntuacion.heading("Puntaje", text="Puntaje", anchor=tk.W)

        # Inserta las puntuaciones en el treeview
        for fila in lista:
            hilera = [fila.getNombre(), fila.getFecha(), fila.getHora(), fila.getDificultad(), fila.getPuntaje()]
            self.treeview_puntuacion.insert("", tk.END, values=hilera)

        # Agrega un botón para cerrar la ventana emergente
        self.cerrar_button = Button(self.__framePuntuación, text="Cerrar", command=self.__puntuacion.destroy)
        self.cerrar_button.grid(row=1, column=0, columnspan=2, )

        # Centra el botón
        self.cerrar_button.grid_configure(padx=10, pady=10)

    # Funcion que permite salir del juego
    def Salir(self):
        self.__juego.destroy()
        self.__ventana.destroy()

    def check_usuario(self, event):
        # Verifica si el campo de usuario tiene algún valor
        if self.__usuario.get():
            # Si tiene valor, habilita el botón
            self.boton.config(state=NORMAL)
        else:
            # Si no tiene valor, deshabilita el botón
            self.boton.config(state=DISABLED)

    def destruirTodo(self):
        # Destruye la ventana del juego
        self.__juego.destroy()
        # Destruye la ventana principal
        self.__ventana.destroy()

    def seleccionar_dificultad(self, event):
        # Verifica la dificultad seleccionada en el combobox
        if self.__dificultad_combobox.get() == "Principiante":
            # Si la dificultad es "Principiante", verifica si existe un label de timer (esto se da por si el usuario cambia de experto o super experto a principiante)
            if hasattr(self, 'timer_label') and self.timer_label.winfo_exists():
                # Si existe, lo destruye
                self.timer_label.destroy()
            # Detiene el timer
            self.timer_running = False
            # Inicia el juego con la dificultad "Principiante"
            self.iniciar("Principiante")
        elif self.__dificultad_combobox.get() == "Experto":
            # Inicia el juego con la dificultad "Experto"
            self.iniciar("Experto")
        elif self.__dificultad_combobox.get() == "Super Experto":
            # Inicia el juego con la dificultad "Super Experto"
            self.iniciar("Super Experto")

    def iniciar(self, modo):
        # Inicializa la secuencia y la bandera
        self.__sequence = []
        self.__bandera = True
        # Detiene el timer si ya estaba corriendo
        if hasattr(self, 'timer_running') and self.timer_running:
            self.timer_running = False
        # Destruye el label de timer si existe
        if hasattr(self, 'timer_label') and self.timer_label.winfo_exists():
            self.timer_label.destroy()
        # Asigna eventos de click a los canvas
        self.__canvas_A.bind("<Button-1>", lambda event: self.check_input("A"))
        self.__canvas_B.bind("<Button-1>", lambda event: self.check_input("B"))
        self.__canvas_C.bind("<Button-1>", lambda event: self.check_input("C"))
        self.__canvas_D.bind("<Button-1>", lambda event: self.check_input("D"))
        # Inicializa el timer
        if hasattr(self, 'timer'):
            self.timer = 10
        # Dependiendo del modo, inicia la secuencia y el timer
        if modo == "Principiante":
            self.generarSecuencia(modo)
            self.play_sequence(modo)
        if modo == "Experto" or modo == "Super Experto":
            # Crea un label de timer
            self.timer_label = Label(self.__frameLabel, text="Tiempo: 10")
            self.timer_label.pack(side=TOP)
            self.timer_running = True
            self.timer = 10
            # Inicia el timer
            if not hasattr(self, 'timer_update_id') or not self.timer_update_id:
                self.timer_update_id = self.__juego.after(1000, self.update_timer)
            self.generarSecuencia(modo)
            self.play_sequence(modo)

    def generarSecuencia(self, modo):
        # Genera una secuencia aleatoria dependiendo del       
        if modo == "Principiante" or modo == "Experto":
            self.__sequence.append(random.choice(["A", "B", "C", "D"]))
        if modo == "Super Experto":
            for i in range(2):
                self.__sequence.append(random.choice(["A", "B", "C", "D"]))

    def update_timer(self):
        # Decrementa el timer cada segundo
        if self.timer_running:
            self.timer -= 1
            self.timer_label.config(text=f"Tiempo: {self.timer}")
            if self.timer > 0:
                self.__juego.after(1000, self.update_timer)  # decrementar timer cada 1 segundo
            else:
                self.game_over()  # Juego terminado

    def play_sequence(self, modo):
        # Reproduce la secuencia de colores dependiendo del modo
        if modo == "Experto" or modo =="Super Experto":
            for color in self.__sequence:
                # Enciende el color durante 0.2 segundos
                self.light_up([color])
                self.__juego.update()  # Actualiza la GUI para mostrar el cambio de color
                time.sleep(0.2)
                # Apaga el color durante 0.2 segundos
                self.turn_off([color])
                self.__juego.update()  # Actualiza la GUI para mostrar el cambio de color
                time.sleep(0.2)
            # Resetea la lista de entrada del usuario y espera a que el usuario ingrese su secuencia
            self.__user_input = []
            self.__waiting_for_input = True
            self.__juego.title("Turno del jugador")  # Establece el título de la ventana en "Turno del jugador"

        if modo == "Principiante":
            for color in self.__sequence:
                # Enciende el color durante 0.5 segundos
                self.light_up([color])
                self.__juego.update()  # Actualiza la GUI para mostrar el cambio de color
                time.sleep(0.5)
                # Apaga el color durante 0.5 segundos
                self.turn_off([color])
                self.__juego.update()  # Actualiza la GUI para mostrar el cambio de color
                time.sleep(0.5)
            # Resetea la lista de entrada del usuario y espera a que el usuario ingrese su secuencia
            self.__waiting_for_input = True
            self.__juego.title("Turno del jugador")  # Establece el título de la ventana en "Turno del jugador"
            self.__user_input = []
            
    def check_input(self, color):
        # Verifica si el usuario está esperando a ingresar su secuencia
        if self.__waiting_for_input:
            # Agrega el color ingresado por el usuario a la lista de entrada
            self.click_Jugador(color)
            self.__user_input.append(color)
            # Verifica si el usuario ha ingresado la secuencia correcta y si el timer no ha llegado a 0
            if hasattr(self, 'timer') and self.timer == 0 and self.__dificultad_combobox.get() == "Experto":
                self.timer = 10  # Resetea el timer
            elif self.__user_input != self.__sequence[:len(self.__user_input)] or (hasattr(self, 'timer') and self.timer == 0 and self.__dificultad_combobox.get() == "Experto"):
                self.game_over()  # Juego terminado
            # Verifica si el usuario ha ingresado toda la secuencia
            elif len(self.__user_input) == len(self.__sequence):
                self.__aciertos += 1
                self.__valor.config(text=self.__aciertos) # Actualiza el texto con los aciertos del usuario
                self.generarSecuencia(self.__dificultad_combobox.get()) # Genera otro elemento de la dificultad dada
                self.__juego.title("Turno de la máquina")  # Establece el título de la ventana en "Turno de la máquina"
                self.__waiting_for_input = False  # Establece la bandera en False
                self.timer = 10  # Resetea el timer
                self.play_sequence(self.__dificultad_combobox.get())  # Llama a play_sequence nuevamente para reproducir la próxima secuencia
                
                
    def game_over(self):
        # Detiene el timer y cambia el título de la ventana a "Game Over"
        self.timer_running = False
        self.__juego.title("Game Over")
        # Muestra los puntajes
        self.verPuntajes()
        # Resetea los aciertos y la secuencia
        self.__aciertos = 0
        self.__valor.config(text=self.__aciertos)
        self.__sequence = []
        self.__waiting_for_input = False
        # Destruye el label de timer si existe
        if self.__dificultad_combobox.get() == "Experto" and self.timer_label.winfo_exists():
            self.timer_label.destroy()
        # Limpia la selección de dificultad
        self.__dificultad_combobox.set("")

    def click_Jugador(self, boton):
        # Enciende y apaga el botón seleccionado
        self.light_up([boton])
        self.__juego.update()
        time.sleep(0.2)
        self.turn_off([boton])
        self.__juego.update()

    def light_up(self, colors):
        # Cambia el color de fondo de los botones seleccionados
        for color in colors:
            if color == "A":
                # Marrón oscuro
                self.__canvas_A.config(bg="#7C6600")
            elif color == "B":
                # Rojo oscuro
                self.__canvas_B.config(bg="#5D0000")
            elif color == "C":
                # Azul oscuro 
                self.__canvas_C.config(bg="#000040")
            elif color == "D":
                # Verde oscuro 
                self.__canvas_D.config(bg="#052222")
        self.__juego.update()

    def turn_off(self, colors):
        # Cambia el color de fondo de los botones seleccionados
        for color in colors:
            if color == "A":
                # Amarillo claro
                self.__canvas_A.config(bg="#FFD300")
            elif color == "B":
                # Rojo brillante
                self.__canvas_B.config(bg="#FF0000")
            elif color == "C":
                # Azul brillante 
                self.__canvas_C.config(bg="#0000FF")
            elif color == "D":
                # Verde brillante 
                self.__canvas_D.config(bg="#00913F")
        self.__juego.update()
