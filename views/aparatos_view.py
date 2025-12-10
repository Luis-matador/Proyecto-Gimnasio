"""
Vista de gestión de aparatos - Diseño moderno
"""
import tkinter as tk
from tkinter import ttk, messagebox
from views.styles import COLORS, crear_boton_estilizado, crear_icono_label

class VistaAparatos:
    def __init__(self, parent, en_pestana=False):
        """Inicializa la vista de aparatos"""
        if en_pestana:
            self.window = tk.Frame(parent, bg=COLORS['background'])
            self.window.pack(fill=tk.BOTH, expand=True)
        else:
            self.window = tk.Toplevel(parent)
            self.window.title("Gestión de Aparatos")
            self.window.geometry("900x600")
            self.window.configure(bg=COLORS['background'])
        
        self.aparato_seleccionado = None
        self._aparatos = []
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea la interfaz moderna de gestión de aparatos"""
        # ========== HEADER ==========
        header = tk.Frame(self.window, bg=COLORS['primary'], height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=COLORS['primary'])
        header_content.pack(expand=True)
        
        icon_label = tk.Label(header_content, text="🏋️", font=('Segoe UI Emoji', 28),
                             bg=COLORS['primary'], fg='white')
        icon_label.pack(side=tk.LEFT, padx=(0, 15))
        
        title = tk.Label(header_content, text="Gestión de Equipos", 
                        font=('Segoe UI', 22, 'bold'), bg=COLORS['primary'], fg='white')
        title.pack(side=tk.LEFT)
        
        subtitle = tk.Label(header, text="Administra los aparatos y máquinas del gimnasio",
                   font=('Segoe UI', 10), bg=COLORS['primary'], fg='#e0e0e0')
        subtitle.pack(pady=(0, 6))
        
        # ========== CONTENIDO PRINCIPAL ==========
        main_container = tk.Frame(self.window, bg=COLORS['background'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=12, pady=10)
        main_container.grid_columnconfigure(0, weight=0)
        main_container.grid_columnconfigure(1, weight=1)
        main_container.grid_rowconfigure(0, weight=1)

        # ========== TARJETA DE FORMULARIO (IZQUIERDA) ==========
        card_form = tk.Frame(main_container, bg=COLORS['card'], relief='flat',
                    highlightbackground=COLORS['border'], highlightthickness=1, width=360)
        card_form.grid(row=0, column=0, sticky='nsew', padx=(0, 10))
        card_form.grid_propagate(False)
        
        # Barra de título del formulario
        form_header = tk.Frame(card_form, bg=COLORS['secondary'], height=36)
        form_header.pack(fill=tk.X)
        form_header.pack_propagate(False)
        
        tk.Label(form_header, text="➕ Datos del Equipo", font=('Segoe UI', 11, 'bold'),
                bg=COLORS['secondary'], fg='white').pack(side=tk.LEFT, padx=15, pady=8)
        
        # Contenido del formulario
        form_content = tk.Frame(card_form, bg=COLORS['card'], padx=12, pady=12)
        form_content.pack(fill=tk.X)
        
        # Grid de campos
        campos_frame = tk.Frame(form_content, bg=COLORS['card'])
        campos_frame.pack(fill=tk.X)
        
        # Nombre
        nombre_frame = tk.Frame(campos_frame, bg=COLORS['card'])
        nombre_frame.pack(fill=tk.X, pady=4)
        
        tk.Label(nombre_frame, text="🏷️ Nombre del Equipo:", bg=COLORS['card'],
                font=('Segoe UI', 10, 'bold'), fg=COLORS['text']).pack(anchor='w')
        self.entry_nombre = tk.Entry(nombre_frame, font=('Segoe UI', 10), width=50,
                                     relief='flat', bg='#f8f9fa',
                                     highlightbackground=COLORS['border'], highlightthickness=1)
        self.entry_nombre.pack(fill=tk.X, pady=(5, 0), ipady=8)
        
        # Descripción
        desc_frame = tk.Frame(campos_frame, bg=COLORS['card'])
        desc_frame.pack(fill=tk.X, pady=(10, 4))
        
        tk.Label(desc_frame, text="📝 Descripción:", bg=COLORS['card'],
                font=('Segoe UI', 10, 'bold'), fg=COLORS['text']).pack(anchor='w')
        self.text_descripcion = tk.Text(desc_frame, font=('Segoe UI', 10), width=50, height=3,
                        relief='flat', bg='#f8f9fa',
                        highlightbackground=COLORS['border'], highlightthickness=1)
        self.text_descripcion.pack(fill=tk.X, pady=(4, 0), ipady=4)
        
        # Frame de botones
        botones_frame = tk.Frame(form_content, bg=COLORS['card'])
        botones_frame.pack(fill=tk.X, pady=(14, 5))
        
        # Botones centrados
        botones_inner = tk.Frame(botones_frame, bg=COLORS['card'])
        botones_inner.pack()
        
        self.btn_nuevo = crear_boton_estilizado(botones_inner, "✨ Nuevo", COLORS['info'])
        self.btn_nuevo.pack(side=tk.LEFT, padx=5)
        
        self.btn_guardar = crear_boton_estilizado(botones_inner, "💾 Guardar", COLORS['success'])
        self.btn_guardar.pack(side=tk.LEFT, padx=5)
        
        self.btn_eliminar = crear_boton_estilizado(botones_inner, "🗑️ Eliminar", COLORS['danger'])
        self.btn_eliminar.pack(side=tk.LEFT, padx=5)
        
        self.btn_limpiar = crear_boton_estilizado(botones_inner, "🔄 Limpiar", '#6c757d')
        self.btn_limpiar.pack(side=tk.LEFT, padx=5)
        
        # ========== TARJETA DE LISTA ==========
        # ========== TARJETA DE LISTA (DERECHA) ==========
        card_lista = tk.Frame(main_container, bg=COLORS['card'], relief='flat',
                     highlightbackground=COLORS['border'], highlightthickness=1)
        card_lista.grid(row=0, column=1, sticky='nsew')
        card_lista.grid_propagate(False)
        main_container.grid_columnconfigure(1, weight=1)
        
        # Barra de título de la lista
        lista_header = tk.Frame(card_lista, bg=COLORS['primary'], height=40)
        lista_header.pack(fill=tk.X)
        lista_header.pack_propagate(False)
        
        tk.Label(lista_header, text="📋 Equipos Registrados", font=('Segoe UI', 11, 'bold'),
                bg=COLORS['primary'], fg='white').pack(side=tk.LEFT, padx=15, pady=8)
        
        # Contenedor del Treeview
        tree_container = tk.Frame(card_lista, bg=COLORS['card'], padx=10, pady=10)
        tree_container.pack(fill=tk.BOTH, expand=True)
        tree_container.pack_propagate(False)

        table_frame = tk.Frame(
            tree_container,
            bg=COLORS['card'],
            highlightbackground=COLORS['border'],
            highlightthickness=1,
            padx=0,
            pady=0,
        )
        table_frame.pack(fill=tk.BOTH, expand=True)
        table_frame.grid_rowconfigure(0, weight=1, minsize=200)
        table_frame.grid_columnconfigure(0, weight=1)
        
        # Estilo del Treeview
        style = ttk.Style()
        style.configure(
            "Aparatos.Treeview", 
            background=COLORS['card'],
            foreground=COLORS['text'],
            fieldbackground=COLORS['card'],
            rowheight=35,
            font=('Segoe UI', 10),
            borderwidth=0,
        )
        style.configure(
            "Aparatos.Treeview.Heading",
            background=COLORS['primary'],
            foreground='white',
            font=('Segoe UI', 10, 'bold'),
            relief='flat',
            padding=(10, 6),
        )
        style.map(
            "Aparatos.Treeview", 
            background=[('selected', COLORS['primary_light'])],
            foreground=[('selected', 'white')]
        )
        
        columnas = ('id', 'nombre', 'descripcion')
        self.tree = ttk.Treeview(
            table_frame,
            columns=columnas,
            show='headings',
            style="Aparatos.Treeview",
            selectmode='browse'
        )
        
        self.tree.heading('id', text='🔢 ID')
        self.tree.heading('nombre', text='🏷️ Nombre')
        self.tree.heading('descripcion', text='📝 Descripción')
        
        self.tree.column('id', width=60, anchor='center')
        self.tree.column('nombre', width=200)
        self.tree.column('descripcion', width=400)
        
        vscroll = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        hscroll = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=vscroll.set, xscrollcommand=hscroll.set)
        
        self.tree.grid(row=0, column=0, sticky='nsew')
        vscroll.grid(row=0, column=1, sticky='ns')
        hscroll.grid(row=1, column=0, sticky='ew')

        # Placeholder cuando no hay datos
        self.empty_label = tk.Label(
            table_frame,
            text="No hay equipos registrados",
            bg=COLORS['card'],
            fg=COLORS['text_light'],
            font=('Segoe UI', 10)
        )

        # Mostrar placeholder inicial
        self.actualizar_lista([])
    
    def limpiar_formulario(self):
        """Limpia todos los campos del formulario"""
        self.entry_nombre.delete(0, tk.END)
        self.text_descripcion.delete('1.0', tk.END)
        self.aparato_seleccionado = None
    
    def cargar_aparato(self, aparato):
        """Carga los datos de un aparato en el formulario"""
        self.limpiar_formulario()
        self.aparato_seleccionado = aparato
        self.entry_nombre.insert(0, aparato.nombre)
        self.text_descripcion.insert('1.0', aparato.descripcion or '')
    
    def obtener_datos(self):
        """Obtiene los datos del formulario"""
        return {
            'nombre': self.entry_nombre.get().strip(),
            'descripcion': self.text_descripcion.get('1.0', tk.END).strip()
        }
    
    def actualizar_lista(self, aparatos):
        """Actualiza la lista de aparatos"""
        self._aparatos = list(aparatos)
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if not self._aparatos:
            # Mantener tabla visible y mostrar mensaje centrado sobre el área
            self.empty_label.lift(self.tree)
            self.empty_label.place(relx=0.5, rely=0.5, anchor='center')
        else:
            if self.empty_label.winfo_manager() == 'place':
                self.empty_label.place_forget()
            for aparato in self._aparatos:
                self.tree.insert('', tk.END, values=(
                    aparato.id,
                    aparato.nombre,
                    aparato.descripcion or ''
                ))
