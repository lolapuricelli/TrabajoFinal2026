
import requests
import pandas as pd
from pathlib import Path

# 1. Identificamos la carpeta donde está este programa
carpeta_data = Path(__file__).parent
#file representa la ubicación del archivo Python que se está ejecutando y Path(__file__) convierte esa ubicación en una ruta con la que Python puede trabajar.
#parent obtiene la carpeta que contiene ese archivo.

# 2. Indicamos dónde están el CSV y las imágenes
archivo_csv = carpeta_data / "imagenes_de_campaña.csv" #este es el csv que contiene las direcciones de las imágenes que queremos descargar.
carpeta_imagenes = carpeta_data / "dataset_imagenes" #este es el nombre de la carpeta donde vamos a guardar las imágenes descargadas.

# 3. Creamos la carpeta de imágenes si no existe
carpeta_imagenes.mkdir(exist_ok=True) #.mkdir() significa crear un directorio (carpeta)

# 4. Leemos el CSV con las direcciones de las imágenes
df = pd.read_csv(archivo_csv)

# 5. Preparamos una sesión para descargar las imágenes
#sesión es una forma de reutilizar una misma configuración para realizar varias solicitudes a una página web.
#En lugar de configurar cada solicitud por separado, creamos una sesión que vamos a utilizar durante todo el proceso.
sesion = requests.Session()
sesion.headers.update({
    "User-Agent": "Mozilla/5.0"
})

# 6. Creamos columnas para registrar el resultado
df["archivo_local"] = ""
df["estado_descarga"] = ""

# 7. Recorremos todas las filas del CSV
for indice, fila in df.iterrows():

    url = fila["url_imagen"]

    # Creamos un nombre único para cada imagen
    nombre_base = f"imagen_{indice + 1:03d}" #creamos un nombre para cada imagen, imagen_001.

    try:
        respuesta = sesion.get(
            url,
            timeout=30
        )
        respuesta.raise_for_status()

        # Comprobamos que la respuesta sea una imagen
        tipo = respuesta.headers.get(
            "Content-Type", "" #marca el tipo de contenido que devuelve la URL. Si no devuelve nada, se asigna una cadena vacía.
        ).lower()

        if not tipo.startswith("image/"): #si no es una imagen, registramos un error y continuamos con la siguiente fila.
            df.at[indice, "estado_descarga"] = (
                "Error: la dirección no devolvió una imagen"
            )
            print(f"Error: {url}")
            continue

        # Detectamos el formato de la imagen
        extension = tipo.split(";")[0].split("/")[-1] #split (;) divide un texto cuando encuentra un punto y coma. [0] selecciona la primera parte
                                                      #split("/") divide el texto donde encuentra una barra. y busca el ultimo elemento.

        if extension in ["jpg", "png", "webp", "gif", "bmp", "tiff"]:
            pass     
        elif extension == "jpeg":
            extension = "jpg"
        else:
            extension = "img"

        #cremaos el nombre del archivo y la ruta completa donde se guardará la imagen
        nombre_archivo = f"{nombre_base}.{extension}" #imagen_001.jpg
        ruta_archivo = carpeta_imagenes / nombre_archivo

        # Guardamos los bytes de la imagen
        with open(ruta_archivo, "wb") as archivo: #open() abre un archivo para trabajar con él
            archivo.write(respuesta.content) #respuesta.content contiene los datos binarios de la imagen descargada. y archivo.write escribe esos datos en el archivo que acabamos de abrir.

        # Registramos la ruta y el resultado
        df.at[indice, "archivo_local"] = str( #str convierte la ruta en texto para poder guardarla en la tabla.
            Path("dataset_imagenes") / nombre_archivo
        )
        df.at[indice, "estado_descarga"] = "Descargada"

        print(
            f"[{indice + 1}/{len(df)}] "
            f"Descargada: {nombre_archivo}"
        )

    except Exception as error:  #agegamos este bloque para capturar cualquier error que ocurra durante la descarga de la imagen. Si ocurre un error, se registra en el CSV y se muestra un mensaje en la consola.
        df.at[indice, "estado_descarga"] = (
            f"Error: {error}"
        )
        print(
            f"[{indice + 1}/{len(df)}] "
            f"No se pudo descargar: {url}"
        )

#8. Guardamos un nuevo CSV con los resultados
archivo_salida = carpeta_data / "imagenes_de_campaña_resultados.csv" #podria haber dejado el csv origina y agregarle los nuevos datos.

df.to_csv( #instrucción de pandas que permite exportar una tabla a un archivo CSV.
    archivo_salida,
    index=False,
    encoding="utf-8-sig"
)

# 9. Mostramos el resumen
exitosas = (df["estado_descarga"] == "Descargada").sum() #revisa cada fila y comprueba si su estado coincide con ese texto y las suma.
fallidas = len(df) - exitosas #cuenta cuantas filas hay en total y le resta las exitosas para obtener las fallidas.

print("\nDescarga terminada.")
print("Total de registros:", len(df))
print("Imágenes descargadas:", exitosas)
print("Descargas fallidas:", fallidas)
print("Carpeta de imágenes:", carpeta_imagenes)
print("CSV actualizado:", archivo_salida)
