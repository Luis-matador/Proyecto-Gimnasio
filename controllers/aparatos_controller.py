"""
Controlador de Aparatos
"""
from tkinter import messagebox
from models.aparato import Aparato
from views.aparatos_view import VistaAparatos

class ControladorAparatos:
    def __init__(self, parent, en_pestana=False):
        """Inicializa el controlador de aparatos
        Args:
            parent: Widget padre
            en_pestana: Si es True, la vista se integra en pestaña
        """
        self.vista = VistaAparatos(parent, en_pestana)
        self.configurar_eventos()
        self.cargar_aparatos()
    
    def configurar_eventos(self):
        """Configura los eventos de la vista"""
        self.vista.btn_nuevo.config(command=self.nuevo_aparato)
        self.vista.btn_guardar.config(command=self.guardar_aparato)
        self.vista.btn_eliminar.config(command=self.eliminar_aparato)
        self.vista.btn_limpiar.config(command=self.vista.limpiar_formulario)
        self.vista.tree.bind('<<TreeviewSelect>>', self.seleccionar_aparato)
    
    def cargar_aparatos(self):
        """Carga la lista de aparatos"""
        aparatos = Aparato.obtener_todos()
        self.vista.actualizar_lista(aparatos)
    
    def nuevo_aparato(self):
        """Prepara el formulario para un nuevo aparato"""
        self.vista.limpiar_formulario()
        self.vista.entry_nombre.focus()
    
    def guardar_aparato(self):
        """Guarda o actualiza un aparato"""
        datos = self.vista.obtener_datos()
        
        # Validaciones
        if not datos['nombre']:
            messagebox.showwarning("Atención", "El nombre es obligatorio")
            return
        
        try:
            if self.vista.aparato_seleccionado:
                # Actualizar
                aparato = self.vista.aparato_seleccionado
                aparato.nombre = datos['nombre']
                aparato.descripcion = datos['descripcion']
                aparato.guardar()
                messagebox.showinfo("Éxito", "Aparato actualizado correctamente")
            else:
                # Nuevo
                aparato = Aparato(
                    nombre=datos['nombre'],
                    descripcion=datos['descripcion']
                )
                aparato.guardar()
                messagebox.showinfo("Éxito", "Aparato creado correctamente")
            
            self.vista.limpiar_formulario()
            self.cargar_aparatos()
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
    
    def eliminar_aparato(self):
        """Elimina el aparato seleccionado"""
        if not self.vista.aparato_seleccionado:
            messagebox.showwarning("Atención", "Seleccione un aparato para eliminar")
            return
        
        respuesta = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Está seguro de eliminar el aparato {self.vista.aparato_seleccionado}?"
        )
        
        if respuesta:
            try:
                self.vista.aparato_seleccionado.eliminar()
                messagebox.showinfo("Éxito", "Aparato eliminado correctamente")
                self.vista.limpiar_formulario()
                self.cargar_aparatos()
            except Exception as e:
                messagebox.showerror("Error", f"Error al eliminar: {str(e)}")
    
    def seleccionar_aparato(self, event):
        """Maneja la selección de un aparato en la lista"""
        seleccion = self.vista.tree.selection()
        if seleccion:
            item = self.vista.tree.item(seleccion[0])
            aparato_id = item['values'][0]
            aparato = Aparato.obtener_por_id(aparato_id)
            if aparato:
                self.vista.cargar_aparato(aparato)
