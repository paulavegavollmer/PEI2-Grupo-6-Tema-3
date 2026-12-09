
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# NOTAS DE CÓDIGO:
# bg = background color, fg= foreground color pad(x/y)= ancho de separación
# color por defecto de letra es negro
# geometry= tamaño ventana (píxeles), fill= relleno (dice el eje), expand= expandir (boleano), side= lado en el que está
# tk.Frame= marco, tk.Label= etiqueta, tk.Button= botón, relief= relieve del botón (flat - plano)
# el .pack refiere al elemento entero

class GUI:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Telemetría de AERO-PY")
        self.ventana.geometry("1500x1000")
# Creamos la ventana principal: geometry(tamaño) 1500x1000 píxeles y título "Telemetría de AERO-PY" 

        # -------------------------------------
        # MENU LATERAL
        # -------------------------------------

        self.menu = tk.Frame(ventana, bg="#561651", width=350)
        self.menu.pack(side="left", fill="y")
        self.menu.pack_propagate(False)

        # Titulo del menu
        self.titulo = tk.Label(self.menu, text="TELEMETRÍA \n DE \n AERO-PY", bg="#561651", 
                               fg="white",font=("Sitka Text", 20, "bold"))
        self.titulo.pack(pady=30)

        # -------------------------------------
        # DISPLAY GRÁFICAS
        # -------------------------------------

        self.contenido = tk.Frame(ventana, bg="white")
        self.contenido.pack(side="right",fill="both",expand=True)

        # Titulo de la grafica mostrada

        self.titulo_grafica = tk.Label(self.contenido, text="Selecciona una gráfica", 
                                       bg="white", fg="#561651", font=("Arial", 25, "bold"))
        self.titulo_grafica.pack(pady=15)
# se pone en la parte de contenido porque se llama así en la función pone self.contenido, se enseña ahí

        # -------------------------------------
        # REGISTRO DE GRAFICAS
        # -------------------------------------

        self.graficas = {}

        # Referencias para mantener vivos los objetos
        self.canvas_actual = None
        self.figura_actual = None

    # -----------------------------------------
    # AÑADIR UNA GRAFICA AL MENU
    # -----------------------------------------

    def add_graph(self, nombre, figura):
        self.graficas[nombre] = figura
        boton = tk.Button(self.menu, text=nombre, bg="#D6ABDB", fg="white", 
                          activebackground="#F0A3EB", activeforeground="white",
                          font=("Arial", 14), relief="flat", 
                          command=lambda n=nombre: self.show_graph(n))
        boton.pack(fill="x", padx=12, pady=12)
# la función crea una lista de gráficas con el nombre y la figura y se crea un botón asociado a cada uno

    # -----------------------------------------
    # MOSTRAR UNA GRAFICA
    # -----------------------------------------

    def show_graph(self, nombre):
        if self.canvas_actual is not None:
            self.canvas_actual.get_tk_widget().destroy()

        # Recuperar figura
        figura = self.graficas[nombre]

        self.figura_actual = figura

        # Actualizar titulo
        self.titulo_grafica.config(text=nombre)

        # Insertar figura original en Tkinter
        self.canvas_actual = FigureCanvasTkAgg(figura, master=self.contenido)
        self.canvas_actual.draw()
        self.canvas_actual.get_tk_widget().pack(fill="both", expand=True)
# el if elimina una figura anterior si existe, luego toma la figura asociada al nombre del boton al que se ha dado 
# la establece de referencia, acutaliza el título y la inserta en el centro. la dibuja (.draw()) y le dice que la expanda



# ---------------------------------------------
# IMPORTACION DE GRAFICAS
# ---------------------------------------------
from graficas_proy2 import fig_1
from graficas_proy2 import fig_2
from graficas_proy2 import fig_3
from graficas_proy2 import fig_4
from graficas_proy2 import fig_5
from graficas_proy2 import fig_6
# Importamos la figura del fichero de gráficas como si fuera una función


# --------------------------------------------- 
# EJECUCION DE LA GUI
# ---------------------------------------------

if __name__ == "__main__":
    ventana = tk.Tk()
    app = GUI(ventana)

    app.add_graph("Balance de masas", fig_1)
    app.add_graph("Calibración del motor", fig_2)
    app.add_graph("Perfil atmosférico", fig_3)
    app.add_graph("Búsqueda del \n régimen transónico", fig_4)
    app.add_graph("Acelerómetro virtual", fig_5)
    app.add_graph("Altitud apogeo", fig_6)
    ventana.mainloop()
# Se llama a enseñar la figura con app.add_graph y se al llamar se genera la gui de esa figura