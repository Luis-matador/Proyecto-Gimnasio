"""
Estilos y temas para la aplicación GymForTheMoment
Diseño moderno con colores consistentes
"""
import tkinter as tk
from tkinter import ttk

# Paleta de colores moderna
COLORS = {
    'primary': '#667eea',        # Índigo vibrante
    'primary_dark': '#5a67d8',   # Índigo oscuro
    'primary_light': '#818CF8',  # Índigo claro
    'secondary': '#764ba2',      # Púrpura
    'secondary_dark': '#5a3d7a', # Púrpura oscuro
    'accent': '#F59E0B',         # Ámbar
    'danger': '#e53e3e',         # Rojo
    'danger_dark': '#c53030',    # Rojo oscuro
    'warning': '#ed8936',        # Naranja
    'info': '#4299e1',           # Azul
    'success': '#48bb78',        # Verde
    'dark': '#1E293B',           # Slate oscuro
    'dark_secondary': '#334155', # Slate medio
    'light': '#F8FAFC',          # Casi blanco
    'gray': '#64748B',           # Gris slate
    'gray_light': '#E2E8F0',     # Gris claro
    'white': '#FFFFFF',
    'card_bg': '#FFFFFF',
    'sidebar_bg': '#1E293B',
    'main_bg': '#F1F5F9',
    # Aliases para compatibilidad
    'background': '#f7fafc',
    'card': '#ffffff',
    'border': '#e2e8f0',
    'text': '#2d3748',
    'text_light': '#718096',
}

# Fuentes
FONTS = {
    'title': ('Segoe UI', 24, 'bold'),
    'subtitle': ('Segoe UI', 14),
    'heading': ('Segoe UI', 16, 'bold'),
    'subheading': ('Segoe UI', 12, 'bold'),
    'body': ('Segoe UI', 11),
    'body_bold': ('Segoe UI', 11, 'bold'),
    'small': ('Segoe UI', 10),
    'button': ('Segoe UI', 10, 'bold'),
    'icon': ('Segoe UI', 20),
}

# Iconos (usando caracteres Unicode)
ICONS = {
    'home': '🏠',
    'users': '👥',
    'equipment': '🏋️',
    'calendar': '📅',
    'money': '💰',
    'search': '🔍',
    'add': '➕',
    'edit': '✏️',
    'delete': '🗑️',
    'save': '💾',
    'clear': '🔄',
    'check': '✅',
    'warning': '⚠️',
    'info': 'ℹ️',
    'gym': '🏋️‍♂️',
    'clock': '🕐',
    'star': '⭐',
    'chart': '📊',
    'list': '📋',
    'person': '👤',
    'phone': '📞',
    'email': '📧',
    'id': '🪪',
}


