# Programa que genera un dataframe de pandas de datos .csv y de json

# import pandas as pd 

from pandas import read_csv, read_json

df_csv = read_csv("Car details v3.csv")
print(df_csv)

print("Dataframe de CSV")
print("Estadisticas del dataframe de CSV", df_csv.describe(include="all"))

df_json = read_json("usuarios.json")

print("Dataframe de JSON")
print("Estadisticas del dataframe de JSON", df_json.describe(include="all"))

print(df_json)