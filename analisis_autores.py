# ==========================================================
# ARCHIVO: analisis_autores.py
# OBJETIVO:
# 1. Conectarse a MySQL
# 2. Leer la tabla autores
# 3. Explorar la calidad de los datos
# 4. Limpiar y transformar la información
# 5. Realizar análisis básicos
# 6. Guardar los datos limpios en CSV
# ==========================================================

# Importamos la función conectar desde el archivo prueba.py
from prueba import conectar

# Importamos pandas para trabajar los datos como tabla
import pandas as pd


def extraer_datos(conn):
    """
    Esta función extrae todos los registros de la tabla autores
    y los carga en un DataFrame de pandas.
    """
    query = "SELECT * FROM autores"
    df = pd.read_sql(query, conn)
    return df


def explorar_datos(df):
    """
    Esta función muestra información general del DataFrame
    para entender la estructura y detectar problemas.
    """

    print("\n" + "=" * 60)
    print("1. EXPLORACIÓN INICIAL DE LOS DATOS")
    print("=" * 60)

    # Mostrar todo el contenido del DataFrame
    print("\n===== TABLA ORIGINAL =====")
    print(df.to_string())

    # Mostrar cantidad de filas y columnas
    print("\n===== DIMENSIONES DEL DATAFRAME =====")
    print(f"Filas: {df.shape[0]}")
    print(f"Columnas: {df.shape[1]}")

    # Mostrar nombres de las columnas
    print("\n===== NOMBRES DE COLUMNAS =====")
    print(df.columns.tolist())

    # Mostrar tipos de datos
    print("\n===== TIPOS DE DATOS =====")
    print(df.dtypes)

    # Mostrar información general
    print("\n===== INFORMACIÓN GENERAL =====")
    df.info()

    # Mostrar primeras filas
    print("\n===== PRIMERAS 5 FILAS =====")
    print(df.head().to_string())

    # Mostrar valores nulos por columna
    print("\n===== VALORES NULOS POR COLUMNA =====")
    print(df.isnull().sum())

    # Mostrar cantidad de filas duplicadas completas
    print("\n===== FILAS DUPLICADAS COMPLETAS =====")
    print(df.duplicated().sum())


def limpiar_datos(df):
    """
    Esta función realiza la limpieza básica de la información.
    Devuelve un nuevo DataFrame depurado.
    """
    print("\n" + "=" * 60)
    print("2. LIMPIEZA Y DEPURACIÓN DE DATOS")
    print("=" * 60)

    # Hacer copia del DataFrame que estamos trabajando
    df_limpio = df.copy()

    print("\n===== DATAFRAME ORIGINAL =====")
    print(df_limpio.to_string())

    # ----------------------------------------------------------
    # LIMPIEZA DE LA COLUMNA NOMBRE
    # ----------------------------------------------------------

    # Convertir a texto por seguridad
    df_limpio["nombre"] = df_limpio["nombre"].astype(str)
    print("\n===== DESPUÉS DE CONVERTIR 'nombre' A TEXTO =====")
    print(df_limpio[["nombre"]].to_string())

    # Eliminamos espacios al inicio y al final
    df_limpio["nombre"] = df_limpio["nombre"].str.strip()
    print("\n===== DESPUÉS DE QUITAR ESPACIOS EN 'nombre' =====")
    print(df_limpio[["nombre"]].to_string())

    # Convertimos a formato título
    # Ejemplo: "gabriel garcia marquez" -> "Gabriel Garcia Marquez"
    df_limpio["nombre"] = df_limpio["nombre"].str.title()
    print("\n===== DESPUÉS DE PONER 'nombre' EN FORMATO TÍTULO =====")
    print(df_limpio[["nombre"]].to_string())

    # Reemplazamos nombres vacíos por nulo real
    df_limpio["nombre"] = df_limpio["nombre"].replace("", pd.NA)
    print("\n===== DESPUÉS DE REEMPLAZAR VACÍOS EN 'nombre' =====")
    print(df_limpio[["nombre"]].to_string())

    # También reemplazamos nombres que solo tienen espacios
    df_limpio["nombre"] = df_limpio["nombre"].replace(r"^\s*$", pd.NA, regex=True)
    print("\n===== DESPUÉS DE REEMPLAZAR ESPACIOS VACÍOS EN 'nombre' =====")
    print(df_limpio[["nombre"]].to_string())

    # ----------------------------------------------------------
    # LIMPIEZA DE LA COLUMNA PAIS
    # ----------------------------------------------------------

    # Convertimos a texto para poder usar funciones de cadenas
    df_limpio["pais"] = df_limpio["pais"].astype(str)
    print("\n===== DESPUÉS DE CONVERTIR 'pais' A TEXTO =====")
    print(df_limpio[["pais"]].to_string())

    # Quitamos espacios innecesarios
    df_limpio["pais"] = df_limpio["pais"].str.strip()
    print("\n===== DESPUÉS DE QUITAR ESPACIOS EN 'pais' =====")
    print(df_limpio[["pais"]].to_string())

    # Reemplazamos textos que representan valores nulos
    df_limpio["pais"] = df_limpio["pais"].replace(
        ["None", "NaN", "NULL", "null", "nan", ""],
        pd.NA
    )
    print("\n===== DESPUÉS DE REEMPLAZAR NULOS DE TEXTO EN 'pais' =====")
    print(df_limpio[["pais"]].to_string())

    # También reemplazamos cadenas con solo espacios
    df_limpio["pais"] = df_limpio["pais"].replace(r"^\s*$", pd.NA, regex=True)
    print("\n===== DESPUÉS DE REEMPLAZAR ESPACIOS VACÍOS EN 'pais' =====")
    print(df_limpio[["pais"]].to_string())

    # Asignamos un valor por defecto cuando el país está vacío
    df_limpio["pais"] = df_limpio["pais"].fillna("Desconocido")
    print("\n===== DESPUÉS DE LLENAR NULOS EN 'pais' CON 'Desconocido' =====")
    print(df_limpio[["pais"]].to_string())

    # Ponemos formato de título
    df_limpio["pais"] = df_limpio["pais"].str.title()
    print("\n===== DESPUÉS DE PONER 'pais' EN FORMATO TÍTULO =====")
    print(df_limpio[["pais"]].to_string())

    # ----------------------------------------------------------
    # ELIMINAR FILAS INVÁLIDAS
    # ----------------------------------------------------------

    # Eliminamos registros donde el nombre sea nulo
    df_limpio = df_limpio[df_limpio["nombre"].notna()]
    print("\n===== DESPUÉS DE ELIMINAR FILAS CON 'nombre' NULO =====")
    print(df_limpio.to_string())

    # Eliminamos registros donde la longitud del nombre sea muy corta
    # Esto ayuda a quitar registros incorrectos como letras sueltas
    df_limpio = df_limpio[df_limpio["nombre"].str.len() > 2]
    print("\n===== DESPUÉS DE ELIMINAR NOMBRES MUY CORTOS =====")
    print(df_limpio.to_string())

    # ----------------------------------------------------------
    # ELIMINAR DUPLICADOS
    # ----------------------------------------------------------

    # Quitamos duplicados tomando como base nombre y país
    # Si un autor aparece repetido con el mismo país, dejamos solo uno
    df_limpio = df_limpio.drop_duplicates(subset=["nombre", "pais"])
    print("\n===== DESPUÉS DE ELIMINAR DUPLICADOS POR 'nombre' Y 'pais' =====")
    print(df_limpio.to_string())

    print("\n===== RESULTADO FINAL DE LA LIMPIEZA =====")
    print(df_limpio.to_string())

    return df_limpio


