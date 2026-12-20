# TrabajoFinal2026
Trabajo final de Metodología de Análisis en Opinión Pública

# Análisis de afiches electorales mediante Python

## Descripción del proyecto

Este proyecto analiza afiches de campañas electorales a partir de sus características visuales y textuales, con el objetivo de explorar su relación con la orientación ideológica asignada por un agente de inteligencia artificial.

A través de herramientas de procesamiento de datos, análisis de imágenes y modelos estadísticos, se busca identificar qué atributos de los afiches pueden asociarse con las clasificaciones ideológicas producidas por el agente.

El trabajo se desarrolla en el marco del proyecto final de la materia "Metodología de análisis en Opinión Pública", catedra Olego de la Facultad de Ciencias Sociales, UBA.

## Objetivos

- Construir una base de datos de afiches electorales a partir de un repositorio público.
- Identificar y sistematizar atributos visuales y textuales de las piezas gráficas.
- Utilizar un agente de inteligencia artificial para clasificar los afiches según su orientación ideológica.
- Explorar la relación entre los atributos seleccionados y las clasificaciones mediante una regresión logística.
- Evaluar el desempeño predictivo del modelo utilizando validación cruzada.

## Fuente de datos

Las imágenes se recopilaron a partir del [Repositorio Electoral de la Universidad de Buenos Aires](https://repositorioelectoral-uba.ar/afiches/), mediante técnicas de extracción de información web (scraping).

La recopilación inicial permitió reunir 142 imágenes de campaña. Para el análisis estadístico se trabajó con una base de 135 observaciones.

## Metodología

### 1. Recopilación de imágenes

Se desarrolló un proceso automatizado de web scraping con Python, utilizando las bibliotecas Requests y BeautifulSoup para recorrer las páginas del Repositorio Electoral de la Universidad de Buenos Aires e identificar y recopilar imágenes de afiches electorales.

### 2. Identificación y extracción de atributos

En una primera etapa, se utilizó un agente de inteligencia artificial para explorar los afiches e identificar características visuales y textuales que pudieran resultar relevantes para estudiar su orientación ideológica. A partir de este análisis exploratorio, se definió un conjunto de variables para describir sistemáticamente las piezas gráficas.

Posteriormente, se extrajeron y sistematizaron los atributos mediante distintas herramientnas. Se consideraron características textuales, como la cantidad de palabras y el vocabulario político; humanas, como la cantidad de rostros y la prominencia del rostro principal; cromáticas, mediante los valores medios de los canales RGB calculados con Python; y gráficas, como la presencia de símbolos patrios y el tipo de fondo.

### 3. Clasificación de la orientación ideológica

Se utilizó el agente de inteligencia artificial para clasificar los afiches según su orientación ideológica. Las categorías asignadas se sistematizaron y codificaron en una variable binaria, que posteriormente se utilizó como variable dependiente en el análisis estadístico.

### 4. Preparación de los datos y regresión logística

Se integraron los atributos visuales y textuales con las clasificaciones ideológicas en una base de datos. A partir de ella, se estimó una regresión logística para analizar los coeficientes y su significación estadística. También se utilizó un modelo penalozado para obtener estimaciones más estables frente a posibles dificultades de convergencia.

### 5. Evaluación del modelo

El desempeño predictivo se evaluó mediante validación cruzada, utilizando la exactitud como métrica. El modelo obtuvo una exactitud promedio del 69 %, con resultados que oscilaron entre el 63 % y el 74 % según la partición.

## Resultados principales

En el modelo de regresión logística, la variable *apelación a la justicia social* fue la única que presentó un valor p inferior a 0,05. Su coeficiente negativo indica una asociación con una menor probabilidad de clasificación en la categoría 1, manteniendo constantes las demás variables.

En el modelo penalizado, la apelación a la justicia social y los canales azul y rojo del componente cromático presentaron algunos de los coeficientes de mayor magnitud absoluta.

La validación cruzada arrojó una exactitud promedio del 69 %. Estos resultados permiten explorar asociaciones entre los atributos de los afiches y las clasificaciones del agente, aunque el desempeño predictivo presenta limitaciones.

**Alcance de los resultados:** la variable dependiente proviene de las clasificaciones del propio agente de inteligencia artificial. Por lo tanto, los modelos permiten estudiar qué características se relacionan con esas clasificaciones, pero no validan por sí mismos la orientación ideológica real de los afiches ni establecen relaciones causales.

## Tecnologías utilizadas

- Python
- Jupyter Notebook
- Pandas y NumPy para manipulación y análisis de datos
- Requests y BeautifulSoup para extracción de información web
- YOLO para detección de rostros
- Inteligencia artificial generativa para el análisis y la clasificación de atributos (Gemini).
- Scikit-learn para modelado y validación cruzada
- Statsmodels para estimación e interpretación de la regresión logística
- Git y GitHub para el control de versiones

## Estructura del proyecto

## Estructura del proyecto

```text
TrabajoFinal2026/
├── data/
│   ├── dataset_imagenes/
│   ├── afiches_encontrados.csv
│   ├── clasificacion_ideologia_gemini.csv
│   ├── crawler_afiches.py
│   ├── descargas.py
│   ├── imagenes_de_campaña_resultados.csv
│   ├── imagenes_de_campaña.csv
│   ├── regresion.csv
│   └── resultados_gemini.csv
├── trabajo ok/
│   ├── Atributos_agente.ipynb
│   └── Regresion_logistica.ipynb
├── README.md
└── yolov8n-face-lindevs.pt
```

### Descripción de los archivos

- **`data/dataset_imagenes/`**: contiene las imágenes de los afiches electorales recopilados.
- **`crawler_afiches.py`**: script destinado al recorrido de páginas del repositorio y la identificación de afiches.
- **`descargas.py`**: script destinado a la descarga de imágenes.
- **Archivos CSV**: almacenan información recopilada, resultados del análisis mediante inteligencia artificial, atributos y datos utilizados en la regresión.
- **`Atributos_agente.ipynb`**: notebook dedicado al análisis y la extracción de atributos de los afiches.
- **`Regresion_logistica.ipynb`**: notebook dedicado al modelado estadístico y la evaluación de la regresión logística.
- **`yolov8n-face-lindevs.pt`**: modelo utilizado para la detección de rostros en las imágenes.

Los archivos CSV contienen datos de clasificación y análisis utilizados durante el desarrollo del proyecto. Los notebooks documentan el procesamiento de los atributos y el análisis estadístico.

## Reproducibilidad

Para reproducir el análisis, se necesita Python y las bibliotecas utilizadas en los notebooks. Se recomienda ejecutar las celdas en el orden en que aparecen.

Si se vuelve a ejecutar el análisis con el agente de inteligencia artificial, puede ser necesario configurar una clave de API propia mediante una variable de entorno. Las claves y credenciales no deben publicarse en el repositorio.

## Limitaciones y futuras líneas de trabajo

Los resultados deben interpretarse considerando el tamaño de la muestra, las características de las variables construidas y las limitaciones predictivas observadas.

Una posible extensión consiste en ampliar la cantidad de afiches y contrastar las clasificaciones del agente con una codificación independiente, basada en criterios teóricos explícitos. Esto permitiría evaluar con mayor solidez la relación entre los recursos visuales y textuales y la orientación ideológica de las piezas electorales.
