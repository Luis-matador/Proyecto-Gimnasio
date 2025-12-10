# DOCUMENTACIÓN TÉCNICA - GYMFORTHEMOMENT

## 1. REQUISITOS FUNCIONALES

### RF-01: Gestión de Clientes
| ID | Requisito | Descripción |
|----|-----------|-------------|
| RF-01.1 | Alta de cliente | El sistema debe permitir registrar nuevos clientes con sus datos personales (nombre, apellidos, DNI, teléfono, email) |
| RF-01.2 | Modificación de cliente | El sistema debe permitir modificar los datos de un cliente existente |
| RF-01.3 | Baja de cliente | El sistema debe permitir dar de baja a un cliente (baja lógica) |
| RF-01.4 | Consulta de clientes | El sistema debe permitir listar y buscar clientes |
| RF-01.5 | Validación DNI único | El sistema no debe permitir registrar dos clientes con el mismo DNI |

### RF-02: Gestión de Aparatos
| ID | Requisito | Descripción |
|----|-----------|-------------|
| RF-02.1 | Alta de aparato | El sistema debe permitir registrar nuevos aparatos de entrenamiento |
| RF-02.2 | Modificación de aparato | El sistema debe permitir modificar los datos de un aparato |
| RF-02.3 | Baja de aparato | El sistema debe permitir dar de baja un aparato (baja lógica) |
| RF-02.4 | Consulta de aparatos | El sistema debe mostrar el listado de aparatos disponibles |
| RF-02.5 | Aparatos únicos | Cada aparato se considera único aunque haya varios del mismo tipo |

### RF-03: Gestión de Reservas
| ID | Requisito | Descripción |
|----|-----------|-------------|
| RF-03.1 | Crear reserva | El sistema debe permitir crear reservas de aparatos para clientes |
| RF-03.2 | Sesiones de 30 minutos | Cada reserva tiene una duración fija de 30 minutos |
| RF-03.3 | Horario 24 horas | Las reservas pueden realizarse en cualquier hora del día (24h) |
| RF-03.4 | Días laborables | Las reservas solo aplican de lunes a viernes |
| RF-03.5 | Verificar disponibilidad | El sistema debe validar que el aparato esté libre en el horario solicitado |
| RF-03.6 | Cancelar reserva | El sistema debe permitir cancelar una reserva existente |
| RF-03.7 | Listado de ocupación | El sistema debe generar un listado de ocupación por día mostrando horas, aparatos y clientes |
| RF-03.8 | Consulta de reservas | El sistema debe permitir consultar todas las reservas |

### RF-04: Gestión de Pagos
| ID | Requisito | Descripción |
|----|-----------|-------------|
| RF-04.1 | Mensualidad fija | Todos los clientes pagan la misma mensualidad independientemente de la actividad |
| RF-04.2 | Generar recibos | El sistema debe permitir generar recibos mensuales para todos los clientes activos |
| RF-04.3 | Registrar pago | El sistema debe permitir marcar un recibo como pagado |
| RF-04.4 | Control de pagos | El sistema debe mostrar el estado de pago de cada recibo |
| RF-04.5 | Listado de morosos | El sistema debe generar un listado de clientes con recibos pendientes de pago |
| RF-04.6 | Histórico de pagos | El sistema debe mantener un histórico de todos los recibos emitidos |

### RF-05: Requisitos de Usuario
| ID | Requisito | Descripción |
|----|-----------|-------------|
| RF-05.1 | Usuario único | El sistema tendrá un único usuario administrador |
| RF-05.2 | Acceso completo | El administrador tiene acceso a todas las funcionalidades |

---

## 2. REQUISITOS NO FUNCIONALES

| ID | Requisito | Descripción |
|----|-----------|-------------|
| RNF-01 | Tecnología | Python 3.x, Tkinter, SQLite |
| RNF-02 | Arquitectura | Patrón MVC (Modelo-Vista-Controlador) |
| RNF-03 | Base de datos | SQLite local (fichero único) |
| RNF-04 | Interfaz | Interfaz gráfica de escritorio |
| RNF-05 | Portabilidad | Ejecutable en Windows, Linux y macOS |
| RNF-06 | Sin dependencias | No requiere instalación de paquetes externos |

---

## 3. DIAGRAMA DE CASOS DE USO

