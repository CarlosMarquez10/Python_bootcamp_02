# Se importa la librería pandas para la manipulación de datos.
import pandas as pd
# Se importa el módulo pprint para imprimir el diccionario de forma más legible.
import pprint
# Se importa el módulo os para interactuar con el sistema operativo,
# en este caso, para construir rutas de ficheros de forma robusta.
import os

def procesar_cotizaciones(ruta_fichero):
    """
    Lee un fichero CSV de cotizaciones y lo transforma en un diccionario.

    Args:
        ruta_fichero (str): La ruta al archivo CSV.

    Returns:
        dict: Un diccionario con el formato
              {empresa: [mínimo, máximo, volumen, capitalización], ...}.
              Devuelve un diccionario vacío si hay un error al leer el fichero.
    """
    try:
        # Se lee el fichero CSV con pandas.
        # sep=';': Indica que las columnas están separadas por punto y coma.
        # decimal=',': Indica que el separador de decimales es una coma.
        # thousands='.' : Indica que el separador de miles es un punto.
        # index_col=0: Establece la primera columna ('Nombre') como el índice del DataFrame.
        df = pd.read_csv(
            ruta_fichero,
            sep=';',
            decimal=',',
            thousands='.',
            index_col=0
        )

        # Se seleccionan las columnas requeridas en el orden solicitado.
        df_seleccion = df[['Final','Minimo', 'Maximo', 'Volumen', 'Efectivo']]

        # Se convierte el DataFrame a un diccionario de diccionarios
        # {'ACCIONA': {'Mínimo': 94.4, 'Máximo': 96.75, ...}, ...}
        dict_de_dicts = df_seleccion.to_dict('index')

        # Se convierte el diccionario de diccionarios a un diccionario de listas
        # usando una "dictionary comprehension" para obtener el formato final.
        dict_final = {
            empresa: list(datos.values())
            for empresa, datos in dict_de_dicts.items()
        }

        return dict_final

    except FileNotFoundError:
        print(f"Error: El fichero '{ruta_fichero}' no ha sido encontrado.")
        return {}
    except Exception as e:
        print(f"Ha ocurrido un error inesperado: {e}")
        return {}

# --- Ejecución del programa ---
# Se construye una ruta robusta al fichero CSV.
# __file__ es una variable especial de Python que contiene la ruta al script actual.
# os.path.dirname(__file__) obtiene el directorio donde se encuentra el script.
# os.path.join() une el directorio y el nombre del fichero de forma segura
# para que funcione en cualquier sistema operativo (Windows, Mac, Linux).
# Esto asegura que siempre encontrará el CSV si está en la misma carpeta que el script.
try:
    script_dir = os.path.dirname(__file__)
    fichero_csv = os.path.join(script_dir, 'cotizacion.csv')
except NameError:
    # __file__ no está definido en algunos entornos interactivos (como notebooks).
    # En ese caso, se asume que el fichero está en el directorio actual.
    fichero_csv = 'cotizacion.csv'

# Se llama a la función para obtener el diccionario.
datos_empresas = procesar_cotizaciones(fichero_csv)

# Se comprueba si se obtuvieron datos antes de imprimirlos.
if datos_empresas:
    print("--- Diccionario de cotizaciones generado ---")
    # Se usa pprint para una visualización más clara del diccionario.
    pprint.pprint(datos_empresas)

    # se crea el grafico de pastel y de barras para cada empresa.

    import matplotlib.pyplot as plt
    import numpy as np
    for empresa, valores in datos_empresas.items():
        etiquetas = ['Final', 'Mínimo', 'Máximo', 'Volumen', 'Efectivo']

        # Gráfico de pastel
        plt.figure(figsize=(10, 5))

        plt.subplot(1, 2, 1)
        plt.pie(valores, labels=etiquetas, autopct='%1.1f%%', startangle=140)
        plt.title(f'Gráfico de Pastel - {empresa}')

        # Gráfico de barras
        plt.subplot(1, 2, 2)
        plt.bar(etiquetas, valores, color='blue')
        plt.title(f'Gráfico de Barras - {empresa}')
        plt.xlabel('Categorías')
        plt.ylabel('Valores')

        plt.subplot(1, 2, 2)
        N = len(etiquetas)
        valores += valores[:1]
        angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
        angles += angles[:1]
        fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
        ax.fill(angles, valores, color='teal', alpha=0.25)
        ax.plot(angles, valores, color='teal', linewidth=2)
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(etiquetas)
        plt.title(f'Gráfico de Barras - {empresa}')
        plt.xlabel('Categorías')
        plt.ylabel('Valores')



        plt.tight_layout()
        plt.show()