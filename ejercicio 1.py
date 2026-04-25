import pandas as pd
import numpy as np

df = pd.read_excel('ventas_locales.xlsx')

filtro = (df['Precio_Unitario'] < 2.5) & (df['Producto'] == "Arroz")
df['Total_Venta'] = df["Precio_Unitario"] * df['Cantidad']
#print(df.columns)
perdida = df[filtro]
#total_perdida = perdida['Total_Venta'].sum()
#print(total_perdida)
print("Total de ventas por debajo de 2,5$:" , perdida.shape[0])
print("Arroces vendidos a ese precio:" ,perdida['Cantidad'].sum())

arroz = df['Producto'] == "Arroz"
print("El total de arroz vendido es:", df[arroz]['Cantidad'].sum())