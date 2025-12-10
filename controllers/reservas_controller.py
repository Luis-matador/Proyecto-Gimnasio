"""
Controlador de Reservas
"""
from tkinter import messagebox
from datetime import datetime
from models.cliente import Cliente
from models.aparato import Aparato
from models.reserva import Reserva, DIAS_SEMANA
from views.reservas_view import VistaReservas

class ControladorReservas:
    def __init__(self, parent, en_pestana=False):
        """Inicializa el controlador de reservas
        Args:
            parent: Widget padre
            en_pestana: Si es True, la vista se integra en pestaña
        """
        self.vista = VistaReservas(parent, en_pestana)
        self.configurar_eventos()
        self.cargar_datos()
    
    def configurar_eventos(self):
        """Configura los eventos de la vista"""
        self.vista.btn_reservar.config(command=self.crear_reserva)
        self.vista.btn_cancelar_reserva.config(command=self.cancelar_reserva)
        self.vista.btn_ver_ocupacion.config(command=self.ver_ocupacion)
        self.vista.btn_eliminar_reserva.config(command=self.eliminar_reserva)
        self.vista.tree_reservas.bind('<<TreeviewSelect>>', self.seleccionar_reserva)
        # Evento al cambiar aparato o día para actualizar horas ocupadas
        self.vista.combo_aparato.bind('<<ComboboxSelected>>', self._actualizar_horas_ocupadas)
        self.vista.combo_dia.bind('<<ComboboxSelected>>', self._actualizar_horas_ocupadas)
    
    def _obtener_dia_laborable_actual(self):
        """Retorna el índice del día laborable actual (0=Lunes...4=Viernes). 
        Si es fin de semana retorna 0 (Lunes)"""
        dia_semana = datetime.now().weekday()  # 0=Lunes, 6=Domingo
        if dia_semana > 4:  # Sábado(5) o Domingo(6)
            return 0  # Retornar Lunes
        return dia_semana
    
    def cargar_datos(self):
        """Carga los datos iniciales"""
        clientes = Cliente.obtener_todos()
        aparatos = Aparato.obtener_todos()
        self.vista.actualizar_combos(clientes, aparatos)
        self.cargar_reservas()
        
        # Cargar ocupación del día actual por defecto
        dia_actual = self._obtener_dia_laborable_actual()
        self.vista.combo_dia_filtro.current(dia_actual)
        self.vista.combo_dia.current(dia_actual)
        self._cargar_ocupacion_dia(dia_actual)
        self._actualizar_horas_ocupadas()
    
    def _cargar_ocupacion_dia(self, dia_semana):
        """Carga la ocupación de un día específico"""
        reservas = Reserva.obtener_por_dia(dia_semana)
        self.vista.actualizar_ocupacion(reservas)
    
    def cargar_reservas(self):
        """Carga todas las reservas"""
        reservas = Reserva.obtener_todas()
        self.vista.actualizar_lista_reservas(reservas)
    
    def crear_reserva(self):
        """Crea una nueva reserva"""
        datos = self.vista.obtener_datos_reserva()
        
        # Validaciones
        if not datos['cliente']:
            messagebox.showwarning("Atención", "Seleccione un cliente")
            return
        
        if not datos['aparato']:
            messagebox.showwarning("Atención", "Seleccione un aparato")
            return
        
        if not datos['hora']:
            messagebox.showwarning("Atención", "Seleccione una hora")
            return
        
        if datos['dia_semana'] < 0 or datos['dia_semana'] > 4:
            messagebox.showwarning("Atención", "El día seleccionado no es laborable (L-V)")
            return
        
        # Verificar disponibilidad
        if not Reserva.verificar_disponibilidad(
            datos['aparato'].id, 
            datos['dia_semana'], 
            datos['hora']
        ):
            messagebox.showwarning(
                "No disponible",
                f"El aparato {datos['aparato']} ya está reservado el {DIAS_SEMANA[datos['dia_semana']]} a las {datos['hora']}"
            )
            return
        
        try:
            reserva = Reserva(
                cliente_id=datos['cliente'].id,
                aparato_id=datos['aparato'].id,
                dia_semana=datos['dia_semana'],
                hora=datos['hora']
            )
            reserva.guardar()
            
            messagebox.showinfo(
                "Éxito", 
                f"Reserva creada:\n{datos['cliente']}\n{datos['aparato']}\n{DIAS_SEMANA[datos['dia_semana']]} {datos['hora']}"
            )
            
            self.cargar_reservas()
            self.vista.lbl_info.config(text="Reserva creada correctamente", fg='#27ae60')
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al crear reserva: {str(e)}")
    
    def cancelar_reserva(self):
        """Cancela la reserva basándose en los datos del formulario"""
        datos = self.vista.obtener_datos_reserva()
        
        if not datos['aparato'] or not datos['hora']:
            messagebox.showwarning("Atención", "Seleccione aparato y hora para cancelar")
            return
        
        # Buscar la reserva
        reservas = Reserva.obtener_por_aparato_y_dia(datos['aparato'].id, datos['dia_semana'])
        reserva_encontrada = None
        
        for r in reservas:
            if r['hora'] == datos['hora']:
                reserva_encontrada = r
                break
        
        if not reserva_encontrada:
            messagebox.showinfo("Info", "No hay reserva para ese horario")
            return
        
        respuesta = messagebox.askyesno(
            "Confirmar cancelación",
            f"¿Cancelar reserva de {reserva_encontrada['cliente_nombre']} el {DIAS_SEMANA[datos['dia_semana']]} a las {datos['hora']}?"
        )
        
        if respuesta:
            try:
                reserva = Reserva(id=reserva_encontrada['id'])
                reserva.eliminar()
                messagebox.showinfo("Éxito", "Reserva cancelada")
                self.cargar_reservas()
            except Exception as e:
                messagebox.showerror("Error", f"Error al cancelar: {str(e)}")
    
    def ver_ocupacion(self):
        """Muestra la ocupación de un día"""
        dia_semana = self.vista.combo_dia_filtro.current()
        reservas = Reserva.obtener_por_dia(dia_semana)
        self.vista.actualizar_ocupacion(reservas)
        
        if not reservas:
            messagebox.showinfo("Info", f"No hay reservas para el {DIAS_SEMANA[dia_semana]}")
    
    def seleccionar_reserva(self, event):
        """Maneja la selección de una reserva"""
        seleccion = self.vista.tree_reservas.selection()
        if seleccion:
            item = self.vista.tree_reservas.item(seleccion[0])
            self.reserva_seleccionada_id = item['values'][0]
        else:
            self.reserva_seleccionada_id = None
    
    def eliminar_reserva(self):
        """Elimina la reserva seleccionada en la lista"""
        if not hasattr(self, 'reserva_seleccionada_id') or not self.reserva_seleccionada_id:
            messagebox.showwarning("Atención", "Seleccione una reserva para eliminar")
            return
        
        respuesta = messagebox.askyesno(
            "Confirmar eliminación",
            "¿Está seguro de eliminar esta reserva?"
        )
        
        if respuesta:
            try:
                reserva = Reserva(id=self.reserva_seleccionada_id)
                reserva.eliminar()
                messagebox.showinfo("Éxito", "Reserva eliminada")
                self.reserva_seleccionada_id = None
                self.cargar_reservas()
            except Exception as e:
                messagebox.showerror("Error", f"Error al eliminar: {str(e)}")
    
    def _actualizar_horas_ocupadas(self, event=None):
        """Actualiza el combo de horas marcando en rojo las ocupadas"""
        datos = self.vista.obtener_datos_reserva()
        
        if not datos['aparato']:
            return
            
        dia_semana = datos['dia_semana']
        aparato_id = datos['aparato'].id
        
        # Obtener reservas del aparato en ese día
        reservas = Reserva.obtener_por_aparato_y_dia(aparato_id, dia_semana)
        horas_ocupadas = {r['hora'] for r in reservas}
        
        # Actualizar la vista con las horas ocupadas
        self.vista.marcar_horas_ocupadas(horas_ocupadas)
