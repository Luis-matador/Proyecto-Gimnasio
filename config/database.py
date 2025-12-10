"""
Configuración de la base de datos SQLite
"""
import sqlite3
import os

DATABASE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'gimnasio.db')

def get_connection():
    """Obtiene una conexión a la base de datos"""
    # Asegurar que el directorio data existe
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    """Inicializa la base de datos con las tablas necesarias"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Tabla de clientes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellidos TEXT NOT NULL,
            dni TEXT UNIQUE NOT NULL,
            telefono TEXT,
            email TEXT,
            fecha_alta DATE DEFAULT CURRENT_DATE,
            activo INTEGER DEFAULT 1
        )
    ''')
    
    # Tabla de aparatos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS aparatos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            activo INTEGER DEFAULT 1
        )
    ''')
    
    # Tabla de reservas (sesiones de 30 minutos)
    # dia_semana: 0=Lunes, 1=Martes, 2=Miércoles, 3=Jueves, 4=Viernes
    # hora: formato HH:MM (00:00 a 23:30)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reservas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            aparato_id INTEGER NOT NULL,
            dia_semana INTEGER NOT NULL CHECK(dia_semana >= 0 AND dia_semana <= 4),
            hora TEXT NOT NULL,
            fecha_reserva DATE DEFAULT CURRENT_DATE,
            FOREIGN KEY (cliente_id) REFERENCES clientes(id),
            FOREIGN KEY (aparato_id) REFERENCES aparatos(id),
            UNIQUE(aparato_id, dia_semana, hora)
        )
    ''')
    
    # Tabla de mensualidades
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS mensualidades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mes INTEGER NOT NULL CHECK(mes >= 1 AND mes <= 12),
            anio INTEGER NOT NULL,
            importe REAL NOT NULL,
            UNIQUE(mes, anio)
        )
    ''')
    
    # Tabla de recibos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS recibos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            mensualidad_id INTEGER NOT NULL,
            fecha_emision DATE DEFAULT CURRENT_DATE,
            fecha_pago DATE,
            pagado INTEGER DEFAULT 0,
            FOREIGN KEY (cliente_id) REFERENCES clientes(id),
            FOREIGN KEY (mensualidad_id) REFERENCES mensualidades(id),
            UNIQUE(cliente_id, mensualidad_id)
        )
    ''')
    
    conn.commit()
    conn.close()