```
+------------------------------------------------------------------+
|                    SISTEMA GYMFORTHEMOMENT                        |
+------------------------------------------------------------------+
|                                                                   |
|    +------------------+                                           |
|    |   GESTIÓN DE     |                                           |
|    |   CLIENTES       |                                           |
|    +------------------+                                           |
|    | ○ Alta cliente   |                                           |
|    | ○ Baja cliente   |<---------+                                |
|    | ○ Modificar      |          |                                |
|    | ○ Consultar      |          |                                |
|    +------------------+          |                                |
|                                  |                                |
|    +------------------+          |                                |
|    |   GESTIÓN DE     |          |                                |
|    |   APARATOS       |          |        +-------------+         |
|    +------------------+          |        |             |         |
|    | ○ Alta aparato   |          +--------|  ADMINIS-   |         |
|    | ○ Baja aparato   |<------------------|  TRADOR     |         |
|    | ○ Modificar      |          +--------|             |         |
|    | ○ Consultar      |          |        +-------------+         |
|    +------------------+          |              👤                 |
|                                  |                                |
|    +------------------+          |                                |
|    |   GESTIÓN DE     |          |                                |
|    |   RESERVAS       |          |                                |
|    +------------------+          |                                |
|    | ○ Crear reserva  |<---------+                                |
|    | ○ Cancelar       |          |                                |
|    | ○ Ver ocupación  |          |                                |
|    | ○ Consultar      |          |                                |
|    +------------------+          |                                |
|                                  |                                |
|    +------------------+          |                                |
|    |   GESTIÓN DE     |          |                                |
|    |   PAGOS          |          |                                |
|    +------------------+          |                                |
|    | ○ Generar recibos|<---------+                                |
|    | ○ Registrar pago |                                           |
|    | ○ Ver morosos    |                                           |
|    | ○ Consultar      |                                           |
|    +------------------+                                           |
|                                                                   |
+------------------------------------------------------------------+
```

### Descripción de Casos de Uso

#### CU-01: Alta de Cliente
- **Actor:** Administrador
- **Precondición:** -
- **Flujo principal:**
  1. El administrador accede a Gestión de Clientes
  2. Introduce los datos del cliente
  3. El sistema valida que el DNI no exista
  4. El sistema guarda el cliente
- **Postcondición:** Cliente registrado en el sistema

#### CU-02: Crear Reserva
- **Actor:** Administrador
- **Precondición:** Existen clientes y aparatos registrados
- **Flujo principal:**
  1. El administrador accede a Gestión de Reservas
  2. Selecciona cliente, aparato, día y hora
  3. El sistema verifica disponibilidad
  4. El sistema crea la reserva
- **Postcondición:** Reserva creada

#### CU-03: Generar Recibos Mensuales
- **Actor:** Administrador
- **Precondición:** Existen clientes activos
- **Flujo principal:**
  1. El administrador accede a Gestión de Pagos
  2. Selecciona mes, año e importe
  3. El sistema genera un recibo por cada cliente activo
- **Postcondición:** Recibos generados para todos los clientes

#### CU-04: Consultar Morosos
- **Actor:** Administrador
- **Precondición:** Existen recibos emitidos
- **Flujo principal:**
  1. El administrador accede al Listado de Morosos
  2. El sistema muestra clientes con recibos pendientes
- **Postcondición:** Listado de morosos visualizado

---

## 4. DIAGRAMA ENTIDAD-RELACIÓN (E-R)

```
+------------------+          +------------------+
|     CLIENTE      |          |     APARATO      |
+------------------+          +------------------+
| PK id            |          | PK id            |
|    nombre        |          |    nombre        |
|    apellidos     |          |    descripcion   |
|    dni (UNIQUE)  |          |    activo        |
|    telefono      |          +------------------+
|    email         |                   |
|    fecha_alta    |                   |
|    activo        |                   |
+------------------+                   |
        |                              |
        |                              |
        |    +------------------+      |
        |    |     RESERVA      |      |
        +--->+------------------+<-----+
        |N   | PK id            |   N|
             | FK cliente_id    |-----+
             | FK aparato_id    |-----+
             |    dia_semana    |
             |    hora          |
             |    fecha_reserva |
             +------------------+
                  UNIQUE(aparato_id, dia_semana, hora)
        |
        |
        |    +------------------+      +------------------+
        |    |     RECIBO       |      |   MENSUALIDAD    |
        +--->+------------------+      +------------------+
         N   | PK id            |      | PK id            |
             | FK cliente_id    |---+  |    mes           |
             | FK mensualidad_id|---+->|    anio          |
             |    fecha_emision |   N  |    importe       |
             |    fecha_pago    |      +------------------+
             |    pagado        |           UNIQUE(mes, anio)
             +------------------+
                  UNIQUE(cliente_id, mensualidad_id)
```

    ---

    ## 5. DIAGRAMA DE CLASES (MERMAID)

    ```
    classDiagram
      class Cliente {
        int id
        string nombre
        string apellidos
        string dni
        string telefono
        string email
        date fecha_alta
        bool activo
        guardar()
        eliminar()
        static obtener_todos()
        static buscar_por_dni(dni)
      }

      class Aparato {
        int id
        string nombre
        string descripcion
        bool activo
        guardar()
        eliminar()
        static obtener_todos()
      }

      class Reserva {
        int id
        int cliente_id
        int aparato_id
        int dia_semana
        string hora
        fecha_reserva
        guardar()
        eliminar()
        static verificar_disponibilidad()
        static obtener_todas()
      }

      class Mensualidad {
        int id
        int mes
        int anio
        float importe
        guardar()
        static obtener_por_mes_anio()
      }

      class Recibo {
        int id
        int cliente_id
        int mensualidad_id
        date fecha_emision
        date fecha_pago
        bool pagado
        marcar_pagado()
        marcar_no_pagado()
        static generar_recibos_mensuales()
        static obtener_morosos()
      }

      Cliente --> Reserva : realiza
      Aparato --> Reserva : se reserva
      Mensualidad --> Recibo : agrupa
      Cliente --> Recibo : paga
    ```

    ---

