# Importamos la función conectar desde prueba.py
from prueba import conectar

# Importamos pandas para manejar y limpiar los datos
import pandas as pd

# Abrimos la conexión a la base de datos
conn = conectar()

# Verificamos si la conexión fue exitosa
if conn:
    # Consulta SQL para traer todos los autores
    query = "SELECT * FROM autores"

    # Ejecutamos la consulta y guardamos el resultado en un DataFrame
    df = pd.read_sql(query, conn)

    # Mostramos los datos originales antes de limpiar
    print("===== AUTORES ORIGINALES =====")
    print(df)

      # -----------------------------
    # DEPURACION BASICA
    # -----------------------------


    #qitar espacios tanto al inicio como al final
    df['nombre'] = df['nombre'].astype(str).str.strip()

    # quitar espacios pero en la columna pais
    df['pais'] = df['pais'].astype(str).str.strip()

    # reemplazamos textos nulos con nulos reales
    df['pais'] = df['pais'].replace(['None','NaN','NULL'],pd.NA)

    #COLOCAR VALOR POR DEFECTO SI EL PAIS ESTA VACIO
    df['pais'] = df['pais'].fillna('Desconocido')

    #poner el texto en un formato mas organizado
    df['nombre'] = df['nombre'].str.title()
    df['pais'] = df['pais'].str.title()

  # Mostramos los datos ya depurados
    print("\n===== AUTORES DEPURADOS =====")
    print(df)

    
 # Cerramos la conexión
    conn.close()
    print("\n✅ Conexión cerrada")
else:
    print("❌ No se pudo conectar a la base de datos.")