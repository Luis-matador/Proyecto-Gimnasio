"""
Vista de gestión de reservas - Diseño moderno
"""
import tkinter as tk
from tkinter import ttk, messagebox
from models.reserva import DIAS_SEMANA, Reserva
from views.styles import COLORS, crear_boton_estilizado

class VistaReservas:
    def __init__(self, parent, en_pestana=False):
        """Inicializa la vista de reservas"""
        if en_pestana:
            self.window = tk.Frame(parent, bg=COLORS['background'])
            self.window.pack(fill=tk.BOTH, expand=True)
        else:
            self.window = tk.Toplevel(parent)
            self.window.title("Gestión de Reservas")
            self.window.geometry("1000x700")
            self.window.configure(bg=COLORS['background'])
        
        self.reserva_seleccionada = None
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea la interfaz moderna de gestión de reservas"""
        # ========== HEADER ==========
        header = tk.Frame(self.window, bg=COLORS['primary'], height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=COLORS['primary'])
        header_content.pack(expand=True)
        
        icon_label = tk.Label(header_content, text="📅", font=('Segoe UI Emoji', 28),
                             bg=COLORS['primary'], fg='white')
        icon_label.pack(side=tk.LEFT, padx=(0, 15))
        
        title = tk.Label(header_content, text="Gestión de Reservas", 
                        font=('Segoe UI', 22, 'bold'), bg=COLORS['primary'], fg='white')
        title.pack(side=tk.LEFT)
        
        subtitle = tk.Label(header, text="Sesiones de 30 minutos • Lunes a Viernes • 24 Horas",
                           font=('Segoe UI', 10), bg=COLORS['primary'], fg='#e0e0e0')
        subtitle.pack()
        
        # ========== NOTEBOOK ESTILIZADO ========== 
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Reservas.TNotebook", background=COLORS['background'], borderwidth=0)
        style.configure("Reservas.TNotebook.Tab", 
                 font=('Segoe UI', 11, 'bold'),
                 padding=[20, 12],
                 background='#e5e7eb',
                 foreground=COLORS['dark'])
        style.map("Reservas.TNotebook.Tab",
            background=[('selected', COLORS['primary']), ('active', COLORS['primary_light']), ('!selected', '#e5e7eb')],
            foreground=[('selected', 'white'), ('active', 'white'), ('!selected', COLORS['dark']),
                       ('selected', '!disabled', 'white')])
        
        notebook_container = tk.Frame(self.window, bg=COLORS['background'])
        notebook_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        self.notebook = ttk.Notebook(notebook_container, style="Reservas.TNotebook")
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Pestaña 1: Nueva Reserva
        self.tab_nueva = tk.Frame(self.notebook, bg=COLORS['background'])
        self.notebook.add(self.tab_nueva, text="  ➕ Nueva Reserva  ")
        self.crear_tab_nueva_reserva()
        
        # Pestaña 2: Ver Ocupación
        self.tab_ocupacion = tk.Frame(self.notebook, bg=COLORS['background'])
        self.notebook.add(self.tab_ocupacion, text="  📊 Ver Ocupación  ")
        self.crear_tab_ocupacion()
        
        # Pestaña 3: Todas las Reservas
        self.tab_todas = tk.Frame(self.notebook, bg=COLORS['background'])
        self.notebook.add(self.tab_todas, text="  📋 Todas las Reservas  ")
        self.crear_tab_todas_reservas()
    
    def crear_tab_nueva_reserva(self):
        """Crea el contenido de la pestaña de nueva reserva"""
        # Tarjeta principal
        card = tk.Frame(self.tab_nueva, bg=COLORS['card'], relief='flat',
                       highlightbackground=COLORS['border'], highlightthickness=1)
        card.pack(fill=tk.X, padx=15, pady=15)
        
        # Header de la tarjeta
        card_header = tk.Frame(card, bg=COLORS['secondary'], height=45)
        card_header.pack(fill=tk.X)
        card_header.pack_propagate(False)
        
        tk.Label(card_header, text="📝 Crear Nueva Reserva", font=('Segoe UI', 12, 'bold'),
                bg=COLORS['secondary'], fg='white').pack(side=tk.LEFT, padx=15, pady=10)
        
        # Contenido del formulario
        form_content = tk.Frame(card, bg=COLORS['card'], padx=25, pady=20)
        form_content.pack(fill=tk.X)
        
        # Fila 1: Cliente y Aparato
        row1 = tk.Frame(form_content, bg=COLORS['card'])
        row1.pack(fill=tk.X, pady=10)
        
        # Cliente
        cliente_frame = tk.Frame(row1, bg=COLORS['card'])
        cliente_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 15))
        
        tk.Label(cliente_frame, text="👤 Cliente:", bg=COLORS['card'],
                font=('Segoe UI', 10, 'bold'), fg=COLORS['text']).pack(anchor='w')
        self.combo_cliente = ttk.Combobox(cliente_frame, width=40, state='readonly',
                                          font=('Segoe UI', 10))
        self.combo_cliente.pack(fill=tk.X, pady=(5, 0), ipady=5)
        
        # Aparato
        aparato_frame = tk.Frame(row1, bg=COLORS['card'])
        aparato_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        tk.Label(aparato_frame, text="🏋️ Aparato:", bg=COLORS['card'],
                font=('Segoe UI', 10, 'bold'), fg=COLORS['text']).pack(anchor='w')
        self.combo_aparato = ttk.Combobox(aparato_frame, width=35, state='readonly',
                                          font=('Segoe UI', 10))
        self.combo_aparato.pack(fill=tk.X, pady=(5, 0), ipady=5)
        
        # Fila 2: Día y Hora
        row2 = tk.Frame(form_content, bg=COLORS['card'])
        row2.pack(fill=tk.X, pady=15)
        
        # Día
        dia_frame = tk.Frame(row2, bg=COLORS['card'])
        dia_frame.pack(side=tk.LEFT, padx=(0, 30))
        
        tk.Label(dia_frame, text="📆 Día de la semana:", bg=COLORS['card'],
                font=('Segoe UI', 10, 'bold'), fg=COLORS['text']).pack(anchor='w')
        self.combo_dia = ttk.Combobox(dia_frame, values=DIAS_SEMANA, width=18, 
                                       state='readonly', font=('Segoe UI', 10))
        self.combo_dia.pack(pady=(5, 0), ipady=5)
        self.combo_dia.current(0)
        
        # Hora
        hora_frame = tk.Frame(row2, bg=COLORS['card'])
        hora_frame.pack(side=tk.LEFT)
        
        tk.Label(hora_frame, text="🕐 Hora:", bg=COLORS['card'],
                font=('Segoe UI', 10, 'bold'), fg=COLORS['text']).pack(anchor='w')
        self.combo_hora = ttk.Combobox(hora_frame, values=Reserva.generar_horas(), 
                                        width=22, state='readonly', font=('Segoe UI', 10))
        self.combo_hora.pack(pady=(5, 0), ipady=5)
        self.combo_hora.current(16)
        
        # Botones
        botones_frame = tk.Frame(form_content, bg=COLORS['card'])
        botones_frame.pack(fill=tk.X, pady=(20, 10))
        
        botones_inner = tk.Frame(botones_frame, bg=COLORS['card'])
        botones_inner.pack()
        
        self.btn_reservar = crear_boton_estilizado(botones_inner, "✅ Crear Reserva", COLORS['success'])
        self.btn_reservar.pack(side=tk.LEFT, padx=10)
        
        self.btn_cancelar_reserva = crear_boton_estilizado(botones_inner, "❌ Cancelar Reserva", COLORS['danger'])
        self.btn_cancelar_reserva.pack(side=tk.LEFT, padx=10)
        
        # Label de información
        self.lbl_info = tk.Label(form_content, text="💡 Selecciona cliente, aparato, día y hora para crear una reserva",
                                 bg=COLORS['card'], font=('Segoe UI', 10), fg=COLORS['text_light'])
        self.lbl_info.pack(pady=10)
    
    def crear_tab_ocupacion(self):
        """Crea el contenido de la pestaña de ocupación"""
        # Barra de filtro
        filtro_card = tk.Frame(self.tab_ocupacion, bg=COLORS['card'], relief='flat',
                              highlightbackground=COLORS['border'], highlightthickness=1)
        filtro_card.pack(fill=tk.X, padx=15, pady=(15, 10))
        
        filtro_content = tk.Frame(filtro_card, bg=COLORS['card'], padx=20, pady=15)
        filtro_content.pack(fill=tk.X)
        
        tk.Label(filtro_content, text="📆 Seleccionar día:", bg=COLORS['card'],
                font=('Segoe UI', 11, 'bold'), fg=COLORS['text']).pack(side=tk.LEFT, padx=(0, 10))
        
        self.combo_dia_filtro = ttk.Combobox(filtro_content, values=DIAS_SEMANA,
                                              width=15, state='readonly', font=('Segoe UI', 10))
        self.combo_dia_filtro.pack(side=tk.LEFT, padx=5, ipady=3)
        self.combo_dia_filtro.current(0)
        
        self.btn_ver_ocupacion = crear_boton_estilizado(filtro_content, "🔍 Ver Ocupación", COLORS['info'])
        self.btn_ver_ocupacion.pack(side=tk.LEFT, padx=15)
        
        # Tarjeta de resultados
        resultado_card = tk.Frame(self.tab_ocupacion, bg=COLORS['card'], relief='flat',
                                  highlightbackground=COLORS['border'], highlightthickness=1)
        resultado_card.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        # Header de resultados
        resultado_header = tk.Frame(resultado_card, bg=COLORS['primary'], height=40)
        resultado_header.pack(fill=tk.X)
        resultado_header.pack_propagate(False)
        
        tk.Label(resultado_header, text="📊 Ocupación del Día", font=('Segoe UI', 11, 'bold'),
                bg=COLORS['primary'], fg='white').pack(side=tk.LEFT, padx=15, pady=8)
        
        # Treeview
        tree_container = tk.Frame(resultado_card, bg=COLORS['card'], padx=10, pady=10)
        tree_container.pack(fill=tk.BOTH, expand=True)

        style = ttk.Style()
        style.configure("Ocupacion.Treeview", 
                   rowheight=32, 
                   font=('Segoe UI', 10),
                   background=COLORS['card'],
                   foreground=COLORS['dark'],
                   fieldbackground=COLORS['card'])
        style.configure("Ocupacion.Treeview.Heading", 
                       font=('Segoe UI', 10, 'bold'),
                       background='#e5e7eb',
                       foreground=COLORS['dark'])
        style.map("Ocupacion.Treeview",
                 background=[('selected', COLORS['primary_light'])],
                 foreground=[('selected', COLORS['dark'])])
        
        columnas = ('hora', 'aparato', 'cliente', 'estado')
        self.tree_ocupacion = ttk.Treeview(tree_container, columns=columnas,
                                            show='headings', height=12, style="Ocupacion.Treeview")
        
        self.tree_ocupacion.heading('hora', text='🕐 Hora')
        self.tree_ocupacion.heading('aparato', text='🏋️ Aparato')
        self.tree_ocupacion.heading('cliente', text='👤 Cliente')
        self.tree_ocupacion.heading('estado', text='📌 Estado')
        
        self.tree_ocupacion.column('hora', width=100, anchor='center')
        self.tree_ocupacion.column('aparato', width=220)
        self.tree_ocupacion.column('cliente', width=280)
        self.tree_ocupacion.column('estado', width=120, anchor='center')
        
        scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.tree_ocupacion.yview)
        self.tree_ocupacion.configure(yscrollcommand=scrollbar.set)
        
        self.tree_ocupacion.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def crear_tab_todas_reservas(self):
        """Crea el contenido de la pestaña de todas las reservas"""
        # Tarjeta principal
        card = tk.Frame(self.tab_todas, bg=COLORS['card'], relief='flat',
                       highlightbackground=COLORS['border'], highlightthickness=1)
        card.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Header
        card_header = tk.Frame(card, bg=COLORS['primary'], height=40)
        card_header.pack(fill=tk.X)
        card_header.pack_propagate(False)
        
        tk.Label(card_header, text="📋 Listado Completo de Reservas", font=('Segoe UI', 11, 'bold'),
                bg=COLORS['primary'], fg='white').pack(side=tk.LEFT, padx=15, pady=8)
        
        # Treeview
        tree_container = tk.Frame(card, bg=COLORS['card'], padx=10, pady=10)
        tree_container.pack(fill=tk.BOTH, expand=True)

        style = ttk.Style()
        style.configure("Reservas.Treeview", 
                   rowheight=32, 
                   font=('Segoe UI', 10),
                   background=COLORS['card'],
                   foreground=COLORS['dark'],
                   fieldbackground=COLORS['card'])
        style.configure("Reservas.Treeview.Heading", 
                       font=('Segoe UI', 10, 'bold'),
                       background='#e5e7eb',
                       foreground=COLORS['dark'])
        style.map("Reservas.Treeview",
                 background=[('selected', COLORS['primary_light'])],
                 foreground=[('selected', COLORS['dark'])])
        
        columnas = ('id', 'dia', 'hora', 'aparato', 'cliente')
        self.tree_reservas = ttk.Treeview(tree_container, columns=columnas,
                                           show='headings', height=12, style="Reservas.Treeview")
        
        self.tree_reservas.heading('id', text='🔢 ID')
        self.tree_reservas.heading('dia', text='📆 Día')
        self.tree_reservas.heading('hora', text='🕐 Hora')
        self.tree_reservas.heading('aparato', text='🏋️ Aparato')
        self.tree_reservas.heading('cliente', text='👤 Cliente')
        
        self.tree_reservas.column('id', width=60, anchor='center')
        self.tree_reservas.column('dia', width=120, anchor='center')
        self.tree_reservas.column('hora', width=100, anchor='center')
        self.tree_reservas.column('aparato', width=220)
        self.tree_reservas.column('cliente', width=280)
        
        scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.tree_reservas.yview)
        self.tree_reservas.configure(yscrollcommand=scrollbar.set)
        
        self.tree_reservas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Botón eliminar
        btn_frame = tk.Frame(card, bg=COLORS['card'], pady=10)
        btn_frame.pack(fill=tk.X)
        
        self.btn_eliminar_reserva = crear_boton_estilizado(btn_frame, "🗑️ Eliminar Reserva Seleccionada", COLORS['danger'])
        self.btn_eliminar_reserva.pack()
    
    def actualizar_combos(self, clientes, aparatos):
        """Actualiza los combos de clientes y aparatos"""
        self.clientes_dict = {str(c): c for c in clientes}
        self.aparatos_dict = {str(a): a for a in aparatos}
        
        self.combo_cliente['values'] = list(self.clientes_dict.keys())
        self.combo_aparato['values'] = list(self.aparatos_dict.keys())
        
        if self.combo_cliente['values']:
            self.combo_cliente.current(0)
        if self.combo_aparato['values']:
            self.combo_aparato.current(0)
    
    def actualizar_lista_reservas(self, reservas):
        """Actualiza la lista de todas las reservas"""
        for item in self.tree_reservas.get_children():
            self.tree_reservas.delete(item)
        
        for reserva in reservas:
            self.tree_reservas.insert('', tk.END, values=(
                reserva['id'],
                DIAS_SEMANA[reserva['dia_semana']],
                reserva['hora'],
                reserva['aparato_nombre'],
                reserva['cliente_nombre']
            ))
    
    def actualizar_ocupacion(self, reservas):
        """Actualiza la vista de ocupación"""
        for item in self.tree_ocupacion.get_children():
            self.tree_ocupacion.delete(item)
        
        for reserva in reservas:
            self.tree_ocupacion.insert('', tk.END, values=(
                reserva['hora'],
                reserva['aparato_nombre'],
                reserva['cliente_nombre'],
                '🔴 OCUPADO'
            ))
    
    def obtener_datos_reserva(self):
        """Obtiene los datos del formulario de reserva"""
        cliente_str = self.combo_cliente.get()
        aparato_str = self.combo_aparato.get()
        
        # Limpiar la hora de marcadores de ocupado
        hora = self.combo_hora.get()
        if hora:
            hora = hora.replace(" 🔴 OCUPADO", "").strip()
        
        return {
            'cliente': self.clientes_dict.get(cliente_str),
            'aparato': self.aparatos_dict.get(aparato_str),
            'dia_semana': self.combo_dia.current(),
            'hora': hora
        }
    
    def marcar_horas_ocupadas(self, horas_ocupadas):
        """Marca las horas ocupadas en el combo de horas con indicador visual"""
        todas_horas = Reserva.generar_horas()
        horas_con_estado = []
        
        for hora in todas_horas:
            if hora in horas_ocupadas:
                horas_con_estado.append(f"{hora} 🔴 OCUPADO")
            else:
                horas_con_estado.append(hora)
        
        # Guardar la selección actual
        seleccion_actual = self.combo_hora.current()
        
        # Actualizar valores
        self.combo_hora['values'] = horas_con_estado
        
        # Restaurar selección
        if seleccion_actual >= 0:
            self.combo_hora.current(seleccion_actual)
