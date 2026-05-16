# Proyecto: Generación masiva de datos con SQLAlchemy y Faker - Actividad 3

Este proyecto fue desarrollado como parte de la actividad académica de Bases de Datos en relación a Python y MySQL.

El objetivo principal fue crear un script en Python que permitiera conectarse a una base de datos MySQL utilizando SQLAlchemy y poblarla con 100.000 registros falsos generados automáticamente mediante la librería Faker.

## Objetivos del proyecto

- Conectarse a MySQL mediante SQLAlchemy
- Crear una tabla automáticamente
- Generar datos falsos de prueba
- Insertar 100.000 registros de manera eficiente
- Gestionar el proyecto utilizando Git y GitHub

## Tecnologías y librerias utilizadas

- Python
- SQLAlchemy
- Faker
- MySQL
- DBeaver
- Git
- GitHub
- python-dotenv

## Estructura del proyecto o actividad

### U3_Actividad3.py
Script principal encargado de:

- conectarse a la base de datos
- crear la tabla
- generar registros falsos
- insertar los datos masivamente

### test_connection.py
Permite verificar que la conexión con MySQL funciona correctamente.

### .env
Contiene las credenciales reales de conexión (no se sube al repositorio).

### .env.example
Ejemplo de configuración para otros usuarios.

### requirements.txt
Lista de dependencias utilizadas.

### .gitignore
Evita subir archivos sensibles o innecesarios.

## Estructura de la tabla

La tabla `personas_marco` contiene:

- id
- nombre
- correo
- telefono
- ciudad
- direccion
- empresa
- fecha_nacimiento

## Cómo ejecutar el proyecto

### 1. Crear entorno virtual

```bash
python -m venv .venv

### 2. Activar entrono virtual
.venv\Scripts\activate

### 3. Instalar dependencias
pip install -r requirements.txt

### 4. Configurar archivo .env
Agregar:
DATABASE_URL=mysql+pymysql://usuario:password@localhost:3306/nombre_bd

### 5. Ejecutar prueba de conexión
python test_connection.py

### 6. Ejecutar el script principal
python U3_Actividad3.py

