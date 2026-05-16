import os
from faker import Faker
from dotenv import load_dotenv
from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    Integer,
    String,
    Date
)

# cargamos las variables de entorno
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    print("Error: DATABASE_URL no encontrada")
    exit()

# faker con nacionalidad colombiana
fake = Faker("es_CO")

metadata = MetaData()

personas = Table(
    "personas_marco",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("nombre", String(100)),
    Column("correo", String(100)),
    Column("telefono", String(50)),
    Column("ciudad", String(100)),
    Column("direccion", String(200)),
    Column("empresa", String(100)),
    Column("fecha_nacimiento", Date)
)

# Creando conexión con MySQL
def get_engine():
    return create_engine(DATABASE_URL)


# creando la tabla personas_marco en la base de datos
def create_table(engine):
    metadata.create_all(engine)
    print("Tabla creada correctamente")


# el pepe -- no jaja, generamos datos falsos con faker
def generate_fake_data(cantidad=100000):
    datos = []

    for _ in range(cantidad):
        datos.append({
            "nombre": fake.name(),
            "correo": fake.email(),
            "telefono": fake.phone_number(),
            "ciudad": fake.city(),
            "direccion": fake.address(),
            "empresa": fake.company(),
            "fecha_nacimiento": fake.date_of_birth()
        })

    print("Datos generados correctamente")
    return datos


# Insertamos los datos generados en la tabla personas_marco
def insert_data(engine, datos):
    with engine.connect() as connection:
        connection.execute(personas.insert(), datos)
        connection.commit()

    print("Inserción de datos completada: 100000 registros fueron agregados correctamente")


# La función principal ! 
def main():
    engine = get_engine()
    create_table(engine)

    datos = generate_fake_data()

    insert_data(engine, datos)


if __name__ == "__main__":
    main()