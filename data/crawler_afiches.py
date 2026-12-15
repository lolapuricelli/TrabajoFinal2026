
import requests #biblioteca que permite hacer solicitudes a páginas web. Entrar a las direcciones de las imágenes y descargarlas.
from bs4 import BeautifulSoup #herramienta que usamos para interpretar la estructura de la página y buscar elementos.
import pandas as pd  #biblioteca para trabajar con datos en forma de tablas (DataFrames). Permite crear, manipular y guardar tablas de datos.

print("Iniciando web crawler de afiches para descargar imágenes de campaña...")

# 1. Dirección principal del repositorio
url_base = "https://repositorioelectoral-uba.ar/afiches/"

# 2. Abrimos la primera página para detectar la paginación
respuesta = requests.get(
    url_base,
    headers={"User-Agent": "Mozilla/5.0"}, #Los headers son datos adicionales, User-Agent identifica el tipo de cliente que realiza la solicitud. "Mozilla/5.0" es una cadena utilizada para identificarse como un navegador compatible
    timeout=20 #Establece un límite de espera de 20 segundos para la solicitud.
)
respuesta.raise_for_status() #verifica si la solicitud HTTP tuvo un código de respuesta exitoso.

soup = BeautifulSoup(respuesta.text, "html.parser") 
#respuesta.text contiene el contenido de la respuesta interpretado como texto.
#BeautifulSoup procesa ese contenido para permitirnos buscar elementos del HTML.
#"html.parser" indica que utilizamos el analizador de HTML incorporado en Python.
#soup es la variable donde guardamos el resultado del análisis.

# 3. Detectamos automáticamente la cantidad de páginas
total_paginas = 1

for enlace_pagina in soup.find_all("a", href=True):
#for inicia un bucle
#soup.find_all() busca todos los elementos que coinciden con los criterios indicados.
#"a" indica que queremos buscar etiquetas HTML llamadas a, que se utilizan para crear enlaces.
#href=True indica que queremos los enlaces que tengan el atributo href, donde normalmente se encuentra la dirección de destino.
#enlace_pagina representa cada enlace a medida que el bucle lo recorre.    
    href = enlace_pagina["href"] #extrae cada enlace del atributo href de cada etiqueta a encontrada en la página.

    if "/afiches/page/" in href: #bucle identifica cada enlace, accedo al atributo href para extraer su dirección y guardarla en una variable. La direccion comprueba que acceda a una pagina de afiches. 
        partes = href.rstrip("/").split("/") #rstripes un método de Python que elimina caracteres del final de un texto. Le indicamos que elimine las barras / que estén al final. split() divide un texto en partes cada vez que encuentra el separador que indicamos.
       #Una vez que identifico una URL de paginación, utilizo rstrip() y split(). Guardo esas partes en una lista llamada partes, porque después necesito acceder al último elemento para obtener el número de página.
        numero = int(partes[-1]) #partes[-1] accedo al último elemento de la lista partes, que corresponde al número de página. int() convierte ese texto en un número entero.

        if numero > total_paginas:
            total_paginas = numero

print("Total de páginas detectadas:", total_paginas)

#4. Lista para guardar las fichas
afiches = []

