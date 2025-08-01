# -*- coding: utf-8 -*-
"""
created on sun jun 29 15:07:02 2025

@author: alex chavez soles
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# paso 1: cargar el archivo csv
# aca cargamos el archivo csv con la info del costo de vida
# recordar que el archivo tiene que estar en la misma carpeta o sino poner la ruta completa (:'v)
datos = pd.read_csv('living.csv')

# paso 2: limpiar los datos
# convierte la columna "cost of living, 2017" a numerico porque algunos valores son texto o vacios
# si no se puede convertir, pone nan (vacío)
datos['Cost of living, 2017'] = pd.to_numeric(datos['Cost of living, 2017'], errors='coerce')

# paso 3: analisis basico de los datos
# primero sacamos el numero de filas y columnas que tiene el dataset
n_filas, n_columnas = datos.shape

# usamos numpy para calcular el costo promedio, con esto no tenemos que preocuparnos si hay nan
costo_promedio = np.mean(datos['Cost of living, 2017'])

# ahora sacamos el pais con el costo de vida mas alto
# usamos idxmax para que encuentre el indice con el valor mas alto
pais_mas_alto = datos.loc[datos['Cost of living, 2017'].idxmax(), 'Countries']

# lo mismo para el pais con el costo mas bajo, pero con idxmin
pais_mas_bajo = datos.loc[datos['Cost of living, 2017'].idxmin(), 'Countries']

# verificamos si peru esta en los datos, si no esta, ponemos "no disponible"
costo_peru = datos[datos['Countries'] == 'Peru']['Cost of living, 2017'].values[0] if 'Peru' in datos['Countries'].values else 'no disponible'
ranking_peru = datos[datos['Countries'] == 'Peru']['Global rank'].values[0] if 'Peru' in datos['Countries'].values else 'no disponible'

# mostramos los resultados para saber lo que sacamos
print(f"numero de filas: {n_filas}") # cuantos paises hay
print(f"numero de columnas: {n_columnas}") # cuantos datos tenemos por pais
print(f"costo de vida promedio: {costo_promedio}") # promedio de todo el costo de vida
print(f"pais con costo de vida mas alto: {pais_mas_alto}") # el pais con costo mas alto
print(f"pais con costo de vida mas bajo: {pais_mas_bajo}") # el pais con costo mas bajo
print(f"costo de vida en perú: {costo_peru}") # costo de vida en peru
print(f"ranking de perú: {ranking_peru}") # ranking de peru

# paso 4: crear visualizaciones

# visualizacion 1: los 10 paises con el costo de vida mas alto
# usamos nlargest para obtener los 10 paises con el costo mas alto
top_10_alto = datos.nlargest(10, 'Cost of living, 2017')

plt.figure(figsize=(10, 6))
plt.barh(top_10_alto['Countries'], top_10_alto['Cost of living, 2017'], color='skyblue') # hacemos la barra horizontal
plt.xlabel('costo de vida en 2017') # titulo del eje x
plt.title('los 10 paises con el costo de vida mas alto (2017)') # titulo d la grafica
plt.gca().invert_yaxis() # invertir para que el pais con el costo mas alto quede arriba
plt.show()

# visualizacion 2: los 10 paises con el costo de vida mas bajo
# lo mismo que el paso anterior pero con nsmallest para los mas bajos
top_10_bajo = datos.nsmallest(10, 'Cost of living, 2017')

plt.figure(figsize=(10, 6))
plt.barh(top_10_bajo['Countries'], top_10_bajo['Cost of living, 2017'], color='lightcoral') # barras de color coral
plt.xlabel('costo de vida en 2017') # titulo del eje x
plt.title('los 10 paises con el costo de vida mas bajo (2017)') # titulo grafica
plt.gca().invert_yaxis() # invertir para que el pais con el costo mas bajo quede arriba
plt.show()

# visualizacion 3: el costo de vida de los paises de america
# filtramos solo los paises de america
america_datos = datos[datos['Continent'] == 'America']

plt.figure(figsize=(10, 6))
plt.barh(america_datos['Countries'], america_datos['Cost of living, 2017'], color='lightgreen') # barras verdes
plt.xlabel('costo de vida en 2017') # titulo eje x
plt.title('costo de vida de los paises de america (2017)') # titulo grafica
plt.gca().invert_yaxis() # invertimos para mostrar los más bajos arriba
plt.show()