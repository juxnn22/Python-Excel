import pandas as pd
from datetime import datetime

fecha = datetime.now().strftime("%d-%m-%Y")

df = pd.read_excel("ventas_locales.xlsx")

filtro_pago = (df['Metodo_Pago'] == "Tarjeta de Crédito") | (df['Metodo_Pago'] == "Punto de Venta")

cb = df[filtro_pago]
comision = (cb['Cantidad'] * cb['Precio_Unitario']) * 0.05
comision_total = comision.sum()

cost_trans = (df['Cantidad']) * 0.15
cost_trans_total = cost_trans.sum()

costo_mercancia = (df['Costo_Unitario'] * df['Cantidad']).sum()

ingreso_bruto = (df['Cantidad'] * df['Precio_Unitario']).sum()

Ganancia_Neta = ingreso_bruto - (comision_total + cost_trans_total + costo_mercancia)

#Generación de Archivo de texto

with open(f"Reporte_{fecha}.txt", "w", encoding= "utf-8") as archivo:
    archivo.write("--------- REPORTE VENTAS ----------\n\n\n")
    archivo.write(f"Fecha del registro: {fecha}\n")
    archivo.write(f"Comisión Bancaria total: ${comision_total:.2f}\n")
    archivo.write(f"Costo de transporte y logística total: ${cost_trans_total:.2f}\n")
    archivo.write(f"Costo Mercancia: {costo_mercancia:.2f}\n")
    archivo.write(f"Ingreso Bruto: ${ingreso_bruto:.2f}\n")
    archivo.write(f"\nGanancia Neta total: ${Ganancia_Neta:.2f}\n")
    print("Archivo Creado exitosamente :)")