# 5. Recorremos todas las páginas detectadas
for numero_pagina in range(1, total_paginas + 1):
#numero_pagina: es la variable que representa la página que estamos procesando en cada vuelta.
#range(1, total_paginas + 1): genera los números de página desde el 1 hasta el total de páginas, inclusive.

    if numero_pagina == 1:
        url = url_base #quiere decir que si estamos en la primera página, usamos la dirección principal del repositorio. No necesitamos agregar nada más a la URL.
    else:
        url = f"{url_base}page/{numero_pagina}/" #crea una función para generar la dirección de la página actual. Es una cadena de texto que utiliza f-strings para insertar el valor de url_base y numero_pagina en la URL. Permite construir la dirección de cada página a medida que recorremos el bucle.

    print(f"\nRevisando página {numero_pagina}: {url}") #Muestra en la terminal qué página está revisando el programa y qué dirección web va a utilizar.

    # La primera página ya fue descargada para detectar la paginación
    if numero_pagina == 1:
        respuesta_pagina = respuesta #como ya hicimos la solicitu anteriormente vovlemos a utilizar los datos de esta variable.
    else:
        respuesta_pagina = requests.get(  #vuelve a solicitar informacion pero ahora de las paginas siguientes dentro del bucle. 
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=20
        )

    respuesta_pagina.raise_for_status() #Esta instrucción verifica si la solicitud HTTP tuvo un error.

    soup_pagina = BeautifulSoup( #Toma el contenido HTML de la página que consultamos y lo convierte en una estructura que Python puede recorrer y analizar.
        respuesta_pagina.text,
        "html.parser"
    )

    #Buscamos todos los elementos HTML que tengan las etiquetas h2 o h3 y los guarda en la variable titulos.
    titulos = soup_pagina.find_all(["h2", "h3"])  #h2 y h3 son titulos y subtitulos.

    for titulo in titulos:
        enlace = titulo.find("a", href=True) #busca un enlace dentro del título que estamos analizando. <a> se utiliza para crear enlaces.
                        #find devuelve el primer elemento que encuentra. 
        if enlace:
            afiches.append({ #agregamos en la lista "afiches" lo siguiente:
                "titulo": titulo.get_text(" ", strip=True), #agregamos el texto del título, eliminando espacios y reemplazando saltos de línea por espacios.
                "url": enlace["href"]
            })

# 6. Eliminamos fichas repetidas
afiches_unicos = {}

for ficha in afiches:
    url = ficha["url"] #obtiene la URL de la ficha actual. (luego lo hace en bucle para cada ficha)
    afiches_unicos[url] = ficha #guarda la ficha completa utilizando su URL como clave guardandolo en el diccionario. solo una ficha por URL

print(f"Total de fichas únicas encontradas: {len(afiches_unicos)}")
print(afiches_unicos)

# 7. Lista para guardar las imágenes
todas_las_imagenes = []

# 8. Recorremos todas las fichas
for ficha in afiches:
    titulo = ficha["titulo"] #revisa en bucle cada ficha y obtiene el título de la ficha que analiza.
    url_ficha = ficha["url"] #hace lo mismo pero con cada url de la ficha.

    print("\nRevisando campaña:", titulo)

    respuesta_ficha = requests.get( #Solicitud a URL de cada ficha para obtener su contenido. me va a servir para buscar luego las imagenes. 
        url_ficha, #por cada url de ficha que recorre el bucle hace la solicitud a esa dirección.
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )
    respuesta_ficha.raise_for_status() #verifica si la solicitud HTTP tuvo un error.
    
    soup_ficha = BeautifulSoup(  #analiza el contenido HTML de la ficha y lo convierte en una estructura que Python puede recorrer y analizar para cada ficha en este caso.
        respuesta_ficha.text,
        "html.parser"
    )

    # Buscamos la galería que contiene los afiches
    galeria = soup_ficha.find("figure", class_="wp-block-gallery")

    # Buscamos las imágenes dentro de esa galería
    imagenes = galeria.find_all("img") if galeria else []

    print("Cantidad de imágenes encontradas:", len(imagenes))
    
    # Recorremos las imágenes encontradas
    for imagen in imagenes:

        direccion = imagen.get("src")

        datos_imagen = {
            "campaña": titulo,
            "url_ficha": url_ficha,
            "url_imagen": direccion,
            "texto_alt": imagen.get("alt"),
           }

        todas_las_imagenes.append(datos_imagen)

    
# 9. Creamos las tablas
df_fichas = pd.DataFrame(afiches)
df_imagenes = pd.DataFrame(todas_las_imagenes)   

# 10. Guardamos los archivos CSV dentro de data
df_fichas.to_csv(
    "data/afiches_encontrados.csv",
    index=False,
    encoding="utf-8-sig" #Esto indica cómo guardar los caracteres especiales.
)
df_imagenes.to_csv(
    "data/imagenes_de_campaña.csv",
    index=False,
    encoding="utf-8-sig"
)
# 11. Mostramos los resultados
print("\nCrawler terminado.")
print("Total de fichas:", len(df_fichas))
print("Total de imágenes para revisar:", len(df_imagenes))

if not df_imagenes.empty:
    print("\nCantidad de imágenes por campaña:")
    print(df_imagenes.groupby("campaña")["url_imagen"].count())

print("\nArchivos guardados:")
print("- data/afiches_encontrados.csv")
print("- data/imagenes_de_campaña.csv")