def configurar_estilos():
    """Configura los estilos ttk para toda la aplicación"""
    style = ttk.Style()
    
    # Tema base
    style.theme_use('clam')
    
    # Estilo para Notebook (pestañas principales)
    style.configure('Main.TNotebook', 
                    background=COLORS['main_bg'],
                    borderwidth=0)
    
    style.configure('Main.TNotebook.Tab',
                    font=FONTS['body_bold'],
                    padding=[20, 12],
                    background=COLORS['gray_light'],
                    foreground=COLORS['dark'])
    
    style.map('Main.TNotebook.Tab',
              background=[('selected', COLORS['primary']), ('active', COLORS['primary_light'])],
              foreground=[('selected', COLORS['white']), ('active', COLORS['white'])])
    
    # Estilo para sub-pestañas
    style.configure('Sub.TNotebook',
                    background=COLORS['white'],
                    borderwidth=0)
    
    style.configure('Sub.TNotebook.Tab',
                    font=FONTS['small'],
                    padding=[15, 8],
                    background=COLORS['gray_light'],
                    foreground=COLORS['dark'])
    
    style.map('Sub.TNotebook.Tab',
              background=[('selected', COLORS['secondary']), ('active', COLORS['secondary_dark'])],
              foreground=[('selected', COLORS['white']), ('active', COLORS['white'])])
    
    # Estilo para Treeview (tablas)
    style.configure('Custom.Treeview',
                    font=FONTS['body'],
                    rowheight=35,
                    background=COLORS['white'],
                    foreground=COLORS['dark'],
                    fieldbackground=COLORS['white'],
                    borderwidth=0)
    
    style.configure('Custom.Treeview.Heading',
                    font=FONTS['body_bold'],
                    background=COLORS['primary'],
                    foreground=COLORS['white'],
                    padding=[10, 8])
    
    style.map('Custom.Treeview',
              background=[('selected', COLORS['primary_light'])],
              foreground=[('selected', COLORS['white'])])
    
    # Estilo para Combobox
    style.configure('Custom.TCombobox',
                    font=FONTS['body'],
                    padding=8,
                    fieldbackground=COLORS['white'],
                    background=COLORS['white'],
                    foreground=COLORS['dark'],
                    selectbackground=COLORS['primary'],
                    selectforeground=COLORS['white'])
    
    style.map('TCombobox',
              fieldbackground=[('readonly', COLORS['white']), ('disabled', COLORS['gray_light'])],
              foreground=[('readonly', COLORS['dark']), ('disabled', COLORS['gray'])],
              selectbackground=[('readonly', COLORS['primary'])],
              selectforeground=[('readonly', COLORS['white'])])
    
    # Estilo para Entry
    style.configure('Custom.TEntry',
                    font=FONTS['body'],
                    padding=10)
    
    # Scrollbar
    style.configure('Custom.Vertical.TScrollbar',
                    background=COLORS['gray_light'],
                    troughcolor=COLORS['white'],
                    borderwidth=0,
                    arrowsize=14)
    
    return style


class BotonModerno(tk.Button):
    """Botón con estilo moderno y efectos hover"""
    
    def __init__(self, parent, text="", icon="", color="primary", size="normal", **kwargs):
        # Determinar colores según el tipo
        color_map = {
            'primary': (COLORS['primary'], COLORS['primary_dark']),
            'secondary': (COLORS['secondary'], COLORS['secondary_dark']),
            'danger': (COLORS['danger'], COLORS['danger_dark']),
            'warning': (COLORS['warning'], COLORS['accent']),
            'info': (COLORS['info'], COLORS['primary']),
            'gray': (COLORS['gray'], COLORS['dark_secondary']),
        }
        
        self.bg_normal, self.bg_hover = color_map.get(color, color_map['primary'])
        
        # Tamaño
        if size == "small":
            padding = {'padx': 12, 'pady': 6}
            font = FONTS['small']
        elif size == "large":
            padding = {'padx': 25, 'pady': 12}
            font = FONTS['body_bold']
        else:
            padding = {'padx': 18, 'pady': 8}
            font = FONTS['button']
        
        # Texto con icono
        display_text = f"{icon} {text}".strip() if icon else text
        
        super().__init__(
            parent,
            text=display_text,
            font=font,
            bg=self.bg_normal,
            fg=COLORS['white'],
            activebackground=self.bg_hover,
            activeforeground=COLORS['white'],
            relief='flat',
            cursor='hand2',
            bd=0,
            **padding,
            **kwargs
        )
        
        # Efectos hover
        self.bind('<Enter>', self._on_enter)
        self.bind('<Leave>', self._on_leave)
    
    def _on_enter(self, e):
        self.configure(bg=self.bg_hover)
    
    def _on_leave(self, e):
        self.configure(bg=self.bg_normal)


