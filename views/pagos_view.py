"""
Vista de gestión de pagos - Diseño moderno
"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from models.pago import MESES
from views.styles import COLORS, crear_boton_estilizado

class VistaPagos:
    def __init__(self, parent, en_pestana=False):
        """Inicializa la vista de pagos"""
        if en_pestana:
            self.window = tk.Frame(parent, bg=COLORS['background'])
            self.window.pack(fill=tk.BOTH, expand=True)
        else:
            self.window = tk.Toplevel(parent)
            self.window.title("Gestión de Pagos")
            self.window.geometry("1000x700")
            self.window.configure(bg=COLORS['background'])
        
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea la interfaz moderna de gestión de pagos"""
        # ========== HEADER ==========
        header = tk.Frame(self.window, bg=COLORS['primary'], height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=COLORS['primary'])
        header_content.pack(expand=True)
        
        icon_label = tk.Label(header_content, text="💰", font=('Segoe UI Emoji', 28),
                             bg=COLORS['primary'], fg='white')
        icon_label.pack(side=tk.LEFT, padx=(0, 15))
        
        title = tk.Label(header_content, text="Control de Pagos", 
                        font=('Segoe UI', 22, 'bold'), bg=COLORS['primary'], fg='white')
        title.pack(side=tk.LEFT)
        
        subtitle = tk.Label(header, text="Gestión de mensualidades y control de morosos",
                           font=('Segoe UI', 10), bg=COLORS['primary'], fg='#e0e0e0')
        subtitle.pack()
        
        # ========== NOTEBOOK ESTILIZADO ==========
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Pagos.TNotebook", background=COLORS['background'], borderwidth=0)
        style.configure("Pagos.TNotebook.Tab", 
                   font=('Segoe UI', 11, 'bold'),
                   padding=[20, 12],
                   background='#e5e7eb',
                   foreground=COLORS['dark'])
        style.map("Pagos.TNotebook.Tab",
             background=[('selected', COLORS['primary']), ('active', COLORS['primary_light']), ('!selected', '#e5e7eb')],
             foreground=[('selected', 'white'), ('active', 'white'), ('!selected', COLORS['dark'])])
        
        notebook_container = tk.Frame(self.window, bg=COLORS['background'])
        notebook_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        self.notebook = ttk.Notebook(notebook_container, style="Pagos.TNotebook")
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Pestaña 1: Generar Recibos
        self.tab_generar = tk.Frame(self.notebook, bg=COLORS['background'])
        self.notebook.add(self.tab_generar, text="  📝 Generar Recibos  ")
        self.crear_tab_generar()
        
        # Pestaña 2: Control de Pagos
        self.tab_control = tk.Frame(self.notebook, bg=COLORS['background'])
        self.notebook.add(self.tab_control, text="  💳 Control de Pagos  ")
        self.crear_tab_control()
        
        # Pestaña 3: Morosos
        self.tab_morosos = tk.Frame(self.notebook, bg=COLORS['background'])
        self.notebook.add(self.tab_morosos, text="  ⚠️ Morosos  ")
        self.crear_tab_morosos()
    
    def crear_tab_generar(self):
        """Crea el contenido de la pestaña de generar recibos"""
        # Tarjeta principal
        card = tk.Frame(self.tab_generar, bg=COLORS['card'], relief='flat',
                       highlightbackground=COLORS['border'], highlightthickness=1)
        card.pack(fill=tk.X, padx=15, pady=15)
        
        # Header de la tarjeta
        card_header = tk.Frame(card, bg=COLORS['success'], height=45)
        card_header.pack(fill=tk.X)
        card_header.pack_propagate(False)
        
        tk.Label(card_header, text="📝 Generar Recibos Mensuales", font=('Segoe UI', 12, 'bold'),
                bg=COLORS['success'], fg='white').pack(side=tk.LEFT, padx=15, pady=10)
        
        # Contenido del formulario
        form_content = tk.Frame(card, bg=COLORS['card'], padx=25, pady=25)
        form_content.pack(fill=tk.X)
        
        # Fila de campos
        campos_frame = tk.Frame(form_content, bg=COLORS['card'])
        campos_frame.pack(fill=tk.X)
        
        # Mes
        mes_frame = tk.Frame(campos_frame, bg=COLORS['card'])
        mes_frame.pack(side=tk.LEFT, padx=(0, 30))
        
        tk.Label(mes_frame, text="📅 Mes:", bg=COLORS['card'],
                font=('Segoe UI', 10, 'bold'), fg=COLORS['text']).pack(anchor='w')
        self.combo_mes = ttk.Combobox(mes_frame, values=MESES, width=15, 
                                       state='readonly', font=('Segoe UI', 10))
        self.combo_mes.pack(pady=(5, 0), ipady=5)
        self.combo_mes.current(datetime.now().month - 1)
        
        # Año
        anio_frame = tk.Frame(campos_frame, bg=COLORS['card'])
        anio_frame.pack(side=tk.LEFT, padx=(0, 30))
        
        tk.Label(anio_frame, text="📆 Año:", bg=COLORS['card'],
                font=('Segoe UI', 10, 'bold'), fg=COLORS['text']).pack(anchor='w')
        anios = [str(a) for a in range(2024, 2031)]
        self.combo_anio = ttk.Combobox(anio_frame, values=anios, width=10, 
                                        state='readonly', font=('Segoe UI', 10))
        self.combo_anio.pack(pady=(5, 0), ipady=5)
        self.combo_anio.set(str(datetime.now().year))
        
        # Importe
        importe_frame = tk.Frame(campos_frame, bg=COLORS['card'])
        importe_frame.pack(side=tk.LEFT)
        
        tk.Label(importe_frame, text="💶 Importe (€):", bg=COLORS['card'],
                font=('Segoe UI', 10, 'bold'), fg=COLORS['text']).pack(anchor='w')
        self.entry_importe = tk.Entry(importe_frame, font=('Segoe UI', 11), width=12,
                                      relief='flat', bg='#f8f9fa',
                                      highlightbackground=COLORS['border'], highlightthickness=1)
        self.entry_importe.pack(pady=(5, 0), ipady=8)
        self.entry_importe.insert(0, "30.00")
        
        # Botón generar
        btn_frame = tk.Frame(form_content, bg=COLORS['card'])
        btn_frame.pack(fill=tk.X, pady=(25, 10))
        
        self.btn_generar = crear_boton_estilizado(btn_frame, "✅ Generar Recibos para Todos los Clientes", COLORS['success'])
        self.btn_generar.config(font=('Segoe UI', 11, 'bold'), width=40)
        self.btn_generar.pack()
        
        # Info
        self.lbl_info_generar = tk.Label(form_content, text="", bg=COLORS['card'],
                                          font=('Segoe UI', 10), fg=COLORS['success'])
        self.lbl_info_generar.pack(pady=10)
        
        # Tarjeta de explicación
        info_card = tk.Frame(self.tab_generar, bg='#e8f5e9', relief='flat',
                            highlightbackground=COLORS['success'], highlightthickness=1)
        info_card.pack(fill=tk.X, padx=15, pady=(0, 15))
        
        info_content = tk.Frame(info_card, bg='#e8f5e9', padx=20, pady=15)
        info_content.pack(fill=tk.X)
        
        tk.Label(info_content, text="💡 Información", font=('Segoe UI', 11, 'bold'),
                bg='#e8f5e9', fg=COLORS['success']).pack(anchor='w')
        
        # Cada línea como label separado para evitar problemas de visualización
        lineas_info = [
            "• Esta función genera automáticamente un recibo para cada cliente activo.",
            "• Seleccione el mes y año para el cual desea generar los recibos.",
            "• Introduzca el importe de la mensualidad (igual para todos).",
            "• Los recibos aparecerán en la pestaña 'Control de Pagos'.",
            "• Si ya existen recibos para ese mes, no se duplicarán."
        ]
        
        for linea in lineas_info:
            tk.Label(info_content, text=linea, bg='#e8f5e9',
                    font=('Segoe UI', 10), fg=COLORS['text']).pack(anchor='w', pady=1)
    
    def crear_tab_control(self):
        """Crea el contenido de la pestaña de control de pagos"""
        # Barra de filtros
        filtro_card = tk.Frame(self.tab_control, bg=COLORS['card'], relief='flat',
                              highlightbackground=COLORS['border'], highlightthickness=1)
        filtro_card.pack(fill=tk.X, padx=15, pady=(15, 10))
        
        filtro_content = tk.Frame(filtro_card, bg=COLORS['card'], padx=20, pady=15)
        filtro_content.pack(fill=tk.X)
        
        tk.Label(filtro_content, text="🔍 Filtrar por:", bg=COLORS['card'],
                font=('Segoe UI', 11, 'bold'), fg=COLORS['text']).pack(side=tk.LEFT, padx=(0, 15))
        
        self.combo_filtro_mes = ttk.Combobox(filtro_content, values=['Todos'] + MESES,
                                              width=12, state='readonly', font=('Segoe UI', 10))
        self.combo_filtro_mes.pack(side=tk.LEFT, padx=5, ipady=3)
        self.combo_filtro_mes.current(0)
        
        self.combo_filtro_anio = ttk.Combobox(filtro_content, 
                                               values=['Todos'] + [str(a) for a in range(2024, 2031)],
                                               width=8, state='readonly', font=('Segoe UI', 10))
        self.combo_filtro_anio.pack(side=tk.LEFT, padx=5, ipady=3)
        self.combo_filtro_anio.current(0)
        
        self.btn_filtrar = crear_boton_estilizado(filtro_content, "🔍 Filtrar", COLORS['info'])
        self.btn_filtrar.pack(side=tk.LEFT, padx=15)
        
        self.btn_actualizar = crear_boton_estilizado(filtro_content, "🔄 Actualizar", '#6c757d')
        self.btn_actualizar.pack(side=tk.LEFT, padx=5)
        
        # Tarjeta de lista
        lista_card = tk.Frame(self.tab_control, bg=COLORS['card'], relief='flat',
                             highlightbackground=COLORS['border'], highlightthickness=1)
        lista_card.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 10))
        
        # Header de la lista
        lista_header = tk.Frame(lista_card, bg=COLORS['primary'], height=40)
        lista_header.pack(fill=tk.X)
        lista_header.pack_propagate(False)
        
        tk.Label(lista_header, text="📋 Recibos Emitidos", font=('Segoe UI', 11, 'bold'),
                bg=COLORS['primary'], fg='white').pack(side=tk.LEFT, padx=15, pady=8)
        
        # Treeview
        tree_container = tk.Frame(lista_card, bg=COLORS['card'], padx=10, pady=10)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        style = ttk.Style()
        style.configure("Pagos.Treeview", 
                       rowheight=32, 
                       font=('Segoe UI', 10),
                       background=COLORS['card'],
                       foreground=COLORS['dark'],
                       fieldbackground=COLORS['card'])
        style.configure("Pagos.Treeview.Heading", 
                       font=('Segoe UI', 10, 'bold'),
                       background='#e5e7eb',
                       foreground=COLORS['dark'])
        style.map("Pagos.Treeview",
                 background=[('selected', COLORS['primary_light'])],
                 foreground=[('selected', COLORS['dark'])])
        
        columnas = ('id', 'cliente', 'mes', 'anio', 'importe', 'estado', 'fecha_pago')
        self.tree_recibos = ttk.Treeview(tree_container, columns=columnas,
                                          show='headings', height=10, style="Pagos.Treeview")
        
        self.tree_recibos.heading('id', text='🔢 ID')
        self.tree_recibos.heading('cliente', text='👤 Cliente')
        self.tree_recibos.heading('mes', text='📅 Mes')
        self.tree_recibos.heading('anio', text='📆 Año')
        self.tree_recibos.heading('importe', text='💶 Importe')
        self.tree_recibos.heading('estado', text='📌 Estado')
        self.tree_recibos.heading('fecha_pago', text='📅 Fecha Pago')
        
        self.tree_recibos.column('id', width=50, anchor='center')
        self.tree_recibos.column('cliente', width=200)
        self.tree_recibos.column('mes', width=100, anchor='center')
        self.tree_recibos.column('anio', width=60, anchor='center')
        self.tree_recibos.column('importe', width=90, anchor='center')
        self.tree_recibos.column('estado', width=110, anchor='center')
        self.tree_recibos.column('fecha_pago', width=110, anchor='center')
        
        scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.tree_recibos.yview)
        self.tree_recibos.configure(yscrollcommand=scrollbar.set)
        
        self.tree_recibos.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Botones de acción
        acciones_frame = tk.Frame(lista_card, bg=COLORS['card'], pady=15)
        acciones_frame.pack(fill=tk.X)
        
        acciones_inner = tk.Frame(acciones_frame, bg=COLORS['card'])
        acciones_inner.pack()
        
        self.btn_marcar_pagado = crear_boton_estilizado(acciones_inner, "✅ Marcar como Pagado", COLORS['success'])
        self.btn_marcar_pagado.pack(side=tk.LEFT, padx=10)
        
        self.btn_marcar_no_pagado = crear_boton_estilizado(acciones_inner, "❌ Marcar como No Pagado", COLORS['danger'])
        self.btn_marcar_no_pagado.pack(side=tk.LEFT, padx=10)
    
    def crear_tab_morosos(self):
        """Crea el contenido de la pestaña de morosos"""
        # Alerta superior con botones
        alerta = tk.Frame(self.tab_morosos, bg='#ffebee', relief='flat',
                         highlightbackground=COLORS['danger'], highlightthickness=2)
        alerta.pack(fill=tk.X, padx=15, pady=15)
        
        alerta_content = tk.Frame(alerta, bg='#ffebee', padx=20, pady=15)
        alerta_content.pack(fill=tk.X)
        
        tk.Label(alerta_content, text="⚠️ Clientes con Recibos Pendientes de Pago",
                bg='#ffebee', font=('Segoe UI', 14, 'bold'), fg=COLORS['danger']).pack(side=tk.LEFT)
        
        # Botones en la alerta (más visibles)
        self.btn_actualizar_morosos = crear_boton_estilizado(alerta_content, "🔄 Actualizar", COLORS['info'])
        self.btn_actualizar_morosos.pack(side=tk.RIGHT, padx=(10, 0))
        
        self.btn_pagar_moroso = crear_boton_estilizado(alerta_content, "✅ Marcar como Pagado", COLORS['success'])
        self.btn_pagar_moroso.pack(side=tk.RIGHT)
        
        # Tarjeta de lista
        lista_card = tk.Frame(self.tab_morosos, bg=COLORS['card'], relief='flat',
                             highlightbackground=COLORS['border'], highlightthickness=1)
        lista_card.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 10))
        
        # Header
        lista_header = tk.Frame(lista_card, bg=COLORS['danger'], height=40)
        lista_header.pack(fill=tk.X)
        lista_header.pack_propagate(False)
        
        tk.Label(lista_header, text="📋 Listado de Morosos", font=('Segoe UI', 11, 'bold'),
                bg=COLORS['danger'], fg='white').pack(side=tk.LEFT, padx=15, pady=8)
        
        # Treeview
        tree_container = tk.Frame(lista_card, bg=COLORS['card'], padx=10, pady=10)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        style = ttk.Style()
        style.configure("Morosos.Treeview", 
                       rowheight=32, 
                       font=('Segoe UI', 10),
                       background=COLORS['card'],
                       foreground=COLORS['dark'],
                       fieldbackground=COLORS['card'])
        style.configure("Morosos.Treeview.Heading", 
                       font=('Segoe UI', 10, 'bold'),
                       background='#ffcdd2',
                       foreground=COLORS['dark'])
        style.map("Morosos.Treeview",
                 background=[('selected', '#ffcdd2')],
                 foreground=[('selected', COLORS['dark'])])
        
        columnas = ('id', 'cliente', 'dni', 'telefono', 'mes', 'anio', 'importe')
        self.tree_morosos = ttk.Treeview(tree_container, columns=columnas,
                                          show='headings', height=12, style="Morosos.Treeview")
        
        self.tree_morosos.heading('id', text='ID')
        self.tree_morosos.heading('cliente', text='👤 Cliente')
        self.tree_morosos.heading('dni', text='🆔 DNI')
        self.tree_morosos.heading('telefono', text='📱 Teléfono')
        self.tree_morosos.heading('mes', text='📅 Mes')
        self.tree_morosos.heading('anio', text='📆 Año')
        self.tree_morosos.heading('importe', text='💶 Importe')
        
        self.tree_morosos.column('id', width=0, stretch=False)  # Columna oculta
        self.tree_morosos.column('cliente', width=200)
        self.tree_morosos.column('dni', width=100, anchor='center')
        self.tree_morosos.column('telefono', width=110, anchor='center')
        self.tree_morosos.column('mes', width=90, anchor='center')
        self.tree_morosos.column('anio', width=60, anchor='center')
        self.tree_morosos.column('importe', width=90, anchor='center')
        
        scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.tree_morosos.yview)
        self.tree_morosos.configure(yscrollcommand=scrollbar.set)
        
        self.tree_morosos.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Resumen
        resumen_frame = tk.Frame(lista_card, bg='#ffebee', padx=20, pady=15)
        resumen_frame.pack(fill=tk.X)
        
        self.lbl_resumen_morosos = tk.Label(resumen_frame, text="Total morosos: 0 | Deuda total: 0.00€",
                                             bg='#ffebee', font=('Segoe UI', 12, 'bold'), fg=COLORS['danger'])
        self.lbl_resumen_morosos.pack()
    
    def obtener_datos_generar(self):
        """Obtiene los datos para generar recibos"""
        try:
            importe = float(self.entry_importe.get().replace(',', '.'))
        except ValueError:
            importe = 0.0
        
        return {
            'mes': self.combo_mes.current() + 1,
            'anio': int(self.combo_anio.get()),
            'importe': importe
        }
    
    def actualizar_lista_recibos(self, recibos):
        """Actualiza la lista de recibos"""
        for item in self.tree_recibos.get_children():
            self.tree_recibos.delete(item)
        
        for recibo in recibos:
            estado = "✅ PAGADO" if recibo['pagado'] else "🔴 PENDIENTE"
            self.tree_recibos.insert('', tk.END, values=(
                recibo['id'],
                recibo['cliente_nombre'],
                MESES[recibo['mes']-1],
                recibo['anio'],
                f"{recibo['importe']:.2f}€",
                estado,
                recibo['fecha_pago'] or ''
            ))
    
    def actualizar_lista_morosos(self, morosos):
        """Actualiza la lista de morosos"""
        for item in self.tree_morosos.get_children():
            self.tree_morosos.delete(item)
        
        total_deuda = 0.0
        for moroso in morosos:
            total_deuda += moroso['importe']
            self.tree_morosos.insert('', tk.END, values=(
                moroso['id'],  # ID del recibo (columna oculta)
                moroso['cliente_nombre'],
                moroso['dni'],
                moroso['telefono'] or '',
                MESES[moroso['mes']-1],
                moroso['anio'],
                f"{moroso['importe']:.2f}€"
            ))
        
        self.lbl_resumen_morosos.config(
            text=f"⚠️ Total morosos: {len(morosos)} | 💶 Deuda total: {total_deuda:.2f}€"
        )
