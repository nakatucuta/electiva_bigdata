# ==========================================================
# ARCHIVO: conexion.py
# OBJETIVO:
# Crear la conexión a MySQL usando mysql.connector
# ==========================================================

import mysql.connector
from mysql.connector import Error


def conectar():
    """
    Esta función crea una conexión a MySQL.
    Si todo sale bien, devuelve el objeto conexión.
    Si falla, devuelve None.
    """
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            port=3308,
            user="root",
            password="",
            database="biblioteca_clase1215"
        )
        print("✅ Conexión exitosa")
        return conn

    except Error as e:
        print(f"❌ Error al conectar: {e}")
        return None