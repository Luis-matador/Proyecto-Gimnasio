"""
Modelo de Aparato
"""
from config.database import get_connection

class Aparato:
    def __init__(self, id=None, nombre="", descripcion="", activo=1):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.activo = activo
    
    @staticmethod
    def obtener_todos():
        """Obtiene todos los aparatos activos"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM aparatos WHERE activo = 1 ORDER BY nombre")
        rows = cursor.fetchall()
        conn.close()
        return [Aparato(**dict(row)) for row in rows]
    
    @staticmethod
    def obtener_por_id(id):
        """Obtiene un aparato por su ID"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM aparatos WHERE id = ?", (id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Aparato(**dict(row))
        return None
    
    def guardar(self):
        """Guarda o actualiza el aparato"""
        conn = get_connection()
        cursor = conn.cursor()
        
        if self.id:
            cursor.execute('''
                UPDATE aparatos 
                SET nombre=?, descripcion=?, activo=?
                WHERE id=?
            ''', (self.nombre, self.descripcion, self.activo, self.id))
        else:
            cursor.execute('''
                INSERT INTO aparatos (nombre, descripcion)
                VALUES (?, ?)
            ''', (self.nombre, self.descripcion))
            self.id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        return self.id
    
    def eliminar(self):
        """Elimina lógicamente el aparato (lo desactiva)"""
        self.activo = 0
        self.guardar()
    
    def __str__(self):
        return f"{self.nombre}"