def analizar_datos(df_limpio):
    """
    Esta función realiza análisis descriptivos sencillos.
    """
    print("\n" + "=" * 60)
    print("3. ANÁLISIS BÁSICO DE DATOS")
    print("=" * 60)

    print("\n===== CANTIDAD DE AUTORES POR PAÍS =====")
    print(df_limpio["pais"].value_counts())

    print("\n===== CANTIDAD TOTAL DE REGISTROS LIMPIOS =====")
    print(len(df_limpio))


def guardar_resultados(df_limpio):
    """
    Esta función guarda los datos limpios en archivos CSV.
    """
    print("\n" + "=" * 60)
    print("4. GUARDAR RESULTADOS")
    print("=" * 60)

    # Guardar DataFrame limpio
    df_limpio.to_csv("autores_limpios.csv", index=False, encoding="utf-8")
    print("✅ Se guardó el archivo autores_limpios.csv")

    # Guardar resumen por país
    resumen_pais = df_limpio.groupby("pais").size().reset_index(name="cantidad_autores")
    resumen_pais.to_csv("resumen_autores_por_pais.csv", index=False, encoding="utf-8")
    print("✅ Se guardó el archivo resumen_autores_por_pais.csv")


def main():
    """
    Función principal que controla todo el flujo del programa:
    conexión, extracción, exploración, limpieza, análisis y guardado.
    """

    print("=" * 60)
    print("INICIO DEL PROCESO ETL DE AUTORES")
    print("=" * 60)

    # Abrimos la conexión
    conn = conectar()

    # Verificamos si la conexión fue exitosa
    if conn:
        try:
            # 1. Extraer datos
            df = extraer_datos(conn)

            # 2. Explorar datos
            explorar_datos(df)

            # 3. Limpiar datos
            df_limpio = limpiar_datos(df)

            # 4. Analizar datos
            analizar_datos(df_limpio)

            # 5. Guardar resultados
            guardar_resultados(df_limpio)

        except Exception as e:
            print(f"❌ Ocurrió un error durante el proceso: {e}")

        finally:
            # Cerrar la conexión siempre, aunque ocurra error
            conn.close()
            print("\n✅ Conexión cerrada correctamente")

    else:
        print("❌ No se pudo establecer la conexión con la base de datos")


# Punto de entrada del programa
if __name__ == "__main__":
    main()