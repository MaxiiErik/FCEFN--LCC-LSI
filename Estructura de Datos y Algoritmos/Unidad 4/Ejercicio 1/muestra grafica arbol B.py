import tkinter as tk
from arbolBB import ArbolBinarioBusqueda  # Tu clase de árbol binario
from nodo import Nodo  # La clase Nodo debe estar también correctamente implementada

class ArbolApp:
    def __init__(self, root):
        self.arbol = ArbolBinarioBusqueda()

        # Configurar ventana principal
        root.title("Visualización del Árbol Binario de Búsqueda")
        root.geometry("800x600")

        # Etiqueta y entrada para los valores
        self.label = tk.Label(root, text="Ingrese un valor:")
        self.label.pack()

        self.entry = tk.Entry(root)
        self.entry.pack()

        # Botones de acción para insertar y suprimir
        self.insert_btn = tk.Button(root, text="Insertar", command=self.insertar)
        self.insert_btn.pack()

        self.delete_btn = tk.Button(root, text="Suprimir", command=self.suprimir)
        self.delete_btn.pack()

        # Canvas para la visualización gráfica del árbol
        self.canvas = tk.Canvas(root, width=800, height=500, bg="white")
        self.canvas.pack()

        # Configuraciones de dibujo
        self.node_radius = 20
        self.x_spacing = 50
        self.y_spacing = 80

    def insertar(self):
        try:
            valor = int(self.entry.get())
            self.arbol.insertar(valor)
            self.entry.delete(0, tk.END)
            self.dibujar_arbol()  # Redibujar el árbol después de la inserción
        except ValueError:
            tk.messagebox.showerror("Error", "Ingrese un valor numérico válido.")

    def suprimir(self):
        try:
            valor = int(self.entry.get())
            self.arbol.suprimir(valor)
            self.entry.delete(0, tk.END)
            self.dibujar_arbol()  # Redibujar el árbol después de la supresión
        except ValueError:
            tk.messagebox.showerror("Error", "Ingrese un valor numérico válido.")

    def dibujar_arbol(self):
        # Limpiar el canvas
        self.canvas.delete("all")
        if self.arbol.raiz is not None:
            self.dibujar_nodo(self.arbol.raiz, 400, 50, 200)

    def dibujar_nodo(self, nodo, x, y, espacio):
        if nodo is not None:
            # Dibujar nodo
            self.canvas.create_oval(x - self.node_radius, y - self.node_radius,
                                    x + self.node_radius, y + self.node_radius,
                                    fill="lightblue")
            self.canvas.create_text(x, y, text=str(nodo.getDato()))

            # Dibujar las líneas e hijos izquierdos y derechos
            if nodo.getIzquierdo() is not None:
                self.canvas.create_line(x, y + self.node_radius, x - espacio, y + self.y_spacing - self.node_radius)
                self.dibujar_nodo(nodo.getIzquierdo(), x - espacio, y + self.y_spacing, espacio // 2)
            if nodo.getDerecho() is not None:
                self.canvas.create_line(x, y + self.node_radius, x + espacio, y + self.y_spacing - self.node_radius)
                self.dibujar_nodo(nodo.getDerecho(), x + espacio, y + self.y_spacing, espacio // 2)

# Crear ventana principal
root = tk.Tk()
app = ArbolApp(root)
root.mainloop()
