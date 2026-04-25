import pandas as pd
import numpy as np

# 1. Cargamos el archivo actual
df = pd.read_excel('ventas_locales.xlsx')

# 2. Definimos una lista de métodos de pago realistas
metodos = ['Efectivo', 'Tarjeta de Crédito', 'Transferencia', 'Punto de Venta']

# 3. Asignamos métodos de pago aleatorios a las filas existentes
# Usamos choice de numpy para repartirlos
df['Metodo_Pago'] = [np.random.choice(metodos) for _ in range(len(df))]

# 4. Aseguramos que al menos haya un par de Tarjetas de Crédito para tu prueba
df.loc[0, 'Metodo_Pago'] = 'Tarjeta de Crédito'
if len(df) > 1:
    df.loc[1, 'Metodo_Pago'] = 'Tarjeta de Crédito'

# 5. Agregamos el Costo_Unitario para el análisis de ganancias
# El costo será el 75% del precio, pero el Arroz lo pondremos caro para simular pérdida
df['Costo_Unitario'] = (df['Precio_Unitario'] * 0.75).round(2)
df.loc[df['Producto'] == 'Arroz', 'Costo_Unitario'] = 2.60

# 6. Guardamos los cambios
df.to_excel('ventas_locales.xlsx', index=False)

print("¡Archivo actualizado!")
print(df[['Producto', 'Metodo_Pago', 'Precio_Unitario', 'Costo_Unitario']].head())