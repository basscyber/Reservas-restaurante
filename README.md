# 🍽️ EcoTech Solutions - Sistema de Gestión de Reservas de Restaurante

> **Qué hace:** Aplicación Python de consola para gestionar clientes, cuentas y reservas de restaurante con MySQL.
> **Arranque rápido:** prepara MySQL, copia `.env.example` a `.env` y aplica `schema.sql`; luego ejecuta `python -m pip install -r requirements.txt` → `python app.py`.
> **Qué demuestra:** Diseño orientado a objetos, repositorios, validación y hashing de contraseñas con bcrypt.


**Asignatura:** Programación Orientada a Objetos Segura (TI3021)  
**Unidad 2:** Implementación de Software Orientado a Objetos en Python  

---

## 📌 Descripción del Proyecto

Este proyecto corresponde a la implementación en Python del prototipo estructural para la **"Optimización del Sistema de Gestión Interna en EcoTech Solutions"**. Aborda la administración de reservas de restaurante traduciendo un modelo UML validado a código fuente orientado a objetos, integrado con una base de datos MySQL relacional y aplicando prácticas de seguridad mediante hashing de contraseñas con **Bcrypt** e ingreso enmascarado con **Maskpass**.

---

## 🚀 Características y Principios POO Aplicados

1. **Traducción Fiel del Modelo UML:**
   - Implementación de las clases de dominio: `Usuario`, `Cliente`, `Empleado`, `Restaurant`, `Zona`, `Mesa`, `Reserva` y `Disponibilidad`.
   - **Herencia:** `Cliente` y `Empleado` heredan de la clase base `Usuario`.
   - **Composición / Asociación:** `Restaurant` ➔ `Zona` ➔ `Mesa` ➔ `Disponibilidad` y `Cliente` ➔ `Reserva` ➔ `Disponibilidad`.

2. **Encapsulamiento, Validación y Reutilización:**
   - **Encapsulamiento:** Atributos internos (`_atributo`) expuestos mediante `@property` y `@setter` con validaciones de dominio (como RUT, género, cantidad de personas y estados de reserva).
   - **Validaciones centralizadas:** Reglas de formato y consistencia agrupadas en `validaciones.py`.
   - **Patrón Repository:** `BaseRepositorio` centraliza el acceso a MySQL para evitar duplicación de lógica de conexión y ejecución SQL.

3. **Conexión Segura a BD y Persistencia:**
   - Conexión a MySQL mediante **`mysql-connector-python`** con codificación `utf8mb4`.
   - Gestión de credenciales a través de variables de entorno con **`python-decouple`** y archivo `.env` (excluido de Git vía `.gitignore`).

4. **Seguridad, Encriptación e Ingreso Oculto:**
   - Encriptación de contraseñas con **`bcrypt`** (`bcrypt.gensalt()`, `bcrypt.hashpw()` y `bcrypt.checkpw()`).
   - Ingreso oculto de contraseñas en consola mediante **`maskpass`** (con respaldo automático a `getpass` si el entorno lo requiere) a través de `entrada_segura.py`.
   - Soporte para usuarios creados inicialmente sin contraseña (`NULL` en base de datos), rechazando inicios de sesión hasta que se establezca un hash válido.

---

## 📁 Estructura del Proyecto

```text
Reservas-restaurante/
├── config/
│   └── configuracion.py        # Lectura centralizada de variables de entorno (.env)
├── conexion/
│   └── conexion_bd.py          # Gestión y prueba de conexión a MySQL
├── modelos/                    # Clases de dominio
│   ├── usuario.py
│   ├── cliente.py
│   ├── empleado.py
│   ├── restaurant.py
│   ├── zona.py
│   ├── mesa.py
│   ├── reserva.py
│   └── disponibilidad.py
├── repositorios/               # Capa de persistencia (Patrón Repository)
│   ├── base_repositorio.py
│   ├── usuario_repositorio.py
│   ├── empleado_repositorio.py
│   └── ...
├── entrada_segura.py           # Solicitud oculta de contraseñas (maskpass + getpass)
├── validaciones.py             # Validaciones de negocio (RUT, género, etc.)
├── main.py                     # Script de prueba del flujo, Bcrypt y Maskpass
├── requirements.txt            # Dependencias del proyecto
├── schema.sql                  # Script DDL de la base de datos MySQL
└── .gitignore                  # Archivos excluidos del control de versiones

---

## Ejecución

1. Crea la base de datos aplicando `schema.sql` en MySQL.
2. Copia `.env.example` como `.env` y ajusta host, puerto, base de datos y credenciales locales.
3. Instala y ejecuta desde la raíz:

```bash
python -m pip install -r requirements.txt
python app.py
```

El menú inicia el flujo de reservas. `main.py` es una demostración separada del flujo de empleados y autenticación con bcrypt; no es el punto de entrada del sistema de reservas.

## Pruebas automatizadas

Con MySQL disponible, `.env` configurado y `schema.sql` aplicado, ejecuta desde la raíz:

```bash
python -m unittest test_app -v
```

La suite cubre registro (incluyendo RUT y género), autenticación, creación/lectura/edición/eliminación de reservas y caminos de error. GitHub Actions inicia MySQL 8.0, aplica el esquema y ejecuta la suite en cada push y pull request.
