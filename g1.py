import tkinter as tk #Libreria para crear ventanas graficas.
from tkinter import messagebox #Sirve para mostrar ventanas emergentes.
import math #Libreria para hacer operaciones matematicas.

def mostrar_portada():
    print("\n")
    print("=========================================================")
    print("Universidad Nacional Autónoma de México")
    print("Facultad de Estudios Superiores Acatlan")
    print("29 de Mayo de 2026")
    print(" ")
    print("Generador de Matrices con Graficas y Digraficas")
    print(" ")
    print("Elaborado por:")
    print(" ")
    print("- Tapia Avila Alan Alberto")
    print("- Hernandez Olayo Luis Eduardo")
    print("- Zamudio Cano Brandon Jair")
    print("=========================================================")
    print(" ")

    input("Presiona ENTER para ingresar al programa...")

#Clase principal
class GraficoInteractivo:

    def __init__(self, root):

        self.root = root #Ventana principal
        self.root.title("Editor de Grafos")
        self.root.geometry("1300x700")

        #Grafo
        self.dirigido = False

        self.vertices = []
        self.aristas = []

        self.contador_vertices = 0
        self.contador_aristas = 0

        self.vertice_seleccionado = None

        #Configuracion de colores
        self.color_vertice = "#3498db"
        self.color_arista = "#2c3e50"
        self.color_flecha = "#e74c3c"

        self.radio_vertice = 20

        #Crear Interfaz
        self.setup_ui()

        #Botones mouse
        self.canvas.bind("<Button-1>", self.on_click)

        self.canvas.bind("<Button-3>", self.on_right_click)

    #Interfaz grafica.
    def setup_ui(self):

        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True)


        #Lado izquierdo
        panel_canvas = tk.Frame(main_frame)
        panel_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(
            panel_canvas,
            bg="white",
            width=800,
            height=700
        )

        self.canvas.pack(fill=tk.BOTH, expand=True)

        #Lado derecho.

        panel = tk.Frame(main_frame, width=400)
        panel.pack(side=tk.RIGHT, fill=tk.BOTH)

        #Manual de usuario.

        frame_manual = tk.LabelFrame(
            panel,
            text="MANUAL",
            padx=10,
            pady=5
        )

        frame_manual.pack(fill=tk.X, padx=10, pady=5)

        manual = """
CLICK IZQUIERDO:
- Crear vertices
- Crear aristas
- Crear loops

DIRIGIDO:
- Con flechas

NO DIRIGIDO:
- Sin flechas
"""

        tk.Label(
            frame_manual,
            text=manual,
            justify=tk.LEFT,
            font=("Consolas", 10)
        ).pack()

        #Tipo de grafo

        frame_tipo = tk.LabelFrame(
            panel,
            text="Tipo de Grafo"
        )

        frame_tipo.pack(fill=tk.X, padx=10, pady=5)

        self.modo_var = tk.StringVar(value="no_dirigido")
        
        #Boton para grafo no dirigido.
        tk.Radiobutton(
            frame_tipo,
            text="No Dirigido",
            variable=self.modo_var,
            value="no_dirigido",
            command=self.cambiar_modo
        ).pack(anchor=tk.W)

        #Boton para grafo dirigido
        tk.Radiobutton(
            frame_tipo,
            text="Dirigido",
            variable=self.modo_var,
            value="dirigido",
            command=self.cambiar_modo
        ).pack(anchor=tk.W)

        #Boton para limpiar
        frame_botones = tk.Frame(panel)
        frame_botones.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(
            frame_botones,
            text="LIMPIAR TODO",
            command=self.limpiar_todo,
            bg="black",
            fg="white"
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame_botones,
            text="EJEMPLO",
            command=self.cargar_ejemplo,
            bg="black",
            fg="white"
        ).pack(side=tk.LEFT, padx=5)

        #Informacion del grafo
        frame_info = tk.LabelFrame(
            panel,
            text="Informacion"
        )

        frame_info.pack(fill=tk.X, padx=10, pady=5)

        self.info_text = tk.Text(
            frame_info,
            height=8,
            font=("Courier", 10)
        )

        self.info_text.pack(fill=tk.BOTH)

        #Matriz de adyacencia
        frame_ady = tk.LabelFrame(
            panel,
            text="Matriz de Adyacencia"
        )

        frame_ady.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.ady_text = tk.Text(
            frame_ady,
            height=8,
            font=("Courier", 9)
        )

        self.ady_text.pack(fill=tk.BOTH, expand=True)

        #Matriz de incidencia
        frame_inc = tk.LabelFrame(
            panel,
            text="Matriz de Incidencia"
        )

        frame_inc.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.inc_text = tk.Text(
            frame_inc,
            height=8,
            font=("Courier", 9)
        )

        self.inc_text.pack(fill=tk.BOTH, expand=True)

    #Cambio de modo
    def cambiar_modo(self):

        self.dirigido = (
            self.modo_var.get() == "dirigido"
        )

        self.actualizar_dibujo()

    #Click izquierdo
    def on_click(self, event):
        #Comprobar si se hizo click sobre un vertice
        vertice = self.encontrar_vertice(
            event.x,
            event.y
        )

        if vertice is None:

            self.crear_vertice(
                event.x,
                event.y
            )

        else:

            if self.vertice_seleccionado is None:

                self.vertice_seleccionado = vertice
                self.resaltar_vertice(vertice)

            else:

                #loops
                self.crear_arista(
                    self.vertice_seleccionado,
                    vertice
                )

                self.limpiar_seleccion()

    #Click derecho
    def on_right_click(self, event):

        idx = self.encontrar_vertice(
            event.x,
            event.y
        )

        if idx is None:
            return

        nombre = self.vertices[idx]['nombre']

        respuesta = messagebox.askyesno(
            "Eliminar",
            f"¿Eliminar vertice {nombre}?"
        )

        if not respuesta:
            return

        #Eliminar aristas
        self.aristas = [

            a for a in self.aristas

            if a['origen'] != nombre
            and a['destino'] != nombre
        ]

        #Eliminar vertices
        del self.vertices[idx]

        self.actualizar_dibujo()

    #Funciones grafo
    def encontrar_vertice(self, x, y):

        for i, v in enumerate(self.vertices):

            dx = x - v['x']
            dy = y - v['y']

            distancia = math.sqrt(
                dx * dx + dy * dy
            )

            if distancia <= self.radio_vertice:
                return i

        return None

    #Crear vertices
    def crear_vertice(self, x, y):

        nombre = chr(
            ord('A') + self.contador_vertices
        )

        self.vertices.append({

            'nombre': nombre,
            'x': x,
            'y': y
        })

        self.contador_vertices += 1

        self.actualizar_dibujo()

    #Crear aristas
    def crear_arista(self, idx_origen, idx_destino):

        origen = self.vertices[idx_origen]['nombre']
        destino = self.vertices[idx_destino]['nombre']

        #Evita duplicados
        for arista in self.aristas:

            if (
                arista['origen'] == origen
                and arista['destino'] == destino
            ):

                messagebox.showwarning(
                    "Arista existente",
                    f"La arista {origen} → {destino} ya existe"
                )

                return

        self.aristas.append({

            'origen': origen,
            'destino': destino,
            'id': self.contador_aristas + 1
        })

        self.contador_aristas += 1

        self.actualizar_dibujo()

    def limpiar_seleccion(self):

        self.vertice_seleccionado = None

        self.canvas.delete("resaltado")

    def resaltar_vertice(self, idx):

        v = self.vertices[idx]

        self.canvas.create_oval(

            v['x'] - self.radio_vertice - 5,
            v['y'] - self.radio_vertice - 5,

            v['x'] + self.radio_vertice + 5,
            v['y'] + self.radio_vertice + 5,

            outline="#f39c12",
            width=3,
            tags="resaltado"
        )

    #Matriz de adyacencia
    def obtener_matriz_adyacencia(self):

        n = len(self.vertices)

        nombres = [
            v['nombre']
            for v in self.vertices
        ]

        idx = {

            nombre: i

            for i, nombre
            in enumerate(nombres)
        }

        mat = [

            [0] * n

            for _ in range(n)
        ]

        for arista in self.aristas:

            i = idx[arista['origen']]
            j = idx[arista['destino']]

            mat[i][j] += 1

            if not self.dirigido and i != j:
                mat[j][i] += 1

        return mat, nombres

    
    #Matriz de incidencia
    def obtener_matriz_incidencia(self):

        n_vertices = len(self.vertices)
        n_aristas = len(self.aristas)

        nombres = [
            v['nombre']
            for v in self.vertices
        ]

        idx = {

            nombre: i

            for i, nombre
            in enumerate(nombres)
        }

        mat = [

            [0] * n_aristas

            for _ in range(n_vertices)
        ]

        for col, arista in enumerate(self.aristas):

            i = idx[arista['origen']]
            j = idx[arista['destino']]

            # ===== LOOP =====

            if i == j:

                mat[i][col] = 2

            else:

                if self.dirigido:

                    mat[i][col] = 1
                    mat[j][col] = -1

                else:

                    mat[i][col] = 1
                    mat[j][col] = 1

        return mat, nombres

    #Calculo de grados
    def calcular_grados(self):

        grados = {}

        for v in self.vertices:

            nombre = v['nombre']

            if self.dirigido:

                salida = 0
                entrada = 0

                for a in self.aristas:

                    if a['origen'] == nombre:
                        salida += 1

                    if a['destino'] == nombre:
                        entrada += 1

                grados[nombre] = (
                    f"out={salida}, in={entrada}"
                )

            else:

                grado = 0

                for a in self.aristas:

                    if (
                        a['origen'] == nombre
                        and a['destino'] == nombre
                    ):

                        grado += 2

                    elif (
                        a['origen'] == nombre
                        or a['destino'] == nombre
                    ):

                        grado += 1

                grados[nombre] = str(grado)

        return grados

    #Actualizacion de informacion
    def actualizar_informacion(self):

        self.info_text.delete(1.0, tk.END)
        self.ady_text.delete(1.0, tk.END)
        self.inc_text.delete(1.0, tk.END)


        info = (
            f"Tipo: "
            f"{'Dirigido' if self.dirigido else 'No Dirigido'}\n"
        )

        info += f"Vertices: {len(self.vertices)}\n"
        info += f"Aristas: {len(self.aristas)}\n\n"

        info += "GRADOS:\n"

        grados = self.calcular_grados()

        for v, g in grados.items():

            info += f"{v}: {g}\n"

        self.info_text.insert(1.0, info)

        #Obtener matriz adyacencia
        mat_ady, nombres = self.obtener_matriz_adyacencia()

        if mat_ady:

            texto = (
                "     "
                + " ".join(f"{n:>3}" for n in nombres)
                + "\n"
            )

            texto += (
                "     "
                + "-" * (4 * len(nombres))
                + "\n"
            )

            for i, fila in enumerate(mat_ady):

                texto += (
                    f"{nombres[i]:>3} | "
                    + " ".join(f"{v:>3}" for v in fila)
                    + "\n"
                )

            self.ady_text.insert(1.0, texto)

       #Obtener matriz de incidencia
        mat_inc, nombres_inc = self.obtener_matriz_incidencia()

        if mat_inc and len(self.aristas) > 0:

            texto = (
                "     "
                + " ".join(
                    f"{i+1:>3}"
                    for i in range(len(self.aristas))
                )
                + "\n"
            )

            texto += (
                "     "
                + "-" * (4 * len(self.aristas))
                + "\n"
            )

            for i, fila in enumerate(mat_inc):

                texto += (
                    f"{nombres_inc[i]:>3} | "
                    + " ".join(f"{v:>3}" for v in fila)
                    + "\n"
                )

            self.inc_text.insert(1.0, texto)

    #Dibujar arista.
    def dibujar_arista(
        self,
        origen,
        destino,
        arista_id,
        dirigida=False
    ):

        x1, y1 = origen['x'], origen['y']
        x2, y2 = destino['x'], destino['y']

        dx = x2 - x1
        dy = y2 - y1

        distancia = math.sqrt(
            dx * dx + dy * dy
        )

        #Crear loop
        if distancia == 0:

            loop_radio = 25

            self.canvas.create_oval(

                x1 - loop_radio,
                y1 - loop_radio - 30,

                x1 + loop_radio,
                y1 + loop_radio + 20,

                outline=self.color_arista,
                width=2
            )

            if dirigida:

                self.canvas.create_polygon(

                    x1 + 10, y1 - 28,
                    x1 + 18, y1 - 10,
                    x1 - 2, y1 - 15,

                    fill=self.color_flecha,
                    outline=self.color_flecha
                )

            self.canvas.create_text(

                x1,
                y1 - 40,

                text=str(arista_id),

                fill="red",
                font=("Arial", 10, "bold")
            )

            return

        #Arista normal
        radio = self.radio_vertice

        x1a = x1 + (dx / distancia) * radio
        y1a = y1 + (dy / distancia) * radio

        x2a = x2 - (dx / distancia) * radio
        y2a = y2 - (dy / distancia) * radio

        self.canvas.create_line(

            x1a,
            y1a,

            x2a,
            y2a,

            fill=self.color_arista,
            width=2
        )

        #Flecha
        if dirigida:

            angulo = math.atan2(dy, dx)

            largo = 15
            apertura = math.pi / 6

            p1x = x2a - largo * math.cos(
                angulo - apertura
            )

            p1y = y2a - largo * math.sin(
                angulo - apertura
            )

            p2x = x2a - largo * math.cos(
                angulo + apertura
            )

            p2y = y2a - largo * math.sin(
                angulo + apertura
            )

            self.canvas.create_polygon(

                x2a,
                y2a,

                p1x,
                p1y,

                p2x,
                p2y,

                fill=self.color_flecha,
                outline=self.color_flecha
            )

        #Numero
        mx = (x1a + x2a) / 2
        my = (y1a + y2a) / 2

        self.canvas.create_text(

            mx,
            my - 10,

            text=str(arista_id),

            fill="red",
            font=("Arial", 10, "bold")
        )

  
    #Dibujar vertice
    def dibujar_vertice(self, vertice):

        x = vertice['x']
        y = vertice['y']

        nombre = vertice['nombre']

        self.canvas.create_oval(

            x - self.radio_vertice,
            y - self.radio_vertice,

            x + self.radio_vertice,
            y + self.radio_vertice,

            fill=self.color_vertice,
            outline="black",
            width=2
        )

        self.canvas.create_text(

            x,
            y,

            text=nombre,

            fill="white",
            font=("Arial", 12, "bold")
        )

   #Actualizar dibujo.
    def actualizar_dibujo(self):

        self.canvas.delete("all")

        for arista in self.aristas:

            origen = next(

                v for v in self.vertices

                if v['nombre'] == arista['origen']
            )

            destino = next(

                v for v in self.vertices

                if v['nombre'] == arista['destino']
            )

            self.dibujar_arista(

                origen,
                destino,

                arista['id'],

                self.dirigido
            )


        for vertice in self.vertices:

            self.dibujar_vertice(vertice)

        self.actualizar_informacion()

    #Botones extra
    def limpiar_todo(self):

        self.vertices = []
        self.aristas = []

        self.contador_vertices = 0
        self.contador_aristas = 0

        self.vertice_seleccionado = None

        self.actualizar_dibujo()

    def cargar_ejemplo(self):

        self.limpiar_todo()

        self.crear_vertice(200, 200)
        self.crear_vertice(400, 150)
        self.crear_vertice(400, 350)
        self.crear_vertice(600, 200)

        self.crear_arista(0, 1)
        self.crear_arista(1, 2)
        self.crear_arista(2, 0)
        self.crear_arista(1, 3)


#Funcion principal
if __name__ == "__main__":

    mostrar_portada()
    #Vnetana
    root = tk.Tk()
    #Objeto principal
    app = GraficoInteractivo(root)
    #Ejecucion de programa.
    root.mainloop()