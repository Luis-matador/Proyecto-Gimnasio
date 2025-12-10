"""
Modelo de Cliente
"""
from config.database import get_connection

class Cliente:
    def __init__(self, id=None, nombre="", apellidos="", dni="", telefono="", email="", fecha_alta=None, activo=1):
        self.id = id
        self.nombre = nombre
        self.apellidos = apellidos
        self.dni = dni
        self.telefono = telefono
        self.email = email
        self.fecha_alta = fecha_alta
        self.activo = activo
    
    @staticmethod
    def obtener_todos():
        """Obtiene todos los clientes activos"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clientes WHERE activo = 1 ORDER BY apellidos, nombre")
        rows = cursor.fetchall()
        conn.close()
        return [Cliente(**dict(row)) for row in rows]
    
    @staticmethod
    def obtener_por_id(id):
        """Obtiene un cliente por su ID"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clientes WHERE id = ?", (id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Cliente(**dict(row))
        return None
    
    @staticmethod
    def buscar_por_dni(dni):
        """Busca un cliente por DNI"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clientes WHERE dni = ?", (dni,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Cliente(**dict(row))
        return None
    
    def guardar(self):
        """Guarda o actualiza el cliente"""
        conn = get_connection()
        cursor = conn.cursor()
        
        if self.id:
            cursor.execute('''
                UPDATE clientes 
                SET nombre=?, apellidos=?, dni=?, telefono=?, email=?, activo=?
                WHERE id=?
            ''', (self.nombre, self.apellidos, self.dni, self.telefono, self.email, self.activo, self.id))
        else:
            cursor.execute('''
                INSERT INTO clientes (nombre, apellidos, dni, telefono, email)
                VALUES (?, ?, ?, ?, ?)
            ''', (self.nombre, self.apellidos, self.dni, self.telefono, self.email))
            self.id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        return self.id
    
    def eliminar(self):
        """Elimina lógicamente el cliente (lo desactiva)"""
        self.activo = 0
        self.guardar()
    
    def __str__(self):
        return f"{self.apellidos}, {self.nombre} ({self.dni})"