class EntryModerno(tk.Frame):
    """Entry con etiqueta y estilo moderno"""
    
    def __init__(self, parent, label="", icon="", placeholder="", **kwargs):
        super().__init__(parent, bg=COLORS['white'])
        
        # Frame contenedor
        self.configure(bg=COLORS['white'])
        
        # Etiqueta
        if label:
            label_text = f"{icon} {label}" if icon else label
            self.label = tk.Label(
                self,
                text=label_text,
                font=FONTS['small'],
                bg=COLORS['white'],
                fg=COLORS['gray'],
                anchor='w'
            )
            self.label.pack(fill=tk.X, pady=(0, 4))
        
        # Frame del entry con borde
        self.entry_frame = tk.Frame(
            self,
            bg=COLORS['gray_light'],
            highlightbackground=COLORS['gray_light'],
            highlightthickness=2
        )
        self.entry_frame.pack(fill=tk.X)
        
        # Entry
        self.entry = tk.Entry(
            self.entry_frame,
            font=FONTS['body'],
            relief='flat',
            bg=COLORS['white'],
            fg=COLORS['dark'],
            insertbackground=COLORS['primary'],
            **kwargs
        )
        self.entry.pack(fill=tk.X, padx=2, pady=2, ipady=8)
        
        # Placeholder
        self.placeholder = placeholder
        if placeholder:
            self.entry.insert(0, placeholder)
            self.entry.configure(fg=COLORS['gray'])
            self.entry.bind('<FocusIn>', self._on_focus_in)
            self.entry.bind('<FocusOut>', self._on_focus_out)
        
        # Efectos de foco
        self.entry.bind('<FocusIn>', self._on_focus, add='+')
        self.entry.bind('<FocusOut>', self._on_blur, add='+')
    
    def _on_focus(self, e):
        self.entry_frame.configure(highlightbackground=COLORS['primary'])
    
    def _on_blur(self, e):
        self.entry_frame.configure(highlightbackground=COLORS['gray_light'])
    
    def _on_focus_in(self, e):
        if self.entry.get() == self.placeholder:
            self.entry.delete(0, tk.END)
            self.entry.configure(fg=COLORS['dark'])
    
    def _on_focus_out(self, e):
        if not self.entry.get():
            self.entry.insert(0, self.placeholder)
            self.entry.configure(fg=COLORS['gray'])
    
    def get(self):
        value = self.entry.get()
        if value == self.placeholder:
            return ""
        return value.strip()
    
    def set(self, value):
        self.entry.delete(0, tk.END)
        if value:
            self.entry.insert(0, value)
            self.entry.configure(fg=COLORS['dark'])
        elif self.placeholder:
            self.entry.insert(0, self.placeholder)
            self.entry.configure(fg=COLORS['gray'])
    
    def clear(self):
        self.set("")


class TarjetaEstadistica(tk.Frame):
    """Tarjeta para mostrar estadísticas con icono"""
    
    def __init__(self, parent, titulo="", valor="0", icono="", color="primary", **kwargs):
        super().__init__(parent, bg=COLORS['white'], **kwargs)
        
        self.configure(
            highlightbackground=COLORS['gray_light'],
            highlightthickness=1
        )
        
        color_icon = COLORS.get(color, COLORS['primary'])
        
        # Layout horizontal
        frame_icono = tk.Frame(self, bg=color_icon, width=60)
        frame_icono.pack(side=tk.LEFT, fill=tk.Y)
        frame_icono.pack_propagate(False)
        
        lbl_icono = tk.Label(
            frame_icono,
            text=icono,
            font=('Segoe UI', 24),
            bg=color_icon,
            fg=COLORS['white']
        )
        lbl_icono.place(relx=0.5, rely=0.5, anchor='center')
        
        # Contenido
        frame_contenido = tk.Frame(self, bg=COLORS['white'])
        frame_contenido.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        self.lbl_valor = tk.Label(
            frame_contenido,
            text=str(valor),
            font=FONTS['title'],
            bg=COLORS['white'],
            fg=COLORS['dark']
        )
        self.lbl_valor.pack(anchor='w')
        
        self.lbl_titulo = tk.Label(
            frame_contenido,
            text=titulo,
            font=FONTS['small'],
            bg=COLORS['white'],
            fg=COLORS['gray']
        )
        self.lbl_titulo.pack(anchor='w')
    
    def actualizar(self, valor):
        self.lbl_valor.configure(text=str(valor))


