# im portamos la funcion conectar desde prueba.py
from prueba import conectar

#importamos pandas para manejar los datos en forma de tabla
import pandas as pd

# abrir conexion  de la base de datos

conn = conectar()

# verificar si la conexion es exitosa
if conn:
    # consulta sql para traer todos los datos
    query = "SELECT *  FROM autores"

    # ejecutar la consulta  y guardamos el resultado  en un dataframe
    df = pd.read_sql(query, conn)

    # mostramos los datos originales
    print("====== tabla autores =======")
    print(df)

    # cerramos la conexion
    conn.close()
    print("\n conexion cerrada")

else : 
    print("no se pudo conectar a la base de datos")
    