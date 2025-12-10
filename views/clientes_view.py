"""
Vista de gestión de clientes - Diseño moderno
"""
import tkinter as tk
from tkinter import ttk
from views.styles import COLORS, FONTS, ICONS, BotonModerno, EntryModerno, TarjetaEstadistica, ScrollableFrame


class VistaClientes:
    def __init__(self, parent, en_pestana=False):
        """Inicializa la vista de clientes"""
        if en_pestana:
            self.window = tk.Frame(parent, bg=COLORS['main_bg'])
            self.window.pack(fill=tk.BOTH, expand=True)
        else:
            self.window = tk.Toplevel(parent)
            self.window.title("Gestión de Clientes")
            self.window.geometry("900x600")
            self.window.configure(bg=COLORS['main_bg'])
        
        self.cliente_seleccionado = None
        self._clientes = []
        self._sort_direction = {}
        self.entries = {}
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea la interfaz moderna de gestión de clientes"""
        # Header con título (barra azul como otras vistas)
        header = tk.Frame(self.window, bg=COLORS['primary'], height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        header_content = tk.Frame(header, bg=COLORS['primary'])
        header_content.pack(expand=True)

        icon_label = tk.Label(
            header_content,
            text=ICONS['users'],
            font=('Segoe UI Emoji', 28),
            bg=COLORS['primary'],
            fg='white'
        )
        icon_label.pack(side=tk.LEFT, padx=(0, 15))

        title = tk.Label(
            header_content,
            text="Gestión de Clientes",
            font=('Segoe UI', 22, 'bold'),
            bg=COLORS['primary'],
            fg='white'
        )
        title.pack(side=tk.LEFT)

        subtitle = tk.Label(
            header,
            text="Administra los clientes de tu gimnasio",
            font=('Segoe UI', 10),
            bg=COLORS['primary'],
            fg='#e0e0e0'
        )
        subtitle.pack()
        
        # Contenedor principal con dos columnas
        main_container = tk.Frame(self.window, bg=COLORS['main_bg'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Columna izquierda - Formulario con scroll vertical
        left_scroll = ScrollableFrame(main_container, bg=COLORS['white'], width=280)
        left_scroll.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_panel = left_scroll.scrollable_frame
        left_panel.configure(bg=COLORS['white'])
        
        # Título del formulario
        tk.Label(
            left_panel,
            text="Datos del Cliente",
            font=FONTS['subheading'],
            bg=COLORS['white'],
            fg=COLORS['dark']
        ).pack(anchor='w', padx=20, pady=(20, 15))
        
        # Campos del formulario
        form_frame = tk.Frame(left_panel, bg=COLORS['white'])
        form_frame.pack(fill=tk.X, padx=20)
        
        campos = [
            ("nombre", "Nombre", ICONS['person']),
            ("apellidos", "Apellidos", ICONS['person']),
            ("dni", "DNI", ICONS['id']),
            ("telefono", "Teléfono", ICONS['phone']),
            ("email", "Email", ICONS['email'])
        ]
        
        for nombre, label, icono in campos:
            entry_widget = EntryModerno(form_frame, label=label, icon=icono)
            entry_widget.pack(fill=tk.X, pady=8)
            self.entries[nombre] = entry_widget
        
        # Botones de acción
        btn_frame = tk.Frame(left_panel, bg=COLORS['white'])
        btn_frame.pack(fill=tk.X, padx=20, pady=25)
        
        # Fila superior de botones
        btn_row1 = tk.Frame(btn_frame, bg=COLORS['white'])
        btn_row1.pack(fill=tk.X, pady=5)
        
        self.btn_nuevo = BotonModerno(
            btn_row1, text="Nuevo", icon=ICONS['add'], 
            color="info", size="normal"
        )
        self.btn_nuevo.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        
        self.btn_guardar = BotonModerno(
            btn_row1, text="Guardar", icon=ICONS['save'], 
            color="secondary", size="normal"
        )
        self.btn_guardar.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(5, 0))
        
        # Fila inferior de botones
        btn_row2 = tk.Frame(btn_frame, bg=COLORS['white'])
        btn_row2.pack(fill=tk.X, pady=5)
        
        self.btn_eliminar = BotonModerno(
            btn_row2, text="Eliminar", icon=ICONS['delete'], 
            color="danger", size="normal"
        )
        self.btn_eliminar.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        
        self.btn_limpiar = BotonModerno(
            btn_row2, text="Limpiar", icon=ICONS['clear'], 
            color="gray", size="normal"
        )
        self.btn_limpiar.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(5, 0))
        
        # Columna derecha - Lista
        right_panel = tk.Frame(main_container, bg=COLORS['white'])
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        right_panel.pack_propagate(False)
        
        # Header de la lista
        list_header = tk.Frame(right_panel, bg=COLORS['white'])
        list_header.pack(fill=tk.X, padx=20, pady=(20, 10))
        
        tk.Label(
            list_header,
            text=f"{ICONS['list']} Lista de Clientes",
            font=FONTS['subheading'],
            bg=COLORS['white'],
            fg=COLORS['dark']
        ).pack(side=tk.LEFT)
        
        # Buscador
        search_frame = tk.Frame(list_header, bg=COLORS['white'])
        search_frame.pack(side=tk.RIGHT)

        search_container = tk.Frame(search_frame, bg=COLORS['gray_light'])
        search_container.pack()

        tk.Label(
            search_container,
            text=ICONS['search'],
            font=('Segoe UI Emoji', 12),
            bg=COLORS['gray_light'],
            fg=COLORS['dark']
        ).pack(side=tk.LEFT, padx=(8, 4))

        placeholder = "Buscar"
        self.search_entry = tk.Entry(
            search_container,
            font=FONTS['body'],
            width=22,
            relief='flat',
            bg=COLORS['gray_light'],
            fg=COLORS['dark']
        )
        self.search_entry.pack(side=tk.LEFT, ipady=6, padx=(0, 6))
        self.search_entry.insert(0, placeholder)
        self.search_entry.bind('<FocusIn>', lambda e: self.search_entry.delete(0, tk.END) if self.search_entry.get() == placeholder else None)
        self.search_entry.bind('<FocusOut>', lambda e: self.search_entry.insert(0, placeholder) if not self.search_entry.get().strip() else None)
        
        # Treeview con estilo
        tree_frame = tk.Frame(right_panel, bg=COLORS['white'])
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        tree_frame.pack_propagate(False)
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        columnas = ('id', 'nombre', 'apellidos', 'dni', 'telefono', 'email')
        self.tree = ttk.Treeview(
            tree_frame, 
            columns=columnas, 
            show='headings', 
            style='Custom.Treeview'
        )
        
        # Configurar columnas
        self.tree.heading('id', text='ID', command=lambda: self._sort_by('id'))
        self.tree.heading('nombre', text='Nombre', command=lambda: self._sort_by('nombre'))
        self.tree.heading('apellidos', text='Apellidos', command=lambda: self._sort_by('apellidos'))
        self.tree.heading('dni', text='DNI', command=lambda: self._sort_by('dni'))
        self.tree.heading('telefono', text='Teléfono', command=lambda: self._sort_by('telefono'))
        self.tree.heading('email', text='Email', command=lambda: self._sort_by('email'))
        
        self.tree.column('id', width=35, minwidth=35, anchor='center', stretch=False)
        self.tree.column('nombre', width=85, minwidth=70, stretch=True)
        self.tree.column('apellidos', width=120, minwidth=90, stretch=True)
        self.tree.column('dni', width=75, minwidth=70, anchor='center', stretch=False)
        self.tree.column('telefono', width=95, minwidth=80, anchor='center', stretch=False)
        self.tree.column('email', width=180, minwidth=120, stretch=True)
        
        # Scrollbar
        vscroll = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        hscroll = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=vscroll.set, xscrollcommand=hscroll.set)
        
        self.tree.grid(row=0, column=0, sticky='nsew')
        vscroll.grid(row=0, column=1, sticky='ns')
        hscroll.grid(row=1, column=0, sticky='ew')
        
        # Tags para colores alternos
        self.tree.tag_configure('oddrow', background=COLORS['gray_light'])
        self.tree.tag_configure('evenrow', background=COLORS['white'])
    
    def limpiar_formulario(self):
        """Limpia todos los campos del formulario"""
        for entry in self.entries.values():
            entry.clear()
        self.cliente_seleccionado = None
    
    def cargar_cliente(self, cliente):
        """Carga los datos de un cliente en el formulario"""
        self.limpiar_formulario()
        self.cliente_seleccionado = cliente
        self.entries['nombre'].set(cliente.nombre)
        self.entries['apellidos'].set(cliente.apellidos)
        self.entries['dni'].set(cliente.dni)
        self.entries['telefono'].set(cliente.telefono or '')
        self.entries['email'].set(cliente.email or '')
    
    def obtener_datos(self):
        """Obtiene los datos del formulario"""
        return {
            'nombre': self.entries['nombre'].get(),
            'apellidos': self.entries['apellidos'].get(),
            'dni': self.entries['dni'].get(),
            'telefono': self.entries['telefono'].get(),
            'email': self.entries['email'].get()
        }
    
    def actualizar_lista(self, clientes):
        """Actualiza la lista de clientes con colores alternos"""
        self._clientes = list(clientes)
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for i, cliente in enumerate(self._clientes):
            tag = 'oddrow' if i % 2 else 'evenrow'
            self.tree.insert('', tk.END, values=(
                cliente.id,
                cliente.nombre,
                cliente.apellidos,
                cliente.dni,
                cliente.telefono or '',
                cliente.email or ''
            ), tags=(tag,))

    def _sort_by(self, column):
        """Ordena la tabla por la columna seleccionada"""
        if not self._clientes:
            return

        self._sort_direction[column] = not self._sort_direction.get(column, False)
        reverse = self._sort_direction[column]

        def normalize(value):
            if value is None:
                return ""
            try:
                return int(value)
            except (ValueError, TypeError):
                return str(value).lower()

        # Extraer atributo correspondiente
        def key_func(cliente):
            return normalize(getattr(cliente, column, ""))

        self.actualizar_lista(sorted(self._clientes, key=key_func, reverse=reverse))
