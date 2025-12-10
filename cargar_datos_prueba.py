"""
Script para cargar datos de prueba en la base de datos
Ejecutar antes de usar la aplicación para tener datos de ejemplo
"""
import sys
import os
import random

# Añadir el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.database import init_database, get_connection
from models.cliente import Cliente
from models.aparato import Aparato
from models.reserva import Reserva
from models.pago import Recibo, Mensualidad

def limpiar_base_datos():
    """Limpia todas las tablas"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM recibos")
    cursor.execute("DELETE FROM mensualidades")
    cursor.execute("DELETE FROM reservas")
    cursor.execute("DELETE FROM aparatos")
    cursor.execute("DELETE FROM clientes")
    conn.commit()
    conn.close()
    print("Base de datos limpiada")

def crear_clientes():
    """Crea clientes de prueba"""
    clientes_data = [
        ("Carlos", "García López", "12345678A", "666111222", "carlos.garcia@email.com"),
        ("María", "Fernández Ruiz", "23456789B", "666222333", "maria.fernandez@email.com"),
        ("Juan", "Martínez Sánchez", "34567890C", "666333444", "juan.martinez@email.com"),
        ("Ana", "López García", "45678901D", "666444555", "ana.lopez@email.com"),
        ("Pedro", "Sánchez Díaz", "56789012E", "666555666", "pedro.sanchez@email.com"),
        ("Laura", "Díaz Martín", "67890123F", "666666777", "laura.diaz@email.com"),
        ("Miguel", "Ruiz Fernández", "78901234G", "666777888", "miguel.ruiz@email.com"),
        ("Carmen", "Martín González", "89012345H", "666888999", "carmen.martin@email.com"),
        ("David", "González Pérez", "90123456I", "666999000", "david.gonzalez@email.com"),
        ("Elena", "Pérez López", "01234567J", "667000111", "elena.perez@email.com"),
        ("Antonio", "Hernández García", "11234567K", "667111222", "antonio.hernandez@email.com"),
        ("Lucía", "Jiménez Martín", "21234567L", "667222333", "lucia.jimenez@email.com"),
        ("Francisco", "Moreno Ruiz", "31234567M", "667333444", "francisco.moreno@email.com"),
        ("Isabel", "Álvarez Sánchez", "41234567N", "667444555", "isabel.alvarez@email.com"),
        ("Javier", "Romero Díaz", "51234567O", "667555666", "javier.romero@email.com"),
        ("Patricia", "Torres López", "61234567P", "667666777", "patricia.torres@email.com"),
        ("Alberto", "Navarro García", "71234567Q", "667777888", "alberto.navarro@email.com"),
        ("Sara", "Domínguez Martín", "81234567R", "667888999", "sara.dominguez@email.com"),
        ("Roberto", "Gil Fernández", "91234567S", "667999000", "roberto.gil@email.com"),
        ("Cristina", "Serrano Pérez", "02234567T", "668000111", "cristina.serrano@email.com"),
    ]
    
    clientes_creados = []
    for nombre, apellidos, dni, telefono, email in clientes_data:
        cliente = Cliente(
            nombre=nombre,
            apellidos=apellidos,
            dni=dni,
            telefono=telefono,
            email=email
        )
        cliente.guardar()
        clientes_creados.append(cliente)
        print(f"Cliente creado: {nombre} {apellidos}")
    
    return clientes_creados

def crear_aparatos():
    """Crea aparatos de prueba"""
    aparatos_data = [
        ("Cinta de correr 1", "Cinta de correr profesional con pantalla LCD y programas predefinidos"),
        ("Cinta de correr 2", "Cinta de correr profesional con pantalla LCD y programas predefinidos"),
        ("Bicicleta estática 1", "Bicicleta estática con resistencia magnética y monitor cardíaco"),
        ("Bicicleta estática 2", "Bicicleta estática con resistencia magnética y monitor cardíaco"),
        ("Bicicleta estática 3", "Bicicleta estática con resistencia magnética y monitor cardíaco"),
        ("Elíptica 1", "Máquina elíptica con movimiento fluido y bajo impacto"),
        ("Elíptica 2", "Máquina elíptica con movimiento fluido y bajo impacto"),
        ("Máquina de remo 1", "Simulador de remo con resistencia de agua"),
        ("Máquina de remo 2", "Simulador de remo con resistencia de aire"),
        ("Press de banca 1", "Banco de press con barra olímpica incluida"),
        ("Press de banca 2", "Banco de press con barra olímpica incluida"),
        ("Prensa de piernas", "Prensa de 45 grados para trabajo de tren inferior"),
        ("Máquina de dorsales", "Polea alta para trabajo de espalda"),
        ("Máquina de pecho", "Pec deck para trabajo pectoral"),
        ("Multiestación 1", "Multiestación completa con poleas y barras"),
        ("Multiestación 2", "Multiestación completa con poleas y barras"),
        ("Máquina de curl", "Máquina para bíceps con asiento ajustable"),
        ("Máquina de tríceps", "Máquina de extensión de tríceps"),
        ("Leg extension", "Máquina para extensión de cuádriceps"),
        ("Leg curl", "Máquina para curl de isquiotibiales"),
        ("Máquina de abdominales", "Banco de abdominales ajustable"),
        ("Rack de sentadillas 1", "Rack olímpico con seguridades"),
        ("Rack de sentadillas 2", "Rack olímpico con seguridades"),
        ("Máquina Smith", "Máquina Smith guiada para ejercicios seguros"),
        ("Poleas ajustables", "Sistema de poleas con altura regulable"),
    ]
    
    aparatos_creados = []
    for nombre, descripcion in aparatos_data:
        aparato = Aparato(nombre=nombre, descripcion=descripcion)
        aparato.guardar()
        aparatos_creados.append(aparato)
        print(f"Aparato creado: {nombre}")
    
    return aparatos_creados

def crear_reservas(clientes, aparatos):
    """Crea reservas de prueba"""
    horas = Reserva.generar_horas()
    # Seleccionar horas típicas de gimnasio
    horas_tipicas = ["07:00", "07:30", "08:00", "08:30", "09:00", "09:30", 
                     "10:00", "10:30", "11:00", "12:00", "13:00", "13:30",
                     "17:00", "17:30", "18:00", "18:30", "19:00", "19:30", 
                     "20:00", "20:30", "21:00", "21:30", "22:00"]
    
    reservas_creadas = 0
    intentos = 0
    max_reservas = 80
    
    while reservas_creadas < max_reservas and intentos < 500:
        intentos += 1
        cliente = random.choice(clientes)
        aparato = random.choice(aparatos)
        dia_semana = random.randint(0, 4)  # Lunes a Viernes
        hora = random.choice(horas_tipicas)
        
        # Verificar disponibilidad
        if Reserva.verificar_disponibilidad(aparato.id, dia_semana, hora):
            reserva = Reserva(
                cliente_id=cliente.id,
                aparato_id=aparato.id,
                dia_semana=dia_semana,
                hora=hora
            )
            reserva.guardar()
            reservas_creadas += 1
            dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes']
            print(f"Reserva creada: {cliente.nombre} - {aparato.nombre} - {dias[dia_semana]} {hora}")
    
    return reservas_creadas

def crear_recibos_y_pagos(clientes):
    """Crea recibos de los últimos meses con algunos pagados y otros pendientes"""
    meses_data = [
        (9, 2025, 30.00),   # Septiembre 2025
        (10, 2025, 30.00),  # Octubre 2025
        (11, 2025, 30.00),  # Noviembre 2025
    ]
    
    for mes, anio, importe in meses_data:
        recibos_creados = Recibo.generar_recibos_mensuales(mes, anio, importe)
        print(f"Generados {recibos_creados} recibos para {mes}/{anio}")
    
    # Marcar algunos como pagados aleatoriamente
    conn = get_connection()
    cursor = conn.cursor()
    
    # Obtener todos los recibos
    cursor.execute("SELECT id, cliente_id, mensualidad_id FROM recibos")
    recibos = cursor.fetchall()
    
    pagados = 0
    for recibo in recibos:
        # 70% de probabilidad de estar pagado (para meses anteriores)
        # Para noviembre 2025, menos probabilidad
        cursor.execute("SELECT mes FROM mensualidades WHERE id = ?", (recibo['mensualidad_id'],))
        mes_recibo = cursor.fetchone()['mes']
        
        if mes_recibo < 11:  # Meses anteriores
            probabilidad = 0.85
        else:  # Noviembre
            probabilidad = 0.40
        
        if random.random() < probabilidad:
            cursor.execute("""
                UPDATE recibos SET pagado = 1, fecha_pago = '2025-11-15' 
                WHERE id = ?
            """, (recibo['id'],))
            pagados += 1
    
    conn.commit()
    conn.close()
    print(f"Marcados {pagados} recibos como pagados")
    
    return len(recibos)

def main():
    """Función principal que carga todos los datos de prueba"""
    print("=" * 60)
    print("CARGANDO DATOS DE PRUEBA PARA GYMFORTHEMOMENT")
    print("=" * 60)
    print()
    
    # Inicializar base de datos
    print("Inicializando base de datos...")
    init_database()
    
    # Preguntar si limpiar datos existentes
    respuesta = input("¿Desea limpiar los datos existentes? (s/n): ").lower()
    if respuesta == 's':
        limpiar_base_datos()
    
    print()
    print("-" * 40)
    print("CREANDO CLIENTES...")
    print("-" * 40)
    clientes = crear_clientes()
    print(f"\nTotal clientes creados: {len(clientes)}")
    
    print()
    print("-" * 40)
    print("CREANDO APARATOS...")
    print("-" * 40)
    aparatos = crear_aparatos()
    print(f"\nTotal aparatos creados: {len(aparatos)}")
    
    print()
    print("-" * 40)
    print("CREANDO RESERVAS...")
    print("-" * 40)
    num_reservas = crear_reservas(clientes, aparatos)
    print(f"\nTotal reservas creadas: {num_reservas}")
    
    print()
    print("-" * 40)
    print("CREANDO RECIBOS Y PAGOS...")
    print("-" * 40)
    num_recibos = crear_recibos_y_pagos(clientes)
    print(f"\nTotal recibos generados: {num_recibos}")
    
    print()
    print("=" * 60)
    print("DATOS DE PRUEBA CARGADOS CORRECTAMENTE")
    print("=" * 60)
    print()
    print("Resumen:")
    print(f"  - Clientes: {len(clientes)}")
    print(f"  - Aparatos: {len(aparatos)}")
    print(f"  - Reservas: {num_reservas}")
    print(f"  - Recibos: {num_recibos}")
    print()
    print("Ahora puede ejecutar la aplicación con: python main.py")
    print()

if __name__ == "__main__":
    main()
