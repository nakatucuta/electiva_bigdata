# ==========================================================
# ARCHIVO: guardar_cambios_bd.py
# OBJETIVO:
# 1. Leer datos desde MySQL
# 2. Modificar el DataFrame
# 3. Guardar el resultado en una nueva tabla de MySQL
# ==========================================================

# Importamos pandas para manejar los datos
import pandas as pd

# Importamos la función de conexión
from conexion import conectar

# Importamos create_engine de SQLAlchemy
# Esto nos permite guardar un DataFrame directamente en MySQL
from sqlalchemy import create_engine


# ----------------------------------------------------------
# PASO 1: CONECTAR A LA BASE DE DATOS
# ----------------------------------------------------------
conn = conectar()

if conn:
    # ------------------------------------------------------
    # PASO 2: LEER LA TABLA ORIGINAL DESDE MYSQL
    # ------------------------------------------------------
    query = "SELECT * FROM autores"
    df = pd.read_sql(query, conn)

    print("\n===== DATOS ORIGINALES =====")
    print(df)

    # ------------------------------------------------------
    # PASO 3: MODIFICAR EL DATAFRAME
    # Aquí hacemos una limpieza básica
    # ------------------------------------------------------

    # Limpiar espacios en la columna nombre
    df["nombre"] = df["nombre"].astype(str).str.strip()

    # Convertir el nombre a formato título
    df["nombre"] = df["nombre"].str.title()

    # Limpiar espacios en la columna país
    df["pais"] = df["pais"].astype(str).str.strip()

    # Reemplazar textos nulos por nulos reales
    df["pais"] = df["pais"].replace(["None", "NULL", "NaN", "nan"], pd.NA)

    # Reemplazar valores faltantes con "Desconocido"
    df["pais"] = df["pais"].fillna("Desconocido")

    # Convertir país a formato título
    df["pais"] = df["pais"].str.title()

    print("\n===== DATOS MODIFICADOS EN EL DATAFRAME =====")
    print(df)

    engine = create_engine("mysql+pymysql://root:@127.0.0.1:3308/biblioteca_clase1215")

    df.to_sql(
        name="autores_limpios",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("\n✅ Los cambios del DataFrame se guardaron en la tabla 'autores_limpios'")

    conn.close()
    print("✅ Conexión cerrada")

else:
    print("❌ No se pudo conectar a la base de datos")