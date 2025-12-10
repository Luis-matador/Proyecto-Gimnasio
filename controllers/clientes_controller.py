"""
Controlador de Clientes
"""
from tkinter import messagebox
from models.cliente import Cliente
from views.clientes_view import VistaClientes

class ControladorClientes:
    def __init__(self, parent, en_pestana=False):
        """Inicializa el controlador de clientes
        Args:
            parent: Widget padre
            en_pestana: Si es True, la vista se integra en pestaña
        """
        self.vista = VistaClientes(parent, en_pestana)
        self.configurar_eventos()
        self.cargar_clientes()
    
    def configurar_eventos(self):
        """Configura los eventos de la vista"""
        self.vista.btn_nuevo.config(command=self.nuevo_cliente)
        self.vista.btn_guardar.config(command=self.guardar_cliente)
        self.vista.btn_eliminar.config(command=self.eliminar_cliente)
        self.vista.btn_limpiar.config(command=self.vista.limpiar_formulario)
        self.vista.tree.bind('<<TreeviewSelect>>', self.seleccionar_cliente)
    
    def cargar_clientes(self):
        """Carga la lista de clientes"""
        clientes = Cliente.obtener_todos()
        self.vista.actualizar_lista(clientes)
    
    def nuevo_cliente(self):
        """Prepara el formulario para un nuevo cliente"""
        self.vista.limpiar_formulario()
        self.vista.entries['nombre'].focus()
    
    def guardar_cliente(self):
        """Guarda o actualiza un cliente"""
        datos = self.vista.obtener_datos()
        
        # Validaciones
        if not datos['nombre']:
            messagebox.showwarning("Atención", "El nombre es obligatorio")
            return
        
        if not datos['apellidos']:
            messagebox.showwarning("Atención", "Los apellidos son obligatorios")
            return
        
        if not datos['dni']:
            messagebox.showwarning("Atención", "El DNI es obligatorio")
            return
        
        # Verificar DNI duplicado
        cliente_existente = Cliente.buscar_por_dni(datos['dni'])
        if cliente_existente:
            if not self.vista.cliente_seleccionado or cliente_existente.id != self.vista.cliente_seleccionado.id:
                messagebox.showwarning("Atención", "Ya existe un cliente con ese DNI")
                return
        
        try:
            if self.vista.cliente_seleccionado:
                # Actualizar
                cliente = self.vista.cliente_seleccionado
                cliente.nombre = datos['nombre']
                cliente.apellidos = datos['apellidos']
                cliente.dni = datos['dni']
                cliente.telefono = datos['telefono']
                cliente.email = datos['email']
                cliente.guardar()
                messagebox.showinfo("Éxito", "Cliente actualizado correctamente")
            else:
                # Nuevo
                cliente = Cliente(
                    nombre=datos['nombre'],
                    apellidos=datos['apellidos'],
                    dni=datos['dni'],
                    telefono=datos['telefono'],
                    email=datos['email']
                )
                cliente.guardar()
                messagebox.showinfo("Éxito", "Cliente creado correctamente")
            
            self.vista.limpiar_formulario()
            self.cargar_clientes()
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
    
    def eliminar_cliente(self):
        """Elimina el cliente seleccionado"""
        if not self.vista.cliente_seleccionado:
            messagebox.showwarning("Atención", "Seleccione un cliente para eliminar")
            return
        
        respuesta = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Está seguro de eliminar al cliente {self.vista.cliente_seleccionado}?"
        )
        
        if respuesta:
            try:
                self.vista.cliente_seleccionado.eliminar()
                messagebox.showinfo("Éxito", "Cliente eliminado correctamente")
                self.vista.limpiar_formulario()
                self.cargar_clientes()
            except Exception as e:
                messagebox.showerror("Error", f"Error al eliminar: {str(e)}")
    
    def seleccionar_cliente(self, event):
        """Maneja la selección de un cliente en la lista"""
        seleccion = self.vista.tree.selection()
        if seleccion:
            item = self.vista.tree.item(seleccion[0])
            cliente_id = item['values'][0]
            cliente = Cliente.obtener_por_id(cliente_id)
            if cliente:
                self.vista.cargar_cliente(cliente)
