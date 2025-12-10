"""
Modelo de Pagos y Mensualidades
"""
from config.database import get_connection
from datetime import date

MESES = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 
         'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre']

class Mensualidad:
    def __init__(self, id=None, mes=1, anio=2025, importe=30.0):
        self.id = id
        self.mes = mes
        self.anio = anio
        self.importe = importe
    
    @staticmethod
    def obtener_todas():
        """Obtiene todas las mensualidades"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM mensualidades ORDER BY anio DESC, mes DESC")
        rows = cursor.fetchall()
        conn.close()
        return [Mensualidad(**dict(row)) for row in rows]
    
    @staticmethod
    def obtener_por_id(id):
        """Obtiene una mensualidad por su ID"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM mensualidades WHERE id = ?", (id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Mensualidad(**dict(row))
        return None
    
    @staticmethod
    def obtener_por_mes_anio(mes, anio):
        """Obtiene una mensualidad por mes y año"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM mensualidades WHERE mes = ? AND anio = ?", (mes, anio))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Mensualidad(**dict(row))
        return None
    
    def guardar(self):
        """Guarda o actualiza la mensualidad"""
        conn = get_connection()
        cursor = conn.cursor()
        
        if self.id:
            cursor.execute('''
                UPDATE mensualidades SET mes=?, anio=?, importe=? WHERE id=?
            ''', (self.mes, self.anio, self.importe, self.id))
        else:
            cursor.execute('''
                INSERT INTO mensualidades (mes, anio, importe) VALUES (?, ?, ?)
            ''', (self.mes, self.anio, self.importe))
            self.id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        return self.id
    
    def __str__(self):
        return f"{MESES[self.mes-1]} {self.anio} - {self.importe}€"


class Recibo:
    def __init__(self, id=None, cliente_id=None, mensualidad_id=None, fecha_emision=None, fecha_pago=None, pagado=0):
        self.id = id
        self.cliente_id = cliente_id
        self.mensualidad_id = mensualidad_id
        self.fecha_emision = fecha_emision
        self.fecha_pago = fecha_pago
        self.pagado = pagado
    
    @staticmethod
    def obtener_todos():
        """Obtiene todos los recibos"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, c.nombre || ' ' || c.apellidos as cliente_nombre, 
                   m.mes, m.anio, m.importe
            FROM recibos r
            JOIN clientes c ON r.cliente_id = c.id
            JOIN mensualidades m ON r.mensualidad_id = m.id
            ORDER BY m.anio DESC, m.mes DESC, c.apellidos
        ''')
        rows = cursor.fetchall()
        conn.close()
        return rows
    
    @staticmethod
    def obtener_por_mensualidad(mensualidad_id):
        """Obtiene los recibos de una mensualidad específica"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, c.nombre || ' ' || c.apellidos as cliente_nombre, 
                   m.mes, m.anio, m.importe
            FROM recibos r
            JOIN clientes c ON r.cliente_id = c.id
            JOIN mensualidades m ON r.mensualidad_id = m.id
            WHERE r.mensualidad_id = ?
            ORDER BY c.apellidos
        ''', (mensualidad_id,))
        rows = cursor.fetchall()
        conn.close()
        return rows
    
    @staticmethod
    def obtener_morosos():
        """Obtiene los clientes morosos (recibos sin pagar)"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, c.nombre || ' ' || c.apellidos as cliente_nombre, c.dni, c.telefono,
                   m.mes, m.anio, m.importe
            FROM recibos r
            JOIN clientes c ON r.cliente_id = c.id
            JOIN mensualidades m ON r.mensualidad_id = m.id
            WHERE r.pagado = 0
            ORDER BY m.anio, m.mes, c.apellidos
        ''')
        rows = cursor.fetchall()
        conn.close()
        return rows
    
    @staticmethod
    def generar_recibos_mensuales(mes, anio, importe):
        """Genera recibos para todos los clientes activos de un mes"""
        # Primero crear o actualizar la mensualidad
        mensualidad = Mensualidad.obtener_por_mes_anio(mes, anio)
        if not mensualidad:
            mensualidad = Mensualidad(mes=mes, anio=anio, importe=importe)
            mensualidad.guardar()
        else:
            mensualidad.importe = importe
            mensualidad.guardar()
        
        conn = get_connection()
        cursor = conn.cursor()
        
        # Obtener clientes activos
        cursor.execute("SELECT id FROM clientes WHERE activo = 1")
        clientes = cursor.fetchall()
        
        recibos_creados = 0
        for cliente in clientes:
            # Verificar si ya existe el recibo
            cursor.execute('''
                SELECT COUNT(*) FROM recibos 
                WHERE cliente_id = ? AND mensualidad_id = ?
            ''', (cliente['id'], mensualidad.id))
            
            if cursor.fetchone()[0] == 0:
                cursor.execute('''
                    INSERT INTO recibos (cliente_id, mensualidad_id, fecha_emision, pagado)
                    VALUES (?, ?, ?, 0)
                ''', (cliente['id'], mensualidad.id, date.today().isoformat()))
                recibos_creados += 1
        
        conn.commit()
        conn.close()
        return recibos_creados
    
    def marcar_pagado(self):
        """Marca el recibo como pagado"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE recibos SET pagado = 1, fecha_pago = ? WHERE id = ?
        ''', (date.today().isoformat(), self.id))
        conn.commit()
        conn.close()
    
    def marcar_no_pagado(self):
        """Marca el recibo como no pagado"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE recibos SET pagado = 0, fecha_pago = NULL WHERE id = ?
        ''', (self.id,))
        conn.commit()
        conn.close()