### Relaciones:
- **CLIENTE - RESERVA:** 1:N (Un cliente puede tener muchas reservas)
- **APARATO - RESERVA:** 1:N (Un aparato puede tener muchas reservas)
- **CLIENTE - RECIBO:** 1:N (Un cliente puede tener muchos recibos)
- **MENSUALIDAD - RECIBO:** 1:N (Una mensualidad genera muchos recibos)

---

## 5. MODELO DE DATOS NORMALIZADO (3FN)

### Tabla: CLIENTES
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTOINCREMENT | Identificador único |
| nombre | TEXT | NOT NULL | Nombre del cliente |
| apellidos | TEXT | NOT NULL | Apellidos del cliente |
| dni | TEXT | UNIQUE, NOT NULL | Documento de identidad |
| telefono | TEXT | - | Teléfono de contacto |
| email | TEXT | - | Correo electrónico |
| fecha_alta | DATE | DEFAULT CURRENT_DATE | Fecha de registro |
| activo | INTEGER | DEFAULT 1 | Estado del cliente (0/1) |

### Tabla: APARATOS
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTOINCREMENT | Identificador único |
| nombre | TEXT | NOT NULL | Nombre del aparato |
| descripcion | TEXT | - | Descripción del aparato |
| activo | INTEGER | DEFAULT 1 | Estado del aparato (0/1) |

### Tabla: RESERVAS
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTOINCREMENT | Identificador único |
| cliente_id | INTEGER | FK → CLIENTES, NOT NULL | Cliente que reserva |
| aparato_id | INTEGER | FK → APARATOS, NOT NULL | Aparato reservado |
| dia_semana | INTEGER | CHECK(0-4), NOT NULL | 0=Lunes...4=Viernes |
| hora | TEXT | NOT NULL | Hora de la sesión (HH:MM) |
| fecha_reserva | DATE | DEFAULT CURRENT_DATE | Fecha de creación |
| **UNIQUE** | | (aparato_id, dia_semana, hora) | Evita dobles reservas |

### Tabla: MENSUALIDADES
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTOINCREMENT | Identificador único |
| mes | INTEGER | CHECK(1-12), NOT NULL | Mes (1-12) |
| anio | INTEGER | NOT NULL | Año |
| importe | REAL | NOT NULL | Importe de la cuota |
| **UNIQUE** | | (mes, anio) | Una mensualidad por mes/año |

### Tabla: RECIBOS
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTOINCREMENT | Identificador único |
| cliente_id | INTEGER | FK → CLIENTES, NOT NULL | Cliente del recibo |
| mensualidad_id | INTEGER | FK → MENSUALIDADES, NOT NULL | Mensualidad asociada |
| fecha_emision | DATE | DEFAULT CURRENT_DATE | Fecha de emisión |
| fecha_pago | DATE | NULL | Fecha de pago (si pagado) |
| pagado | INTEGER | DEFAULT 0 | Estado de pago (0/1) |
| **UNIQUE** | | (cliente_id, mensualidad_id) | Un recibo por cliente/mes |

---

## 6. NORMALIZACIÓN

### Primera Forma Normal (1FN) ✓
- Todos los atributos son atómicos
- No hay grupos repetitivos
- Cada tabla tiene clave primaria

### Segunda Forma Normal (2FN) ✓
- Cumple 1FN
- Todos los atributos no clave dependen completamente de la clave primaria
- No hay dependencias parciales

### Tercera Forma Normal (3FN) ✓
- Cumple 2FN
- No hay dependencias transitivas
- Los atributos no clave dependen directamente de la clave primaria

---

## 7. ARQUITECTURA DEL SISTEMA

```
+-----------------------------------------------------------+
|                     CAPA DE PRESENTACIÓN                   |
|                         (VIEWS)                            |
+-----------------------------------------------------------+
|  main_view.py | clientes_view.py | aparatos_view.py       |
|               | reservas_view.py | pagos_view.py          |
+-----------------------------------------------------------+
                            |
                            v
+-----------------------------------------------------------+
|                   CAPA DE CONTROL                          |
|                    (CONTROLLERS)                           |
+-----------------------------------------------------------+
|  clientes_controller.py | aparatos_controller.py          |
|  reservas_controller.py | pagos_controller.py             |
+-----------------------------------------------------------+
                            |
                            v
+-----------------------------------------------------------+
|                     CAPA DE DATOS                          |
|                       (MODELS)                             |
+-----------------------------------------------------------+
|  cliente.py | aparato.py | reserva.py | pago.py           |
+-----------------------------------------------------------+
                            |
                            v
+-----------------------------------------------------------+
|                    BASE DE DATOS                           |
|                      (SQLite)                              |
+-----------------------------------------------------------+
|                    gimnasio.db                             |
+-----------------------------------------------------------+
```

