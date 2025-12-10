"""
GymForTheMoment - Sistema de Gestión de Gimnasio
Punto de entrada de la aplicación - Arquitectura MVC
"""
import tkinter as tk
import sys
import os

# Añadir el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.database import init_database
from views.main_view import VistaPrincipal
from controllers.clientes_controller import ControladorClientes
from controllers.aparatos_controller import ControladorAparatos
from controllers.reservas_controller import ControladorReservas
from controllers.pagos_controller import ControladorPagos


class AplicacionGimnasio:
    """
    Clase principal de la aplicación.
    Coordina la inicialización de la vista principal y los controladores MVC.
    """
    
    def __init__(self):
        # Inicializar base de datos
        init_database()
        
        # Crear ventana principal
        self.root = tk.Tk()
        
        # Crear la vista principal
        self.vista_principal = VistaPrincipal(self.root)
        
        # Inicializar controladores MVC en sus respectivas pestañas
        self._inicializar_controladores()
        
        # Configurar callback para cambio de pestañas
        self.vista_principal.set_on_tab_changed(self._on_tab_changed)
        
        # Cargar estadísticas iniciales
        self._actualizar_estadisticas()
    
    def _inicializar_controladores(self):
        """Inicializa los controladores MVC en sus respectivas pestañas"""
        self.ctrl_clientes = ControladorClientes(
            self.vista_principal.get_tab_clientes(), 
            en_pestana=True
        )
        self.ctrl_aparatos = ControladorAparatos(
            self.vista_principal.get_tab_aparatos(), 
            en_pestana=True
        )
        self.ctrl_reservas = ControladorReservas(
            self.vista_principal.get_tab_reservas(), 
            en_pestana=True
        )
        self.ctrl_pagos = ControladorPagos(
            self.vista_principal.get_tab_pagos(), 
            en_pestana=True
        )
    
    def _on_tab_changed(self, tab_index):
        """Callback cuando se cambia de pestaña - actualiza los datos"""
        if tab_index == 0:  # Inicio
            self._actualizar_estadisticas()
        elif tab_index == 1:  # Clientes
            self.ctrl_clientes.cargar_clientes()
        elif tab_index == 2:  # Aparatos
            self.ctrl_aparatos.cargar_aparatos()
        elif tab_index == 3:  # Reservas
            self.ctrl_reservas.cargar_datos()
        elif tab_index == 4:  # Pagos
            self.ctrl_pagos.cargar_datos()
    
    def _actualizar_estadisticas(self):
        """Actualiza las estadísticas del dashboard"""
        from models.cliente import Cliente
        from models.aparato import Aparato
        from models.reserva import Reserva
        from models.pago import Recibo
        
        stats = {
            'clientes': len(Cliente.obtener_todos()),
            'aparatos': len(Aparato.obtener_todos()),
            'reservas': len(Reserva.obtener_todas()),
            'morosos': len(Recibo.obtener_morosos())
        }
        self.vista_principal.actualizar_estadisticas(stats)
    
    def ejecutar(self):
        """Ejecuta la aplicación"""
        self.vista_principal.centrar_ventana()
        self.root.mainloop()


if __name__ == "__main__":
    app = AplicacionGimnasio()
    app.ejecutar()