class ScrollableFrame(tk.Frame):
    """Frame con scroll vertical"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        # Canvas
        self.canvas = tk.Canvas(self, bg=self['bg'], highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self, orient='vertical', command=self.canvas.yview)
        
        self.scrollable_frame = tk.Frame(self.canvas, bg=self['bg'])
        self.scrollable_frame.bind('<Configure>', 
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox('all')))
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor='nw')
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Activar scroll al entrar/salir del área (incluye hijos como Entry)
        self.scrollable_frame.bind('<Enter>', self._bind_mousewheel)
        self.scrollable_frame.bind('<Leave>', self._unbind_mousewheel)

    def _bind_mousewheel(self, event=None):
        # bind_all mientras el cursor está dentro del panel para capturar scroll en hijos
        self.canvas.bind_all('<MouseWheel>', self._on_mousewheel)

    def _unbind_mousewheel(self, event=None):
        # Solo desactivar si el puntero realmente está fuera del contenedor
        x, y = self.winfo_pointerxy()
        widget_under = self.winfo_containing(x, y)
        if not widget_under or not self._is_descendant(widget_under):
            self.canvas.unbind_all('<MouseWheel>')

    def _is_descendant(self, widget):
        """Comprueba si widget está dentro de este ScrollableFrame"""
        while widget:
            if widget == self:
                return True
            widget = widget.master
        return False
    
    def _on_mousewheel(self, event):
        # Si el evento no viene de un hijo de este scrollable, ignorar
        if not self._is_descendant(event.widget):
            return
        self.canvas.yview_scroll(int(-1*(event.delta/120)), 'units')


# ============ FUNCIONES HELPER ============

def crear_boton_estilizado(parent, texto, color, **kwargs):
    """
    Crea un botón con estilo moderno y efectos hover.
    
    Args:
        parent: Widget padre
        texto: Texto del botón (puede incluir emoji)
        color: Color de fondo del botón
        **kwargs: Argumentos adicionales para el botón
    
    Returns:
        tk.Button: Botón estilizado
    """
    # Calcular color hover (más oscuro)
    def oscurecer_color(hex_color, factor=0.85):
        hex_color = hex_color.lstrip('#')
        r = int(int(hex_color[0:2], 16) * factor)
        g = int(int(hex_color[2:4], 16) * factor)
        b = int(int(hex_color[4:6], 16) * factor)
        return f'#{r:02x}{g:02x}{b:02x}'
    
    color_hover = oscurecer_color(color)
    
    btn = tk.Button(
        parent,
        text=texto,
        font=('Segoe UI', 10, 'bold'),
        bg=color,
        fg='white',
        activebackground=color_hover,
        activeforeground='white',
        relief='flat',
        cursor='hand2',
        padx=18,
        pady=8,
        bd=0,
        **kwargs
    )
    
    # Efectos hover
    def on_enter(e):
        btn.configure(bg=color_hover)
    
    def on_leave(e):
        btn.configure(bg=color)
    
    btn.bind('<Enter>', on_enter)
    btn.bind('<Leave>', on_leave)
    
    return btn


def crear_icono_label(parent, icono, texto, **kwargs):
    """
    Crea un label con icono y texto.
    
    Args:
        parent: Widget padre
        icono: Emoji o carácter de icono
        texto: Texto a mostrar
        **kwargs: Argumentos adicionales para el label
    
    Returns:
        tk.Label: Label con icono
    """
    return tk.Label(
        parent,
        text=f"{icono} {texto}",
        font=kwargs.pop('font', ('Segoe UI', 11)),
        **kwargs
    )


def aplicar_estilos(root):
    """
    Aplica los estilos globales a la aplicación.
    
    Args:
        root: Ventana raíz de Tkinter
    """
    configurar_estilos()
    root.option_add('*Font', 'Segoe UI 10')
    root.option_add('*Background', COLORS['background'])
