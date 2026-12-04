
"""
UPN CARGO S.A.C.
Sistema de Optimización Logística
Evaluación Final - Grupo 6

Técnicas:
1. Programación dinámica - Mochila 0/1
2. Teoría de grafos - Dijkstra
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import math
from datetime import datetime

from algoritmos.mochila import resolver_mochila
from algoritmos.dijkstra import (
    resolver_dijkstra,
    crear_grafo_ejemplo
)


# Colores de la aplicación
FONDO = "#F1F5F9"
OSCURO = "#0F172A"
AZUL = "#2563EB"
VERDE = "#15803D"
BLANCO = "#FFFFFF"
GRIS = "#64748B"


class SistemaLogistico:

    def __init__(self, root):

        self.root = root
        self.root.title("UPN Cargo - Optimización Logística")
        self.root.geometry("%dx%d" % (
            min(1440, self.root.winfo_screenwidth() - 80),
            min(900, self.root.winfo_screenheight() - 100)))
        self.root.minsize(960, 600)
        try:
            self.root.state("zoomed")
        except tk.TclError:
            pass
        self.root.configure(bg=FONDO)

        self.productos = []
        self.grafo = crear_grafo_ejemplo()

        self.resultado_carga = None
        self.resultado_ruta = None

        self.posiciones = {
            "Lima": (85, 65),
            "Ica": (85, 245),
            "Ayacucho": (290, 150),
            "Abancay": (470, 245),
            "Cusco": (625, 65)
        }

        self.configurar_estilos()
        self.crear_interfaz()
        self.cargar_ejemplo()

    def configurar_estilos(self):

        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=22,
            background=BLANCO,
            fieldbackground=BLANCO
        )

        estilo.configure(
            "Treeview.Heading",
            font=("Segoe UI", 10, "bold"),
            background=OSCURO,
            foreground=BLANCO
        )

        estilo.configure(
            "TNotebook.Tab",
            font=("Segoe UI", 11, "bold"),
            padding=(15, 5)
        )

        estilo.configure(
            "Accent.TButton",
            background=AZUL,
            foreground=BLANCO,
            font=("Segoe UI", 11, "bold"),
            padding=5
        )

        estilo.configure("TFrame", background=FONDO)
        estilo.configure("TLabel", background=FONDO, foreground=OSCURO,
                         font=("Segoe UI", 10))
        estilo.configure("TLabelframe", background=FONDO, padding=8)
        estilo.configure("TLabelframe.Label", background=FONDO,
                         foreground=OSCURO, font=("Segoe UI", 11, "bold"))
        estilo.configure("TButton", padding=(12, 6), font=("Segoe UI", 10))
        estilo.map("TNotebook.Tab", background=[("selected", OSCURO)],
                   foreground=[("selected", BLANCO)])
        estilo.map("Treeview", background=[("selected", "#DCFCE7")],
                   foreground=[("selected", OSCURO)])
        estilo.map(
            "Accent.TButton",
            background=[("active", "#1D4ED8")]
        )

    def crear_interfaz(self):

        # Encabezado principal
        encabezado = tk.Frame(self.root, bg=OSCURO)
        encabezado.pack(fill="x")

        tk.Label(
            encabezado,
            text="UPN CARGO S.A.C.",
            font=("Segoe UI", 18, "bold"),
            fg=BLANCO,
            bg=OSCURO
        ).pack(anchor="w", padx=25, pady=(12, 0))

        tk.Label(
            encabezado,
            text="Sistema de optimización de carga y rutas",
            font=("Segoe UI", 12),
            fg="#CBD5E1",
            bg=OSCURO
        ).pack(anchor="w", padx=25, pady=(0, 12))

        # Pestañas principales
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=12
        )

        self.tab_panel = tk.Frame(
            self.notebook, bg=FONDO
        )

        self.tab_mochila = tk.Frame(
            self.notebook, bg=FONDO
        )

        self.tab_dijkstra = tk.Frame(
            self.notebook, bg=FONDO
        )

        self.tab_reporte = tk.Frame(
            self.notebook, bg=FONDO
        )

        self.notebook.add(
            self.tab_panel,
            text="Panel principal"
        )

        self.notebook.add(
            self.tab_mochila,
            text="Mochila 0/1"
        )

        self.notebook.add(
            self.tab_dijkstra,
            text="Dijkstra"
        )

        self.notebook.add(
            self.tab_reporte,
            text="Reporte final"
        )

        # Los contenidos largos desplazan, sin agrandar la ventana.
        self.tab_panel = self.crear_area_desplazable(self.tab_panel)
        self.tab_mochila = self.crear_area_desplazable(self.tab_mochila)
        self.tab_dijkstra = self.crear_area_desplazable(self.tab_dijkstra)
        self.crear_panel()
        self.crear_tab_mochila()
        self.crear_tab_dijkstra()
        self.crear_tab_reporte()

        self.estado = tk.StringVar(
            value="Sistema listo"
        )

        tk.Label(
            self.root,
            textvariable=self.estado,
            bg=OSCURO,
            fg=BLANCO,
            font=("Segoe UI", 10),
            anchor="w",
            padx=15,
            pady=7
        ).pack(fill="x", side="bottom")

    # ==============================================
    # PANEL PRINCIPAL
    # ==============================================

    def crear_panel(self):

        indicadores = tk.Frame(
            self.tab_panel, bg=FONDO
        )
        indicadores.pack(fill="x", pady=10)

        self.indicadores = {}

        datos = [
            ("beneficio", "Beneficio máximo", "S/ 0"),
            ("carga", "Carga seleccionada", "0 kg"),
            ("distancia", "Distancia mínima", "-- km"),
            ("ahorro", "Reducción de distancia", "-- %")
        ]

        for clave, titulo, valor in datos:

            tarjeta = tk.Frame(
                indicadores,
                bg=BLANCO,
                highlightbackground="#CBD5E1",
                highlightthickness=1
            )

            tarjeta.pack(
                side="left",
                fill="both",
                expand=True,
                padx=5
            )

            tk.Label(
                tarjeta,
                text=titulo,
                font=("Segoe UI", 11),
                bg=BLANCO,
                fg=GRIS
            ).pack(pady=(12, 4))

            etiqueta = tk.Label(
                tarjeta,
                text=valor,
                font=("Segoe UI", 24, "bold"),
                bg=BLANCO,
                fg=VERDE
            )
            etiqueta.pack(pady=(0, 12))

            self.indicadores[clave] = etiqueta

        # Registro de mercancías
        registro = ttk.LabelFrame(
            self.tab_panel,
            text="Registro de mercancías"
        )
        registro.pack(fill="x", padx=5, pady=8)

        formulario = ttk.Frame(registro)
        formulario.pack(pady=10)

        ttk.Label(
            formulario, text="Mercancía:"
        ).grid(row=0, column=0, padx=5)

        self.nombre = ttk.Entry(
            formulario, width=22
        )
        self.nombre.grid(row=0, column=1, padx=5)

        ttk.Label(
            formulario, text="Peso (kg):"
        ).grid(row=0, column=2, padx=5)

        self.peso = ttk.Entry(
            formulario, width=10
        )
        self.peso.grid(row=0, column=3, padx=5)

        ttk.Label(
            formulario, text="Beneficio (S/):"
        ).grid(row=0, column=4, padx=5)

        self.beneficio = ttk.Entry(
            formulario, width=10
        )
        self.beneficio.grid(row=0, column=5, padx=5)

        ttk.Button(
            formulario,
            text="Agregar",
            command=self.agregar_producto
        ).grid(row=1, column=1, padx=5, pady=(10, 0))

        ttk.Button(
            formulario,
            text="Eliminar",
            command=self.eliminar_producto
        ).grid(row=1, column=3, padx=5, pady=(10, 0))

        ttk.Button(
            formulario,
            text="Cargar ejemplo",
            command=self.cargar_ejemplo
        ).grid(row=1, column=5, padx=5, pady=(10, 0))

        self.tabla_productos = self.crear_tabla(
            registro,
            ["Mercancía", "Peso (kg)", "Beneficio (S/)"],
            [350, 200, 200],
            5
        )

        # Configuración del transporte
        transporte = ttk.LabelFrame(
            self.tab_panel,
            text="Configuración del transporte"
        )
        transporte.pack(fill="x", padx=5, pady=8)

        controles = ttk.Frame(transporte)
        controles.pack(pady=10)

        ttk.Label(
            controles,
            text="Capacidad máxima (kg):"
        ).grid(row=0, column=0, padx=5)

        self.capacidad = ttk.Entry(
            controles, width=10
        )
        self.capacidad.grid(row=0, column=1, padx=10)

        ttk.Label(
            controles, text="Origen:"
        ).grid(row=0, column=2, padx=5)

        self.origen = ttk.Combobox(
            controles,
            values=list(self.grafo),
            state="readonly",
            width=15
        )
        self.origen.grid(row=0, column=3, padx=10)

        ttk.Label(
            controles, text="Destino:"
        ).grid(row=0, column=4, padx=5)

        self.destino = ttk.Combobox(
            controles,
            values=list(self.grafo),
            state="readonly",
            width=15
        )
        self.destino.grid(row=0, column=5, padx=10)

        ttk.Button(
            self.tab_panel,
            text="OPTIMIZAR OPERACIÓN LOGÍSTICA",
            style="Accent.TButton",
            command=self.optimizar
        ).pack(pady=12)

        self.lbl_resumen = tk.Label(
            self.tab_panel,
            text="Configure la carga y ejecute la optimización.",
            bg=FONDO,
            fg=OSCURO,
            font=("Segoe UI", 12, "bold"),
            wraplength=1050,
            justify="center"
        )
        self.lbl_resumen.pack(pady=5)

        tk.Label(
            self.tab_panel,
            text="Datos simulados para fines académicos. "
                 "Toda la mercancía comparte un mismo destino.",
            bg=FONDO,
            fg=GRIS,
            font=("Segoe UI", 10)
        ).pack(pady=5)

        # Invalidar resultados cuando cambian las entradas
        self.capacidad.bind(
            "<KeyRelease>",
            lambda e: self.invalidar_resultados()
        )

        self.origen.bind(
            "<<ComboboxSelected>>",
            lambda e: self.invalidar_resultados()
        )

        self.destino.bind(
            "<<ComboboxSelected>>",
            lambda e: self.invalidar_resultados()
        )

    def crear_area_desplazable(self, padre):
        """Ajusta el ancho al viewport y desplaza solamente el contenido largo."""
        lienzo = tk.Canvas(padre, bg=FONDO, highlightthickness=0)
        barra = ttk.Scrollbar(padre, orient="vertical", command=lienzo.yview)
        barra.pack(side="right", fill="y")
        lienzo.pack(side="left", fill="both", expand=True)
        lienzo.configure(yscrollcommand=barra.set)
        contenido = tk.Frame(lienzo, bg=FONDO)
        ventana = lienzo.create_window(0, 0, window=contenido, anchor="nw")

        def ajustar(event=None):
            ancho = max(1, lienzo.winfo_width())
            alto = max(lienzo.winfo_height(), contenido.winfo_reqheight())
            lienzo.itemconfigure(ventana, width=ancho, height=alto)
            lienzo.configure(scrollregion=(0, 0, ancho, alto))
            for nombre in ("lbl_resumen", "lbl_mochila", "lbl_dijkstra"):
                etiqueta = getattr(self, nombre, None)
                if etiqueta is not None and etiqueta.master == contenido:
                    etiqueta.configure(wraplength=max(200, ancho - 48))

        contenido.bind("<Configure>", ajustar)
        lienzo.bind("<Configure>", ajustar)

        def rueda(event):
            # Las tablas y el reporte conservan su desplazamiento propio.
            if isinstance(event.widget, (ttk.Treeview, tk.Text)):
                return
            if contenido.winfo_reqheight() > lienzo.winfo_height():
                lienzo.yview_scroll(-int(event.delta / 120), "units")

        # Un único enlace por área; solo actúa sobre sus descendientes.
        def rueda_local(event):
            widget = event.widget
            while widget is not None:
                if widget == contenido or widget == lienzo:
                    rueda(event)
                    break
                widget = getattr(widget, "master", None)
        self.root.bind("<MouseWheel>", rueda_local, add="+")
        return contenido

    def crear_tabla(self, padre, columnas, anchos, altura):
        marco = ttk.Frame(padre)
        marco.pack(fill="both", expand=True, padx=10, pady=5)
        marco.rowconfigure(0, weight=1)
        marco.columnconfigure(0, weight=1)
        tabla = ttk.Treeview(marco, columns=columnas,
                             show="headings", height=altura)
        for columna, ancho in zip(columnas, anchos):
            tabla.heading(columna, text=columna)
            tabla.column(columna, width=ancho, minwidth=ancho,
                         anchor="center", stretch=True)
        vertical = ttk.Scrollbar(marco, orient="vertical", command=tabla.yview)
        horizontal = ttk.Scrollbar(marco, orient="horizontal", command=tabla.xview)
        tabla.configure(yscrollcommand=vertical.set, xscrollcommand=horizontal.set)
        tabla.grid(row=0, column=0, sticky="nsew")
        vertical.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")
        tabla.tag_configure("seleccionado", background="#DCFCE7", foreground=VERDE)
        return tabla

    def cargar_ejemplo(self):

        self.productos = [
            {"nombre": "Laptops",
             "peso": 40, "beneficio": 800},

            {"nombre": "Monitores",
             "peso": 30, "beneficio": 450},

            {"nombre": "Impresoras",
             "peso": 50, "beneficio": 900},

            {"nombre": "Accesorios",
             "peso": 20, "beneficio": 350},

            {"nombre": "Tablets",
             "peso": 10, "beneficio": 250}
        ]

        self.capacidad.delete(0, tk.END)
        self.capacidad.insert(0, "100")

        self.origen.set("Lima")
        self.destino.set("Cusco")

        self.actualizar_productos()
        self.invalidar_resultados()

    def actualizar_productos(self):

        self.tabla_productos.delete(
            *self.tabla_productos.get_children()
        )

        for producto in self.productos:

            self.tabla_productos.insert(
                "",
                "end",
                values=(
                    producto["nombre"],
                    producto["peso"],
                    producto["beneficio"]
                )
            )

    def agregar_producto(self):

        try:

            nombre = self.nombre.get().strip()
            peso = int(self.peso.get())
            beneficio = int(self.beneficio.get())

            if not nombre or peso <= 0 or beneficio <= 0:
                raise ValueError

            if len(self.productos) >= 50:
                messagebox.showwarning(
                    "Límite",
                    "Máximo 50 mercancías para esta simulación."
                )
                return

        except ValueError:

            messagebox.showerror(
                "Datos incorrectos",
                "Ingrese un nombre, peso y beneficio válidos."
            )
            return

        self.productos.append({
            "nombre": nombre,
            "peso": peso,
            "beneficio": beneficio
        })

        self.actualizar_productos()
        self.invalidar_resultados()

        for entrada in (
            self.nombre, self.peso, self.beneficio
        ):
            entrada.delete(0, tk.END)

    def eliminar_producto(self):

        seleccion = self.tabla_productos.selection()

        if not seleccion:

            messagebox.showwarning(
                "Aviso",
                "Seleccione una mercancía."
            )
            return

        indice = self.tabla_productos.index(
            seleccion[0]
        )

        self.productos.pop(indice)

        self.actualizar_productos()
        self.invalidar_resultados()

    # ==============================================
    # PROGRAMACIÓN DINÁMICA
    # ==============================================

    def crear_tab_mochila(self):

        tk.Label(
            self.tab_mochila,
            text="PROGRAMACIÓN DINÁMICA - MOCHILA 0/1",
            font=("Segoe UI", 18, "bold"),
            bg=FONDO,
            fg=OSCURO
        ).pack(pady=12)

        tk.Label(
            self.tab_mochila,
            text="Cada celda representa el máximo beneficio "
                 "para una capacidad y un conjunto de objetos.",
            bg=FONDO,
            fg=GRIS,
            font=("Segoe UI", 11)
        ).pack(pady=5)

        marco = ttk.LabelFrame(
            self.tab_mochila,
            text="Matriz de programación dinámica"
        )
        marco.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=8
        )

        opciones = ttk.Frame(marco)
        opciones.pack(fill="x", padx=10, pady=6)
        self.vista_matriz = tk.StringVar(value="Completa")
        ttk.Label(opciones, text="Capacidades visibles:").pack(side="left")
        selector = ttk.Combobox(opciones, textvariable=self.vista_matriz,
                                values=("Completa", "Representativas"),
                                state="readonly", width=20)
        selector.pack(side="left", padx=10)
        selector.bind("<<ComboboxSelected>>", lambda e: self.actualizar_vista_matriz())
        ttk.Label(opciones, text="La vista completa conserva todas las capacidades.").pack(side="left")
        area_matriz = ttk.Frame(marco)
        area_matriz.pack(fill="both", expand=True)
        marco = area_matriz
        self.matriz = ttk.Treeview(
            marco,
            show="headings",
            height=8
        )

        scroll_x = ttk.Scrollbar(
            marco,
            orient="horizontal",
            command=self.matriz.xview
        )

        scroll_y = ttk.Scrollbar(
            marco,
            orient="vertical",
            command=self.matriz.yview
        )

        self.matriz.configure(
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side="bottom", fill="x")
        scroll_y.pack(side="right", fill="y")

        self.matriz.pack(
            fill="both",
            expand=True
        )

        seleccionados = ttk.LabelFrame(
            self.tab_mochila,
            text="Mercancías seleccionadas"
        )
        seleccionados.pack(
            fill="x", padx=10, pady=8
        )

        self.tabla_seleccionados = self.crear_tabla(
            seleccionados,
            ["Mercancía", "Peso", "Beneficio"],
            [350, 200, 200],
            4
        )

        self.lbl_mochila = tk.Label(
            self.tab_mochila,
            text="Sin optimizar",
            bg=FONDO,
            fg=VERDE,
            font=("Segoe UI", 12, "bold"),
            wraplength=1050
        )
        self.lbl_mochila.pack(pady=8)

        tk.Label(
            self.tab_mochila,
            text="Complejidad temporal: O(nW) | "
                 "Complejidad espacial: O(nW)",
            bg=FONDO,
            fg=GRIS,
            font=("Segoe UI", 11)
        ).pack(pady=5)

    def mostrar_mochila(self):

        if self.resultado_carga is None:
            return
        r = self.resultado_carga
        capacidad = r["capacidad"]

        self.matriz.delete(
            *self.matriz.get_children()
        )

        columnas = ["Mercancía"] + [
            str(w) for w in range(capacidad + 1)
        ]

        self.matriz.configure(displaycolumns="#all")
        self.matriz["columns"] = columnas

        for columna in columnas:

            self.matriz.heading(
                columna,
                text=columna
            )

            self.matriz.column(
                columna,
                width=130 if columna == "Mercancía" else 55,
                anchor="center",
                stretch=False
            )

        self.matriz.tag_configure("optimo", background="#DCFCE7", foreground=VERDE)
        for i, fila in enumerate(r["matriz"]):

            nombre = (
                "Sin mercancías"
                if i == 0
                else self.productos[i - 1]["nombre"]
            )

            self.matriz.insert(
                "",
                "end",
                tags=("optimo",) if i == len(r["matriz"]) - 1 else (),
                values=[nombre] + fila
            )

        self.actualizar_vista_matriz()

        self.tabla_seleccionados.delete(
            *self.tabla_seleccionados.get_children()
        )

        for p in r["seleccionados"]:

            self.tabla_seleccionados.insert(
                "",
                "end",
                tags=("seleccionado",),
                values=(
                    p["nombre"],
                    f'{p["peso"]} kg',
                    f'S/ {p["beneficio"]}'
                )
            )

        self.lbl_mochila.config(
            text=(
                f'Beneficio máximo: S/ {r["beneficio_total"]:,} | '
                f'Peso: {r["peso_total"]}/{capacidad} kg | '
                f'Operaciones: {r["operaciones"]} | '
                f'Tiempo: {r["tiempo"]:.6f} s'
            )
        )

    # ==============================================
    # TEORÍA DE GRAFOS
    # ==============================================

    def actualizar_vista_matriz(self):
        """Filtra la presentación, nunca los datos de programación dinámica."""
        if self.resultado_carga is None:
            return
        capacidad = self.resultado_carga["capacidad"]
        if self.vista_matriz.get() == "Representativas":
            paso = max(1, math.ceil(capacidad / 10))
            capacidades = sorted(set(range(0, capacidad + 1, paso)) | {capacidad})
        else:
            capacidades = range(capacidad + 1)
        self.matriz.configure(displaycolumns=["Mercancía"] + [str(w) for w in capacidades])
        self.matriz.xview_moveto(0)

    def crear_tab_dijkstra(self):

        tk.Label(
            self.tab_dijkstra,
            text="TEORÍA DE GRAFOS - DIJKSTRA",
            font=("Segoe UI", 18, "bold"),
            bg=FONDO,
            fg=OSCURO
        ).pack(pady=10)

        self.canvas = tk.Canvas(
            self.tab_dijkstra,
            width=720,
            height=300,
            bg=BLANCO,
            highlightthickness=1,
            highlightbackground="#CBD5E1"
        )
        self.canvas.pack(fill="both", expand=True, padx=12, pady=5)
        self.canvas.bind("<Configure>", lambda e: self.dibujar_grafo(
            self.resultado_ruta["ruta"] if self.resultado_ruta else None))

        marco = ttk.LabelFrame(
            self.tab_dijkstra,
            text="Proceso del algoritmo paso a paso"
        )

        marco.pack(
            fill="x", padx=10, pady=5
        )

        self.tabla_pasos = self.crear_tabla(
            marco,
            ["Paso", "Ciudad", "Distancia", "Actualizaciones"],
            [65, 145, 130, 650],
            5
        )

        self.lbl_dijkstra = tk.Label(
            self.tab_dijkstra,
            text="Sin optimizar",
            font=("Segoe UI", 12, "bold"),
            bg=FONDO,
            fg=VERDE,
            wraplength=1050
        )
        self.lbl_dijkstra.pack(pady=8)

        tk.Label(
            self.tab_dijkstra,
            text="Grafo no dirigido con pesos no negativos. "
                 "Distancias simuladas.",
            bg=FONDO,
            fg=GRIS,
            font=("Segoe UI", 10)
        ).pack()

        self.dibujar_grafo()

    def dibujar_grafo(self, ruta=None):
        """Distribución normalizada para mantener separados nodos y etiquetas."""
        self.canvas.delete("all")
        ruta = ruta or []
        ancho = max(720, self.canvas.winfo_width())
        alto = max(300, self.canvas.winfo_height())
        margen = 70
        puntos = {"Lima": (0, 0), "Ica": (0, 1),
                  "Ayacucho": (.45, .5), "Abancay": (.72, 1), "Cusco": (1, 0)}
        posiciones = {c: (margen + x * (ancho - 2 * margen),
                          margen + y * (alto - 2 * margen))
                      for c, (x, y) in puntos.items()}
        aristas_ruta = {frozenset((a, b)) for a, b in zip(ruta, ruta[1:])}
        dibujadas = set()
        etiquetas = []
        for ciudad, vecinos in self.grafo.items():
            for vecino, distancia in vecinos.items():
                arista = frozenset((ciudad, vecino))
                if arista in dibujadas:
                    continue
                dibujadas.add(arista)
                x1, y1 = posiciones[ciudad]
                x2, y2 = posiciones[vecino]
                color = VERDE if arista in aristas_ruta else GRIS
                self.canvas.create_line(x1, y1, x2, y2, fill=color,
                                        width=5 if arista in aristas_ruta else 2)
                # Desplazar el peso perpendicularmente a la conexión.
                longitud = math.hypot(x2 - x1, y2 - y1)
                x = (x1 + x2) / 2 - (y2 - y1) / longitud * 16
                y = (y1 + y2) / 2 + (x2 - x1) / longitud * 16
                etiquetas.append((x, y, distancia, color))
        for x, y, distancia, color in etiquetas:
            texto = self.canvas.create_text(x, y, text=f"{distancia} km",
                                            font=("Segoe UI", 10, "bold"), fill=color)
            caja = self.canvas.bbox(texto)
            fondo = self.canvas.create_rectangle(caja[0]-4, caja[1]-2,
                                                 caja[2]+4, caja[3]+2,
                                                 fill=BLANCO, outline="")
            self.canvas.tag_lower(fondo, texto)
        for ciudad, (x, y) in posiciones.items():
            self.canvas.create_oval(x-43, y-25, x+43, y+25,
                                    fill=VERDE if ciudad in ruta else AZUL,
                                    outline=OSCURO, width=2)
            self.canvas.create_text(x, y, text=ciudad, fill=BLANCO,
                                    font=("Segoe UI", 10, "bold"))

    def mostrar_dijkstra(self):

        r = self.resultado_ruta

        self.dibujar_grafo(r["ruta"])

        self.tabla_pasos.delete(
            *self.tabla_pasos.get_children()
        )

        for i, paso in enumerate(r["pasos"], 1):

            self.tabla_pasos.insert(
                "",
                "end",
                values=(
                    i,
                    paso["ciudad"],
                    f'{paso["distancia"]} km',
                    " | ".join(
                        paso["actualizaciones"]
                    ) or "Sin cambios"
                )
            )

        self.lbl_dijkstra.config(
            text=(
                f'Ruta: {" → ".join(r["ruta"])} | '
                f'Distancia: {r["distancia"]} km\n'
                f'Comparaciones: {r["comparaciones"]} | '
                f'Actualizaciones: {r["actualizaciones"]} | '
                f'Tiempo: {r["tiempo"]:.6f} s'
            )
        )

    # ==============================================
    # INTEGRACIÓN DE LOS DOS ALGORITMOS
    # ==============================================

    def optimizar(self):

        self.invalidar_resultados()

        try:

            capacidad = int(self.capacidad.get())

            if not 1 <= capacidad <= 500:
                raise ValueError(
                    "Ingrese una capacidad entre 1 y 500 kg."
                )

            if not self.productos:
                raise ValueError(
                    "Registre al menos una mercancía."
                )

            origen = self.origen.get()
            destino = self.destino.get()

            if origen == destino:
                raise ValueError(
                    "Seleccione ciudades diferentes."
                )

            # Primera técnica: programación dinámica
            carga = resolver_mochila(
                self.productos,
                capacidad
            )

            if not carga["seleccionados"]:
                raise ValueError(
                    "Ninguna mercancía cabe en el vehículo."
                )

            # Segunda técnica: teoría de grafos
            ruta = resolver_dijkstra(
                self.grafo,
                origen,
                destino
            )

            if math.isinf(ruta["distancia"]):
                raise ValueError(
                    "No existe una ruta hacia el destino."
                )

        except ValueError as error:

            messagebox.showerror(
                "No se pudo optimizar",
                str(error)
            )
            return

        self.resultado_carga = carga
        self.resultado_ruta = ruta

        directa = self.grafo[origen].get(destino)

        ahorro_texto = "No aplica"

        if directa is not None and directa > 0:

            ahorro = directa - ruta["distancia"]
            porcentaje = ahorro / directa * 100

            ahorro_texto = f"{porcentaje:.2f}%"

        self.indicadores["beneficio"].config(
            text=f'S/ {carga["beneficio_total"]:,}'
        )

        self.indicadores["carga"].config(
            text=f'{carga["peso_total"]}/{capacidad} kg'
        )

        self.indicadores["distancia"].config(
            text=f'{ruta["distancia"]:,} km'
        )

        self.indicadores["ahorro"].config(
            text=ahorro_texto
        )

        self.lbl_resumen.config(
            text=(
                f'Operación optimizada correctamente\n'
                f'Mercancías: {len(carga["seleccionados"])} '
                f'de {len(self.productos)} | '
                f'Utilización: {carga["utilizacion"]:.2f}%\n'
                f'Ruta: {" → ".join(ruta["ruta"])}'
            ),
            fg=VERDE
        )

        self.mostrar_mochila()
        self.mostrar_dijkstra()
        self.actualizar_reporte()

        self.estado.set(
            "Optimización completada correctamente."
        )

    def invalidar_resultados(self):

        self.resultado_carga = None
        self.resultado_ruta = None

        valores = {
            "beneficio": "S/ 0",
            "carga": "0 kg",
            "distancia": "-- km",
            "ahorro": "-- %"
        }

        for clave, valor in valores.items():

            self.indicadores[clave].config(
                text=valor
            )

        self.lbl_resumen.config(
            text="Configure la carga y ejecute la optimización.",
            fg=OSCURO
        )

        self.matriz.delete(
            *self.matriz.get_children()
        )

        self.matriz.configure(displaycolumns="#all")
        self.matriz["columns"] = ()

        self.tabla_seleccionados.delete(
            *self.tabla_seleccionados.get_children()
        )

        self.tabla_pasos.delete(
            *self.tabla_pasos.get_children()
        )

        self.lbl_mochila.config(
            text="Sin optimizar"
        )

        self.lbl_dijkstra.config(
            text="Sin optimizar"
        )

        self.dibujar_grafo()

        self.escribir_reporte(
            "Ejecute la optimización para generar el reporte."
        )

        self.estado.set(
            "Datos preparados. Optimización pendiente."
        )

    # ==============================================
    # REPORTE DE RESULTADOS
    # ==============================================

    def crear_tab_reporte(self):
        tk.Label(self.tab_reporte, text="REPORTE DE OPTIMIZACIÓN LOGÍSTICA",
                 font=("Segoe UI", 18, "bold"), bg=FONDO, fg=OSCURO).pack(pady=12)
        # Reservar primero el pie para que exportar nunca quede fuera de pantalla.
        pie = ttk.Frame(self.tab_reporte)
        pie.pack(side="bottom", fill="x", padx=15, pady=10)
        self.boton_exportar = ttk.Button(pie, text="EXPORTAR REPORTE TXT",
                                         style="Accent.TButton",
                                         command=self.exportar_reporte)
        self.boton_exportar.pack(side="right")
        ttk.Label(pie, text="Reporte académico · Formato TXT / UTF-8").pack(side="left")
        area = ttk.Frame(self.tab_reporte)
        area.pack(fill="both", expand=True, padx=15, pady=8)
        self.texto_reporte = tk.Text(area, font=("Segoe UI", 11),
                                     bg=BLANCO, fg=OSCURO, padx=20, pady=15,
                                     wrap="word", state="disabled", height=8,
                                     spacing1=3, spacing3=4, relief="flat")
        barra = ttk.Scrollbar(area, orient="vertical", command=self.texto_reporte.yview)
        barra.pack(side="right", fill="y")
        self.texto_reporte.configure(yscrollcommand=barra.set)
        self.texto_reporte.pack(fill="both", expand=True)
        self.texto_reporte.tag_configure("titulo", foreground=AZUL,
                                         font=("Segoe UI", 12, "bold"), spacing1=12)
        self.texto_reporte.tag_configure("resultado", foreground=VERDE,
                                         font=("Segoe UI", 11, "bold"))

    def escribir_reporte(self, contenido):

        self.texto_reporte.config(state="normal")

        self.texto_reporte.delete(
            "1.0", tk.END
        )

        self.texto_reporte.insert(
            tk.END, contenido
        )

        for numero, linea in enumerate(contenido.splitlines(), 1):
            if linea.startswith(("1. ", "2. ", "3. ", "UPN CARGO")):
                self.texto_reporte.tag_add("titulo", f"{numero}.0", f"{numero}.end")
            elif linea.startswith(("Beneficio máximo:", "Ruta óptima:",
                                   "Distancia mínima:", "Ahorro de distancia:", "Reducción:")):
                self.texto_reporte.tag_add("resultado", f"{numero}.0", f"{numero}.end")
        self.texto_reporte.yview_moveto(0)
        self.texto_reporte.config(state="disabled")

    def actualizar_reporte(self):

        m = self.resultado_carga
        d = self.resultado_ruta

        lineas = [
            "=" * 65,
            "UPN CARGO S.A.C.",
            "REPORTE DE OPTIMIZACIÓN LOGÍSTICA",
            "Evaluación Final - Grupo 6",
            "=" * 65,

            f'Fecha: {datetime.now():%d/%m/%Y %H:%M:%S}',

            "",
            "1. OPTIMIZACIÓN DE CARGA - MOCHILA 0/1",
            "-" * 65,

            f'Capacidad del vehículo: {m["capacidad"]} kg',
            f'Peso seleccionado: {m["peso_total"]} kg',
            f'Capacidad restante: {m["capacidad_restante"]} kg',
            f'Beneficio máximo: S/ {m["beneficio_total"]:,}',
            f'Utilización: {m["utilizacion"]:.2f}%',

            "",
            "Mercancías seleccionadas:"
        ]

        for p in m["seleccionados"]:

            lineas.append(
                f'- {p["nombre"]}: {p["peso"]} kg | '
                f'S/ {p["beneficio"]}'
            )

        lineas.extend([
            "",
            f'Operaciones: {m["operaciones"]}',
            f'Tiempo de cálculo: {m["tiempo"]:.6f} s',
            "Complejidad temporal: O(nW)",
            "Complejidad espacial: O(nW)",

            "",
            "2. OPTIMIZACIÓN DE RUTAS - DIJKSTRA",
            "-" * 65,

            f'Origen: {d["origen"]}',
            f'Destino: {d["destino"]}',
            f'Ruta óptima: {" -> ".join(d["ruta"])}',
            f'Distancia mínima: {d["distancia"]} km',

            f'Ciudades procesadas: {d["visitados"]}',
            f'Comparaciones: {d["comparaciones"]}',
            f'Actualizaciones: {d["actualizaciones"]}',
            f'Tiempo de cálculo: {d["tiempo"]:.6f} s'
        ])

        directa = self.grafo[d["origen"]].get(
            d["destino"]
        )

        if directa is not None and directa > 0:

            ahorro = directa - d["distancia"]

            porcentaje = ahorro / directa * 100

            lineas.extend([
                f'Distancia directa: {directa} km',
                f'Ahorro de distancia: {ahorro} km',
                f'Reducción: {porcentaje:.2f}%'
            ])

        else:

            lineas.append(
                "Sin conexión directa para calcular el ahorro."
            )

        lineas.extend([
            "",
            "3. CONCLUSIÓN",
            "-" * 65,

            "La programación dinámica maximiza el beneficio "
            "de las mercancías sin exceder la capacidad.",

            "Dijkstra determina la ruta de menor distancia "
            "hacia el destino seleccionado.",

            "",
            "Datos y distancias simulados para fines académicos.",

            "La solución optimiza por separado carga y distancia; "
            "no incorpora costos de combustible ni múltiples destinos.",

            "=" * 65
        ])

        self.escribir_reporte(
            "\n".join(lineas)
        )

    def exportar_reporte(self):

        if (
            self.resultado_carga is None
            or self.resultado_ruta is None
        ):

            messagebox.showwarning(
                "Aviso",
                "Primero ejecute la optimización."
            )
            return

        archivo = filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile="reporte_optimizacion_logistica.txt",
            filetypes=[
                ("Archivo de texto", "*.txt")
            ]
        )

        if not archivo:
            return

        try:

            with open(
                archivo, "w", encoding="utf-8"
            ) as f:

                f.write(
                    self.texto_reporte.get(
                        "1.0", "end-1c"
                    )
                )

        except OSError as error:

            messagebox.showerror(
                "Error al exportar",
                str(error)
            )
            return

        messagebox.showinfo(
            "Reporte generado",
            "El reporte se exportó correctamente."
        )


if __name__ == "__main__":

    root = tk.Tk()
    app = SistemaLogistico(root)
    root.mainloop()
