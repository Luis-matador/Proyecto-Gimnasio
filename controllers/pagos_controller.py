"""
Controlador de Pagos
"""
from tkinter import messagebox
from models.pago import Recibo, Mensualidad, MESES
from views.pagos_view import VistaPagos

class ControladorPagos:
    def __init__(self, parent, en_pestana=False):
        """Inicializa el controlador de pagos
        Args:
            parent: Widget padre
            en_pestana: Si es True, la vista se integra en pestaña
        """
        self.vista = VistaPagos(parent, en_pestana)
        self.configurar_eventos()
        self.cargar_datos()
    
    def configurar_eventos(self):
        """Configura los eventos de la vista"""
        self.vista.btn_generar.config(command=self.generar_recibos)
        self.vista.btn_filtrar.config(command=self.filtrar_recibos)
        self.vista.btn_actualizar.config(command=self.cargar_recibos)
        self.vista.btn_marcar_pagado.config(command=self.marcar_pagado)
        self.vista.btn_marcar_no_pagado.config(command=self.marcar_no_pagado)
        self.vista.btn_actualizar_morosos.config(command=self.cargar_morosos)
        self.vista.btn_pagar_moroso.config(command=self.pagar_moroso)
        self.vista.tree_recibos.bind('<<TreeviewSelect>>', self.seleccionar_recibo)
        self.vista.tree_morosos.bind('<<TreeviewSelect>>', self.seleccionar_moroso)
    
    def cargar_datos(self):
        """Carga los datos iniciales"""
        self.cargar_recibos()
        self.cargar_morosos()
    
    def cargar_recibos(self):
        """Carga todos los recibos"""
        recibos = Recibo.obtener_todos()
        self.vista.actualizar_lista_recibos(recibos)
    
    def cargar_morosos(self):
        """Carga la lista de morosos"""
        morosos = Recibo.obtener_morosos()
        self.vista.actualizar_lista_morosos(morosos)
    
    def generar_recibos(self):
        """Genera recibos para un mes"""
        datos = self.vista.obtener_datos_generar()
        
        if datos['importe'] <= 0:
            messagebox.showwarning("Atención", "El importe debe ser mayor que 0")
            return
        
        respuesta = messagebox.askyesno(
            "Confirmar generación",
            f"¿Generar recibos para {MESES[datos['mes']-1]} {datos['anio']} con importe {datos['importe']:.2f}€?"
        )
        
        if respuesta:
            try:
                recibos_creados = Recibo.generar_recibos_mensuales(
                    datos['mes'], 
                    datos['anio'], 
                    datos['importe']
                )
                
                if recibos_creados > 0:
                    messagebox.showinfo(
                        "Éxito", 
                        f"Se han generado {recibos_creados} recibos para {MESES[datos['mes']-1]} {datos['anio']}"
                    )
                    self.vista.lbl_info_generar.config(
                        text=f"Generados {recibos_creados} recibos", 
                        fg='#27ae60'
                    )
                else:
                    messagebox.showinfo(
                        "Info", 
                        "No se han generado recibos nuevos (ya existían o no hay clientes activos)"
                    )
                
                self.cargar_recibos()
                self.cargar_morosos()
            
            except Exception as e:
                messagebox.showerror("Error", f"Error al generar recibos: {str(e)}")
    
    def filtrar_recibos(self):
        """Filtra los recibos por mes y año"""
        mes_filtro = self.vista.combo_filtro_mes.get()
        anio_filtro = self.vista.combo_filtro_anio.get()
        
        recibos = Recibo.obtener_todos()
        
        # Aplicar filtros
        recibos_filtrados = []
        for recibo in recibos:
            cumple_mes = mes_filtro == 'Todos' or MESES[recibo['mes']-1] == mes_filtro
            cumple_anio = anio_filtro == 'Todos' or str(recibo['anio']) == anio_filtro
            
            if cumple_mes and cumple_anio:
                recibos_filtrados.append(recibo)
        
        self.vista.actualizar_lista_recibos(recibos_filtrados)
    
    def seleccionar_recibo(self, event):
        """Maneja la selección de un recibo"""
        seleccion = self.vista.tree_recibos.selection()
        if seleccion:
            item = self.vista.tree_recibos.item(seleccion[0])
            self.recibo_seleccionado_id = item['values'][0]
        else:
            self.recibo_seleccionado_id = None
    
    def marcar_pagado(self):
        """Marca el recibo seleccionado como pagado"""
        if not hasattr(self, 'recibo_seleccionado_id') or not self.recibo_seleccionado_id:
            messagebox.showwarning("Atención", "Seleccione un recibo")
            return
        
        try:
            recibo = Recibo(id=self.recibo_seleccionado_id)
            recibo.marcar_pagado()
            messagebox.showinfo("Éxito", "Recibo marcado como pagado")
            self.cargar_recibos()
            self.cargar_morosos()
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def marcar_no_pagado(self):
        """Marca el recibo seleccionado como no pagado"""
        if not hasattr(self, 'recibo_seleccionado_id') or not self.recibo_seleccionado_id:
            messagebox.showwarning("Atención", "Seleccione un recibo")
            return
        
        try:
            recibo = Recibo(id=self.recibo_seleccionado_id)
            recibo.marcar_no_pagado()
            messagebox.showinfo("Éxito", "Recibo marcado como no pagado")
            self.cargar_recibos()
            self.cargar_morosos()
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def seleccionar_moroso(self, event):
        """Maneja la selección de un moroso"""
        seleccion = self.vista.tree_morosos.selection()
        if seleccion:
            item = self.vista.tree_morosos.item(seleccion[0])
            self.moroso_seleccionado_id = item['values'][0]
        else:
            self.moroso_seleccionado_id = None
    
    def pagar_moroso(self):
        """Marca el moroso seleccionado como pagado"""
        if not hasattr(self, 'moroso_seleccionado_id') or not self.moroso_seleccionado_id:
            messagebox.showwarning("Atención", "Seleccione un moroso de la lista")
            return
        
        try:
            recibo = Recibo(id=self.moroso_seleccionado_id)
            recibo.marcar_pagado()
            messagebox.showinfo("Éxito", "¡Pago registrado! El cliente ya no es moroso para este recibo.")
            self.cargar_recibos()
            self.cargar_morosos()
            self.moroso_seleccionado_id = None
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
