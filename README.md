# TrabajoFinal2026

Trabajo final de Metodología de Análisis en Opinión Pública.

# Análisis de afiches electorales mediante Python

## Descripción del proyecto

Este proyecto analiza afiches de campañas electorales a partir de sus características visuales y textuales, con el objetivo de explorar su relación con la orientación ideológica asignada por un agente de inteligencia artificial.

Mediante herramientas de procesamiento de datos, análisis de imágenes y modelos estadísticos, se busca identificar qué atributos de los afiches se asocian con las clasificaciones ideológicas producidas por el agente.

El trabajo se desarrolla en el marco de la materia Metodología de Análisis en Opinión Pública, cátedra Olego, de la Facultad de Ciencias Sociales de la Universidad de Buenos Aires (UBA).

## Objetivos

- Construir una base de datos de afiches electorales a partir de un repositorio público.
- Identificar y sistematizar atributos visuales y textuales de las piezas gráficas.
- Utilizar un agente de inteligencia artificial para clasificar los afiches según su orientación ideológica.
- Explorar la relación entre los atributos seleccionados y las clasificaciones mediante modelos de regresión logística.
- Evaluar el desempeño predictivo del modelo mediante validación cruzada.

## Fuente de datos

Las imágenes se recopilaron a partir del [Repositorio Electoral de la Universidad de Buenos Aires](https://repositorioelectoral-uba.ar/afiches/), mediante técnicas de extracción automatizada de información web (*web scraping*).

La recopilación inicial permitió reunir 141 imágenes de campaña. Para el análisis estadístico se trabajó con una base de 135 observaciones.

## Metodología

### 1. Recopilación de imágenes

Se desarrolló un proceso automatizado de web scraping con Python, utilizando las bibliotecas Requests y BeautifulSoup para recorrer las páginas del repositorio e identificar y recopilar imágenes de afiches electorales.

### 2. Identificación y extracción de atributos

En una primera etapa, se utilizó Gemini para explorar los afiches e identificar características visuales y textuales potencialmente relevantes para estudiar su orientación ideológica. A partir de este análisis exploratorio, se definieron criterios para describir sistemáticamente las piezas gráficas.

Posteriormente, se construyeron variables para representar diferentes dimensiones de los afiches, entre ellas el sujeto visual central, los ejes temáticos del mensaje, los tipos de mensajes políticos, la presencia de símbolos e iconografía y otros atributos discursivos.

También se utilizaron herramientas de procesamiento de imágenes para extraer características visuales. En particular, se empleó YOLO para detectar rostros y obtener variables relacionadas con su cantidad y la prominencia del rostro principal.

### 3. Clasificación de la orientación ideológica

Se utilizó Gemini para asignar una orientación ideológica a los afiches. Las clasificaciones obtenidas se sistematizaron y codificaron en una variable binaria, utilizada como variable dependiente en el análisis estadístico.

Es importante señalar que esta variable representa la clasificación producida por el agente y no una medición independiente de la orientación ideológica real de cada afiche.

### 4. Preparación de los datos y modelado estadístico

Se integraron las variables visuales y discursivas con las clasificaciones ideológicas en una base de datos. Las variables categóricas se codificaron mediante variables indicadoras (dummies) para incorporarlas al modelo.

Se estimaron dos modelos de regresión logística. El primero fue un modelo convencional, utilizado para explorar las asociaciones entre los atributos y la clasificación ideológica. Debido a sus dificultades de convergencia y a la presencia de indicios de cuasi-separación, sus coeficientes y valores p no se interpretaron como evidencia estadística definitiva.

Posteriormente, se utilizó una regresión logística penalizada L2, que permitió obtener estimaciones más estables y reducir la magnitud de los coeficientes extremos.

### 5. Evaluación del modelo

El desempeño predictivo de la regresión logística penalizada se evaluó mediante validación cruzada con cinco particiones. Se utilizó la exactitud como métrica, que mide la proporción de clasificaciones que coinciden con la orientación asignada por Gemini en los grupos de evaluación.

El modelo obtuvo una exactitud promedio del **79,26 %**, con resultados de entre el 77,78 % y el 81,48 % en las cinco particiones.

## Resultados principales

En la regresión logística convencional se observaron dificultades de convergencia e indicios de cuasi-separación, por lo que sus coeficientes y valores p presentaron limitaciones para su interpretación.

En la regresión logística penalizada, el eje de cambio político presentó el coeficiente positivo de mayor magnitud. En cambio, los ejes de justicia social y de derechos e igualdad, la iconografía social y el sujeto colectivo presentaron algunos de los coeficientes negativos de mayor magnitud absoluta.

Estos resultados permiten explorar asociaciones entre determinados atributos visuales y discursivos y la clasificación ideológica del agente. Sin embargo, los coeficientes no representan relaciones causales ni permiten afirmar que una característica determine por sí sola la orientación ideológica de un afiche.

La validación cruzada obtuvo una exactitud promedio del 79,26 %. Este resultado indica que el modelo logró reproducir una proporción importante de las clasificaciones del agente en los grupos de evaluación.

## Tecnologías utilizadas

- **Python:** procesamiento y análisis de datos.
- **Jupyter Notebook:** desarrollo y documentación del análisis.
- **Pandas y NumPy:** manipulación de datos.
- **Requests y BeautifulSoup:** extracción automatizada de información web.
- **Gemini:** identificación y clasificación de atributos visuales y discursivos.
- **YOLO:** detección de rostros en imágenes.
- **Scikit-learn:** regresión logística penalizada y validación cruzada.
- **Statsmodels:** estimación de la regresión logística convencional.
- **Git y GitHub:** control de versiones y almacenamiento del proyecto.

## Estructura del proyecto

```text
TrabajoFinal2026/
├── data/
│   ├── dataset_imagenes/
│   ├── afiches_encontrados.csv
│   ├── clasificacion_ideologia_gemini.csv
│   ├── datos_regresion.csv
│   ├── imagenes_de_campaña_resultados.csv
│   ├── imagenes_de_campaña.csv
│   └── resultados_gemini.csv
├── trabajo ok/
│   ├── Atributos_agente.ipynb
│   |── Descarga_dataset.ipynb
|   |__ Regresion_logistica.ipynb
|   |__ Scraping_web.ipynb
├── README.md
└── yolov8n-face-lindevs.pt
```

### Descripción de los archivos

- data/dataset_imagenes/: contiene las imágenes de los afiches electorales recopilados.
- afiches_encontrados.csv: contiene los afiches electorales identificados.
- clasificación:ideologia_gemini: contiene la orientacion asignada por el agente.
- datos_regresion.csv: contiene los datos preparados para la regresion.
- imagenes_campaña: contiene todas las imagenes apra su posterior descarga.
- imagenes_camapaña_resultados: contiene los resultados de descarga del csv anterior.
- resultados_gemini: contiene los atibutos extraidos por el agente para cada imagen.
- Atributos_agente.ipynb: notebook dedicado a la extracción y sistematización de atributos de los afiches.
- descargas.py: contiene el código destinado a descargar las imágenes.
- Regresion_logistica.ipynb: notebook dedicado a la preparación de los datos, el modelado estadístico y la evaluación predictiva.
- Scaping_web: contiene el código destinado a recorrer las páginas del repositorio e identificar afiches.
- yolov8n-face-lindevs.pt: modelo utilizado para la detección de rostros.

## Reproducibilidad

Para reproducir el análisis se necesita Python y las bibliotecas utilizadas en los notebooks. Se recomienda ejecutar las celdas en el orden en que aparecen.

La ejecución de las etapas que utilizan la API de Gemini puede requerir una clave de API propia, configurada mediante una variable de entorno. Las claves y credenciales no deben publicarse en el repositorio.

Los resultados también pueden depender de las versiones de las bibliotecas, de los modelos utilizados y de las respuestas generadas por el agente de inteligencia artificial.

## Limitaciones y futuras líneas de trabajo

Los resultados deben interpretarse considerando el tamaño de la muestra, la selección y construcción de las variables, las limitaciones predictivas de los modelos y el origen de la clasificación ideológica utilizada como variable dependiente.

Una posible extensión consiste en ampliar la cantidad de afiches y contrastar las clasificaciones de Gemini con una codificación independiente basada en criterios teóricos explícitos. Esto permitiría evaluar con mayor solidez la relación entre los recursos visuales y discursivos y la orientación ideológica de las piezas electorales.

### Autora
Lola Puricelli.