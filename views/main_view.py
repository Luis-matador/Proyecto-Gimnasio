"""
Vista principal de la aplicación - Diseño moderno
"""
import tkinter as tk
from tkinter import ttk, messagebox
from views.styles import COLORS, crear_boton_estilizado


class VistaPrincipal:
    """Vista principal que contiene el dashboard y la navegación"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("GymForTheMoment - Sistema de Gestión")
        self.root.state('zoomed')  # Pantalla completa en Windows
        self.root.configure(bg=COLORS['background'])
        self.root.minsize(1000, 640)
        
        # Callbacks para navegación
        self.on_tab_changed_callback = None
        
        self.crear_menu()
        self.crear_interfaz()
    
    def crear_menu(self):
        """Crea el menú principal"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        menu_archivo = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=menu_archivo)
        menu_archivo.add_command(label="Salir", command=self.root.quit)
        
        menu_ayuda = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ayuda", menu=menu_ayuda)
        menu_ayuda.add_command(label="Acerca de", command=self.mostrar_acerca_de)
    
    def crear_interfaz(self):
        """Crea la interfaz principal"""
        self.crear_header()
        self.crear_notebook()
    
    def crear_header(self):
        """Crea el header de la aplicación"""
        header = tk.Frame(self.root, bg=COLORS['primary'], height=100)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=COLORS['primary'])
        header_content.pack(expand=True, fill=tk.BOTH, padx=30)
        
        # Logo y título
        logo_frame = tk.Frame(header_content, bg=COLORS['primary'])
        logo_frame.pack(side=tk.LEFT, pady=15)
        
        logo = tk.Label(logo_frame, text="🏋️‍♂️", font=('Segoe UI Emoji', 36),
                       bg=COLORS['primary'], fg='white')
        logo.pack(side=tk.LEFT, padx=(0, 15))
        
        titulo_frame = tk.Frame(logo_frame, bg=COLORS['primary'])
        titulo_frame.pack(side=tk.LEFT)
        
        titulo = tk.Label(titulo_frame, text="GymForTheMoment",
                         font=('Segoe UI', 24, 'bold'), bg=COLORS['primary'], fg='white')
        titulo.pack(anchor='w')
        
        subtitulo = tk.Label(titulo_frame, text="Sistema de Gestión de Gimnasio",
                            font=('Segoe UI', 11), bg=COLORS['primary'], fg='#e0e0e0')
        subtitulo.pack(anchor='w')
        
        # Info del gimnasio
        info_frame = tk.Frame(header_content, bg=COLORS['primary'])
        info_frame.pack(side=tk.RIGHT, pady=15)
        
        horario_badge = tk.Frame(info_frame, bg='#48bb78', padx=15, pady=8)
        horario_badge.pack(side=tk.RIGHT, padx=5)
        tk.Label(horario_badge, text="⏰ 24 HORAS", font=('Segoe UI', 10, 'bold'),
                bg='#48bb78', fg='white').pack()
        
        dias_badge = tk.Frame(info_frame, bg=COLORS['secondary'], padx=15, pady=8)
        dias_badge.pack(side=tk.RIGHT, padx=5)
        tk.Label(dias_badge, text="📅 Lun - Vie", font=('Segoe UI', 10, 'bold'),
                bg=COLORS['secondary'], fg='white').pack()
    
    def crear_notebook(self):
        """Crea el notebook con las pestañas completamente ocultas"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Ocultar COMPLETAMENTE las pestañas del notebook
        style.layout("Hidden.TNotebook", [("Hidden.TNotebook.client", {"sticky": "nswe"})])
        style.layout("Hidden.TNotebook.Tab", [])  # Layout vacío para las pestañas
        style.configure("Hidden.TNotebook", background=COLORS['background'], borderwidth=0, tabmargins=0)
        style.configure("Hidden.TNotebook.Tab", padding=0, borderwidth=0, width=0)
        
        notebook_container = tk.Frame(self.root, bg=COLORS['background'])
        notebook_container.pack(fill=tk.BOTH, expand=True)
        
        self.notebook = ttk.Notebook(notebook_container, style="Hidden.TNotebook")
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Crear frames para las pestañas
        self.tab_inicio = tk.Frame(self.notebook, bg=COLORS['background'])
        self.tab_clientes = tk.Frame(self.notebook, bg=COLORS['background'])
        self.tab_aparatos = tk.Frame(self.notebook, bg=COLORS['background'])
        self.tab_reservas = tk.Frame(self.notebook, bg=COLORS['background'])
        self.tab_pagos = tk.Frame(self.notebook, bg=COLORS['background'])
        
        self.notebook.add(self.tab_inicio, text="")
        self.notebook.add(self.tab_clientes, text="")
        self.notebook.add(self.tab_aparatos, text="")
        self.notebook.add(self.tab_reservas, text="")
        self.notebook.add(self.tab_pagos, text="")
        
        self.crear_boton_volver()
        self.crear_dashboard()
        self.notebook.bind('<<NotebookTabChanged>>', self._on_tab_changed)
    
    def crear_boton_volver(self):
        """Crea un botón de volver al inicio en cada pestaña (excepto inicio)"""
        for tab in [self.tab_clientes, self.tab_aparatos, self.tab_reservas, self.tab_pagos]:
            btn_frame = tk.Frame(tab, bg=COLORS['background'])
            btn_frame.pack(fill=tk.X, padx=15, pady=(12, 12))
            
            # Botón con estilo moderno
            btn_volver = tk.Frame(btn_frame, bg=COLORS['primary'], cursor='hand2')
            btn_volver.pack(side=tk.LEFT)
            
            btn_inner = tk.Label(btn_volver, text="🏠  Volver a Inicio", 
                                font=('Segoe UI', 10, 'bold'),
                                bg=COLORS['primary'], fg='white',
                                padx=18, pady=10, cursor='hand2')
            btn_inner.pack()
            
            # Hover effects
            def on_enter(e, frame=btn_volver, label=btn_inner):
                frame.configure(bg=COLORS['primary_dark'])
                label.configure(bg=COLORS['primary_dark'])
            
            def on_leave(e, frame=btn_volver, label=btn_inner):
                frame.configure(bg=COLORS['primary'])
                label.configure(bg=COLORS['primary'])
            
            def on_click(e):
                self.notebook.select(0)
            
            btn_volver.bind('<Enter>', on_enter)
            btn_volver.bind('<Leave>', on_leave)
            btn_volver.bind('<Button-1>', on_click)
            btn_inner.bind('<Enter>', on_enter)
            btn_inner.bind('<Leave>', on_leave)
            btn_inner.bind('<Button-1>', on_click)

    def crear_dashboard(self):
        """Crea el dashboard de inicio"""
        dashboard = tk.Frame(self.tab_inicio, bg=COLORS['background'])
        dashboard.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # ========== BIENVENIDA ==========
        bienvenida_frame = tk.Frame(dashboard, bg=COLORS['card'], relief='flat',
                                   highlightbackground=COLORS['border'], highlightthickness=1)
        bienvenida_frame.pack(fill=tk.X, pady=(0, 20))
        
        bienvenida_header = tk.Frame(bienvenida_frame, bg=COLORS['primary'], height=60)
        bienvenida_header.pack(fill=tk.X)
        bienvenida_header.pack_propagate(False)
        
        tk.Label(bienvenida_header, text="👋 ¡Bienvenido al Sistema de Gestión!",
                font=('Segoe UI', 16, 'bold'), bg=COLORS['primary'], fg='white').pack(expand=True)
        
        bienvenida_content = tk.Frame(bienvenida_frame, bg=COLORS['card'], padx=25, pady=20)
        bienvenida_content.pack(fill=tk.X)
        
        tk.Label(bienvenida_content, 
                text="Gestiona clientes, equipos, reservas y pagos de tu gimnasio de forma fácil y eficiente.",
                font=('Segoe UI', 11), bg=COLORS['card'], fg=COLORS['text']).pack()
        
        # ========== TARJETAS DE ACCESO RÁPIDO ==========
        cards_frame = tk.Frame(dashboard, bg=COLORS['background'])
        cards_frame.pack(fill=tk.X, pady=(0, 20))
        
        for i in range(4):
            cards_frame.columnconfigure(i, weight=1)
        
        self._crear_tarjeta_acceso(cards_frame, 0, "👥", "Clientes", 
                                  "Gestiona los socios", COLORS['info'], 1)
        self._crear_tarjeta_acceso(cards_frame, 1, "🏋️", "Equipos",
                                  "Administra máquinas", COLORS['secondary'], 2)
        self._crear_tarjeta_acceso(cards_frame, 2, "📅", "Reservas",
                                  "Controla reservas", COLORS['warning'], 3)
        self._crear_tarjeta_acceso(cards_frame, 3, "💰", "Pagos",
                                  "Mensualidades", COLORS['success'], 4)
        
        # ========== INFORMACIÓN DEL SISTEMA ==========
        info_frame = tk.Frame(dashboard, bg=COLORS['card'], relief='flat',
                             highlightbackground=COLORS['border'], highlightthickness=1)
        info_frame.pack(fill=tk.BOTH, expand=True)
        
        info_header = tk.Frame(info_frame, bg=COLORS['secondary'], height=45)
        info_header.pack(fill=tk.X)
        info_header.pack_propagate(False)
        
        tk.Label(info_header, text="ℹ️ Información del Sistema",
                font=('Segoe UI', 12, 'bold'), bg=COLORS['secondary'], fg='white').pack(side=tk.LEFT, padx=20, pady=10)
        
        info_content = tk.Frame(info_frame, bg=COLORS['card'], padx=25, pady=20)
        info_content.pack(fill=tk.BOTH, expand=True)
        
        info_grid = tk.Frame(info_content, bg=COLORS['card'])
        info_grid.pack(expand=True)
        
        col1 = tk.Frame(info_grid, bg=COLORS['card'])
        col1.pack(side=tk.LEFT, padx=80)
        
        self._crear_info_item(col1, "🏢", "Gimnasio:", "GymForTheMoment")
        self._crear_info_item(col1, "⏰", "Horario:", "24 horas")
        self._crear_info_item(col1, "📅", "Días:", "Lunes a Viernes")
        
        col2 = tk.Frame(info_grid, bg=COLORS['card'])
        col2.pack(side=tk.LEFT, padx=80)
        
        self._crear_info_item(col2, "⏱️", "Duración sesión:", "30 minutos")
        self._crear_info_item(col2, "💶", "Mensualidad:", "30.00€")
        self._crear_info_item(col2, "🏋️", "Reserva:", "1 aparato/hora")
        
        stats_frame = tk.Frame(info_content, bg=COLORS['card'])
        stats_frame.pack(fill=tk.X, pady=(20, 0))
        
        self.lbl_stats = tk.Label(stats_frame, text="",
                                  font=('Segoe UI', 10), bg=COLORS['card'], fg=COLORS['text_light'])
        self.lbl_stats.pack()
    
    def _crear_tarjeta_acceso(self, parent, col, icono, titulo, descripcion, color, tab_index):
        """Crea una tarjeta de acceso rápido"""
        card = tk.Frame(parent, bg=COLORS['card'], relief='flat',
                       highlightbackground=COLORS['border'], highlightthickness=1,
                       cursor='hand2')
        card.grid(row=0, column=col, padx=8, pady=5, sticky='nsew')
        
        card_header = tk.Frame(card, bg=color, height=8, cursor='hand2')
        card_header.pack(fill=tk.X)
        
        content = tk.Frame(card, bg=COLORS['card'], padx=15, pady=15, cursor='hand2')
        content.pack(fill=tk.BOTH, expand=True)
        
        lbl_icono = tk.Label(content, text=icono, font=('Segoe UI Emoji', 28),
                bg=COLORS['card'], cursor='hand2')
        lbl_icono.pack()
        lbl_titulo = tk.Label(content, text=titulo, font=('Segoe UI', 12, 'bold'),
                bg=COLORS['card'], fg=COLORS['text'], cursor='hand2')
        lbl_titulo.pack(pady=(5, 2))
        lbl_desc = tk.Label(content, text=descripcion, font=('Segoe UI', 9),
                bg=COLORS['card'], fg=COLORS['text_light'], wraplength=120, cursor='hand2')
        lbl_desc.pack()
        
        # Lista de todos los widgets de la tarjeta
        all_widgets = [card, card_header, content, lbl_icono, lbl_titulo, lbl_desc]
        
        def ir_a_tab(event):
            self.notebook.select(tab_index)
        
        def on_enter(e):
            card.configure(highlightbackground=color)  # mantener grosor para evitar saltos
        
        def on_leave(e):
            # Solo quitar highlight si el ratón realmente sale de la tarjeta
            x, y = card.winfo_pointerxy()
            widget_under = card.winfo_containing(x, y)
            if widget_under not in all_widgets:
                card.configure(highlightbackground=COLORS['border'])
        
        # Bind a todos los widgets
        for widget in all_widgets:
            widget.bind('<Button-1>', ir_a_tab)
            widget.bind('<Enter>', on_enter)
            widget.bind('<Leave>', on_leave)
    
    def _crear_info_item(self, parent, icono, label, valor):
        """Crea un item de información"""
        frame = tk.Frame(parent, bg=COLORS['card'])
        frame.pack(fill=tk.X, pady=5)
        
        tk.Label(frame, text=f"{icono} {label}", font=('Segoe UI', 10),
                bg=COLORS['card'], fg=COLORS['text_light']).pack(side=tk.LEFT)
        tk.Label(frame, text=valor, font=('Segoe UI', 10, 'bold'),
                bg=COLORS['card'], fg=COLORS['text']).pack(side=tk.LEFT, padx=(5, 0))
    
    def _on_tab_changed(self, event):
        """Maneja el cambio de pestaña"""
        if self.on_tab_changed_callback:
            tab_index = self.notebook.index(self.notebook.select())
            self.on_tab_changed_callback(tab_index)
    
    def set_on_tab_changed(self, callback):
        """Establece el callback para cambio de pestaña"""
        self.on_tab_changed_callback = callback
    
    def actualizar_estadisticas(self, stats):
        """Actualiza las estadísticas en el dashboard"""
        texto = f"📊 Clientes: {stats.get('clientes', 0)} | "
        texto += f"🏋️ Equipos: {stats.get('aparatos', 0)} | "
        texto += f"📅 Reservas: {stats.get('reservas', 0)} | "
        texto += f"⚠️ Morosos: {stats.get('morosos', 0)}"
        self.lbl_stats.config(text=texto)
    
    def get_tab_clientes(self):
        return self.tab_clientes
    
    def get_tab_aparatos(self):
        return self.tab_aparatos
    
    def get_tab_reservas(self):
        return self.tab_reservas
    
    def get_tab_pagos(self):
        return self.tab_pagos
    
    def centrar_ventana(self):
        """Centra la ventana en la pantalla"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'+{x}+{y}')
    
    def mostrar_acerca_de(self):
        """Muestra información sobre la aplicación"""
        messagebox.showinfo("Acerca de",
            "GymForTheMoment\nSistema de Gestión de Gimnasio\n\n"
            "Arquitectura: MVC (Modelo-Vista-Controlador)\n"
            "Versión 1.0\n© 2025")
