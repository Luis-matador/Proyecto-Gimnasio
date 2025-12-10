"""
Modelo de Reserva
"""
from config.database import get_connection

DIAS_SEMANA = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes']

class Reserva:
    def __init__(self, id=None, cliente_id=None, aparato_id=None, dia_semana=0, hora="", fecha_reserva=None):
        self.id = id
        self.cliente_id = cliente_id
        self.aparato_id = aparato_id
        self.dia_semana = dia_semana
        self.hora = hora
        self.fecha_reserva = fecha_reserva
    
    @staticmethod
    def obtener_todas():
        """Obtiene todas las reservas"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, c.nombre || ' ' || c.apellidos as cliente_nombre, a.nombre as aparato_nombre
            FROM reservas r
            JOIN clientes c ON r.cliente_id = c.id
            JOIN aparatos a ON r.aparato_id = a.id
            ORDER BY r.dia_semana, r.hora
        ''')
        rows = cursor.fetchall()
        conn.close()
        return rows
    
    @staticmethod
    def obtener_por_dia(dia_semana):
        """Obtiene las reservas de un día específico"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, c.nombre || ' ' || c.apellidos as cliente_nombre, a.nombre as aparato_nombre
            FROM reservas r
            JOIN clientes c ON r.cliente_id = c.id
            JOIN aparatos a ON r.aparato_id = a.id
            WHERE r.dia_semana = ?
            ORDER BY r.hora, a.nombre
        ''', (dia_semana,))
        rows = cursor.fetchall()
        conn.close()
        return rows
    
    @staticmethod
    def obtener_por_aparato_y_dia(aparato_id, dia_semana):
        """Obtiene las reservas de un aparato en un día específico"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, c.nombre || ' ' || c.apellidos as cliente_nombre
            FROM reservas r
            JOIN clientes c ON r.cliente_id = c.id
            WHERE r.aparato_id = ? AND r.dia_semana = ?
            ORDER BY r.hora
        ''', (aparato_id, dia_semana))
        rows = cursor.fetchall()
        conn.close()
        return rows
    
    @staticmethod
    def verificar_disponibilidad(aparato_id, dia_semana, hora, reserva_id=None):
        """Verifica si un horario está disponible"""
        conn = get_connection()
        cursor = conn.cursor()
        if reserva_id:
            cursor.execute('''
                SELECT COUNT(*) FROM reservas 
                WHERE aparato_id = ? AND dia_semana = ? AND hora = ? AND id != ?
            ''', (aparato_id, dia_semana, hora, reserva_id))
        else:
            cursor.execute('''
                SELECT COUNT(*) FROM reservas 
                WHERE aparato_id = ? AND dia_semana = ? AND hora = ?
            ''', (aparato_id, dia_semana, hora))
        count = cursor.fetchone()[0]
        conn.close()
        return count == 0
    
    def guardar(self):
        """Guarda o actualiza la reserva"""
        conn = get_connection()
        cursor = conn.cursor()
        
        if self.id:
            cursor.execute('''
                UPDATE reservas 
                SET cliente_id=?, aparato_id=?, dia_semana=?, hora=?
                WHERE id=?
            ''', (self.cliente_id, self.aparato_id, self.dia_semana, self.hora, self.id))
        else:
            cursor.execute('''
                INSERT INTO reservas (cliente_id, aparato_id, dia_semana, hora)
                VALUES (?, ?, ?, ?)
            ''', (self.cliente_id, self.aparato_id, self.dia_semana, self.hora))
            self.id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        return self.id
    
    def eliminar(self):
        """Elimina la reserva"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM reservas WHERE id = ?", (self.id,))
        conn.commit()
        conn.close()
    
    @staticmethod
    def generar_horas():
        """Genera todas las horas posibles (sesiones de 30 minutos, 24 horas)"""
        horas = []
        for h in range(24):
            horas.append(f"{h:02d}:00")
            horas.append(f"{h:02d}:30")
        return horas
