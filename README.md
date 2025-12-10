# 🏋️ GymForTheMoment

Sistema de gestión integral para gimnasios desarrollado en Python con interfaz gráfica.

## 📋 Descripción

GymForTheMoment es una aplicación de escritorio que permite gestionar todas las operaciones de un gimnasio:

- **Gestión de Clientes:** Alta, baja, modificación y consulta de socios
- **Gestión de Aparatos:** Control del equipamiento disponible
- **Sistema de Reservas:** Reserva de aparatos por franjas de 30 minutos, horario 24h de lunes a viernes
- **Control de Pagos:** Generación de recibos mensuales, registro de pagos y listado de morosos

## 🛠️ Tecnologías

- **Python 3.x**
- **Tkinter** (interfaz gráfica)
- **SQLite** (base de datos)
- **Arquitectura MVC**

## 🚀 Instalación y Ejecución

### Requisitos previos
- Python 3.8 o superior instalado en el sistema

### Pasos para iniciar

1. **Clonar o descargar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd gymforthemoment
   ```

2. **Cargar datos de prueba** (opcional pero recomendado para probar la aplicación)
   ```bash
   python cargar_datos_prueba.py
   ```
   Esto creará la base de datos con clientes, aparatos, reservas y recibos de ejemplo.

3. **Ejecutar la aplicación**
   ```bash
   python main.py
   ```

### Ejecución sin datos de prueba

Si prefieres empezar con la base de datos vacía, simplemente ejecuta:
```bash
python main.py
```
La base de datos se creará automáticamente en la primera ejecución.

## 📁 Estructura del Proyecto

```
gymforthemoment/
├── main.py                 # Punto de entrada de la aplicación
├── cargar_datos_prueba.py  # Script para cargar datos de ejemplo
├── config/
│   └── styles.py           # Colores, fuentes e iconos
├── controllers/            # Controladores (lógica de negocio)
├── models/                 # Modelos (acceso a datos)
├── views/                  # Vistas (interfaz gráfica)
├── data/
│   └── gimnasio.db         # Base de datos SQLite
└── DOCUMENTACION.md        # Documentación técnica completa
```

## 📖 Documentación

Para más detalles técnicos (requisitos, diagramas, modelo de datos), consulta el archivo [DOCUMENTACION.md](DOCUMENTACION.md).
