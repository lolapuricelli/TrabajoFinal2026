import os
import pandas as pd

# 1. Leemos el txt que armó el agente
archivo = open("resultados.txt", encoding="utf-8")
contenido = archivo.read()
archivo.close()

# 2. Separamos el texto en bloques (uno por foto)
bloques = contenido.split("-----")

filas = []

for bloque in bloques:
    bloque = bloque.strip()
    if bloque == "":
        continue

    fila = {}

    # 3. Leemos el bloque línea por línea
    for linea in bloque.split("\n"):
        linea = linea.strip()
        linea = linea.replace("**", "").replace("* ", "")  # saca negritas y viñetas

        if ":" not in linea:
            continue

        # Cortamos en el primer ":" -> a la izquierda el nombre, a la derecha el valor
        nombre, valor = linea.split(":", 1)
        nombre = nombre.strip()
        valor = valor.strip()

        if nombre == "FOTO":
            # De la ruta nos quedamos con el año y el nombre de la foto
            # (si la ruta tiene ":" como C:\..., hay que volver a unirla)
            ruta = linea.replace("FOTO:", "").strip()
            fila["anio"] = os.path.basename(os.path.dirname(ruta))
            fila["foto"] = os.path.basename(ruta)
        else:
            fila[nombre] = valor

    if "foto" in fila:
        filas.append(fila)

# 4. Armamos la tabla y la guardamos en un archivo separado
df = pd.DataFrame(filas)
df.to_csv("atributos.csv", index=False, encoding="utf-8-sig")

print(df.head())
print("Listo. Se guardó atributos.csv con", len(df), "filas")
print("Columnas:", list(df.columns))

import pandas as pd

# 1. Leemos el csv y lo convertimos en un DataFrame
df = pd.read_csv("atributos.csv", encoding="utf-8-sig")

# 2. Miramos qué tiene
print(df.head())          # las primeras 5 filas
print(df.shape)           # (cantidad de filas, cantidad de columnas)
print(df.columns)         # nombres de las columnas