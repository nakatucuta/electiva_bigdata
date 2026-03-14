# ==========================================================
# ARCHIVO: insertar_autores.py
# OBJETIVO:
# Insertar varios registros en la tabla autores usando Python.
# Esto permite mostrar cómo Python también puede cargar datos
# a una base de datos, no solo leerlos.
# ==========================================================

from prueba import conectar


def insertar_autores():
    """
    Inserta varios autores en la tabla 'autores'.
    Algunos datos están limpios y otros están sucios a propósito
    para luego hacer procesos de depuración.
    """

    # Abrimos la conexión
    conn = conectar()

    # Verificamos que la conexión sí exista
    if conn:
        try:
            # Creamos el cursor que ejecutará las consultas SQL
            cursor = conn.cursor()

            # Lista de autores a insertar
            # Cada elemento es una tupla: (nombre, pais)
            autores = [
                ("Gabriel García Márquez", "Colombia"),
                ("  Mario Vargas Llosa  ", "Perú"),
                ("julio cortazar", "argentina"),
                ("JORGE LUIS BORGES", "ARGENTINA"),
                ("Pablo Neruda", "Chile"),
                (" Isabel Allende ", " chile "),
                ("Juan Rulfo", "México"),
                ("Carlos Fuentes", "MEXICO"),
                ("Octavio Paz", None),
                ("octavio paz", "NULL"),
                ("Laura Esquivel", "NaN"),
                ("Rosalía de Castro", ""),
                ("Rubén Darío", " Nicaragua "),
                ("   ", "Colombia"),
                ("Autor Sin País", None)
            ]

            # Consulta SQL parametrizada
            # %s se usa como marcador para evitar inyección SQL
            sql = "INSERT INTO autores (nombre, pais) VALUES (%s, %s)"

            # executemany permite insertar múltiples registros
            cursor.executemany(sql, autores)

            # Confirmamos los cambios en la base de datos
            conn.commit()

            print(f"✅ Se insertaron {cursor.rowcount} registros correctamente")

        except Exception as e:
            # Si algo falla, revertimos los cambios
            conn.rollback()
            print(f"❌ Error al insertar autores: {e}")

        finally:
            # Cerramos el cursor y la conexión
            cursor.close()
            conn.close()
            print("✅ Conexión cerrada")
    else:
        print("❌ No se pudo conectar a la base de datos")


# Ejecutar el archivo directamente
if __name__ == "__main__":
    insertar_autores()